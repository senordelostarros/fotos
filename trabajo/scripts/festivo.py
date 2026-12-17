#!/usr/bin/env python3
"""Capa festiva (Navidad / Año Nuevo) encima de reels y estados ya hechos.

Uso:
  festivo.py video entrada.mp4 salida.mp4 [navidad|anio|auto]
  festivo.py imagen entrada.jpg salida.jpg [navidad|anio|auto]
auto (por defecto): navidad hasta el 25 dic, anio del 26 dic al 1 ene.

Agrega una guirnalda de luces arriba (franja libre sobre el logo) y nieve
(Navidad) o confeti (Año Nuevo) suave, sin tapar el producto ni el pie.
"""
import os, sys, math, random, shutil, subprocess, tempfile, datetime
import cairocffi as cairo
from PIL import Image

ROJO = (224, 71, 58); VERDE = (46, 160, 90); AMAR = (255, 199, 44); TURQ = (111, 200, 218)
BLANCO = (255, 255, 255)
T, FPS = 6.0, 30
BANDA = 70  # alto (px) de la franja con nieve/confeti, solo arriba junto a la guirnalda


def modo_auto():
    h = datetime.date.today()
    return 'anio' if (h.month == 12 and h.day >= 26) or (h.month == 1 and h.day <= 6) else 'navidad'


def particulas(modo, W, H, seed=7):
    rnd = random.Random(seed); out = []
    n = 26 if modo == 'navidad' else 30
    for _ in range(n):
        out.append(dict(x=rnd.uniform(0, W), y=rnd.uniform(0, BANDA), k=rnd.choice([1, 1, 2]),
                        r=rnd.uniform(3, 7.5), a=rnd.uniform(0.45, 0.85), sw=rnd.uniform(10, 30),
                        ph=rnd.uniform(0, 1), col=rnd.choice([AMAR, TURQ, BLANCO, ROJO]),
                        rot=rnd.uniform(0, 6.28), m=rnd.choice([1, 2])))
    return out


def dibujar(modo, W, H, t, parts):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    u = t / T
    # partículas
    for p in parts:
        # solo en la franja de arriba: nunca tapa producto, precio ni textos
        y = (p['y'] + p['k'] * BANDA * u) % BANDA
        a_borde = min(1, (BANDA - y) / 60)  # se desvanece al llegar al borde de la franja
        x = p['x'] + p['sw'] * math.sin(2 * math.pi * (u * p['m'] + p['ph']))
        if modo == 'navidad':
            c.set_source_rgba(1, 1, 1, p['a'] * a_borde); c.arc(x, y, p['r'], 0, 2 * math.pi); c.fill()
        else:
            r, g, b = (v / 255 for v in p['col'])
            c.save(); c.translate(x, y); c.rotate(p['rot'] + 2 * math.pi * u * p['m'])
            c.set_source_rgba(r, g, b, min(1, p['a'] + 0.15) * a_borde); c.rectangle(-p['r'], -p['r'] * 0.45, p['r'] * 2, p['r'] * 0.9); c.fill(); c.restore()
    # guirnalda: cable con 3 caídas y ampolletas
    tramos = 3; ancho = W / tramos
    def ycable(x):
        fx = (x % ancho) / ancho
        return 14 + 34 * 4 * fx * (1 - fx)
    c.set_source_rgba(0.12, 0.25, 0.15, 0.95); c.set_line_width(3)
    c.move_to(0, ycable(0))
    for xi in range(0, W + 1, 6): c.line_to(xi, ycable(xi))
    c.stroke()
    cols = [ROJO, AMAR, VERDE, TURQ]
    nb = 20
    for i in range(nb):
        x = (i + 0.5) * W / nb; y = ycable(x) + 4
        col = cols[i % 4]
        brillo = 0.55 + 0.45 * (0.5 + 0.5 * math.sin(2 * math.pi * (2 * u + i * 0.37)))
        r, g, b = (v / 255 for v in col)
        # halo
        grad = cairo.RadialGradient(x, y + 10, 2, x, y + 10, 26)
        grad.add_color_stop_rgba(0, r, g, b, 0.45 * brillo); grad.add_color_stop_rgba(1, r, g, b, 0)
        c.set_source(grad); c.arc(x, y + 10, 26, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(0.2, 0.2, 0.2, 1); c.rectangle(x - 4, y - 2, 8, 7); c.fill()
        c.set_source_rgba(r, g, b, 0.6 + 0.4 * brillo)
        c.save(); c.translate(x, y + 13); c.scale(1, 1.45); c.arc(0, 0, 7.5, 0, 2 * math.pi); c.restore(); c.fill()
    s.flush()
    im = Image.frombuffer('RGBA', (W, H), bytes(s.get_data()), 'raw', 'BGRA', 0, 1)
    # cairo usa alfa premultiplicado: deshacerlo para PIL
    return Image.frombytes('RGBa', (W, H), im.tobytes()).convert('RGBA')


def main():
    tipo, ent, sal = sys.argv[1], sys.argv[2], sys.argv[3]
    modo = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != 'auto' else modo_auto()
    if tipo == 'imagen':
        base = Image.open(ent).convert('RGBA'); W, H = base.size
        capa = dibujar(modo, W, H, 0.8, particulas(modo, W, H))
        Image.alpha_composite(base, capa).convert('RGB').save(sal, quality=92); print(sal, modo); return
    W, H = map(int, subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                             'stream=width,height', '-of', 'csv=p=0', ent]).decode().strip().split(','))
    tmp = tempfile.mkdtemp(); parts = particulas(modo, W, H)
    for i in range(int(T * FPS)):
        dibujar(modo, W, H, i / FPS, parts).save(f'{tmp}/o{i:03d}.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', ent, '-stream_loop', '-1', '-framerate', str(FPS),
                    '-i', f'{tmp}/o%03d.png', '-filter_complex', '[0:v][1:v]overlay=0:0:shortest=1[v]',
                    '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                    '-pix_fmt', 'yuv420p', '-c:a', 'copy', sal], check=True)
    shutil.rmtree(tmp); print(sal, modo)


if __name__ == '__main__':
    main()
