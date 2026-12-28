"""Ficha de taller: reel 1080x1920 animado + imagen de post 1080x1350.
Uso: python3 ficha_taller.py config.json salida_base
  -> salida_base.mp4 (reel 8 s) y salida_base-post.jpg
config: foto (ruta desde la raíz del repo), etiqueta, titulo, datos [[valor, rótulo] x3],
        descripcion, codigo (opcional)
"""
import json, math, subprocess, sys, os
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insta import f, FB, FM, CARBON, recortar

R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
ROJO = (214, 40, 40); GRIS_CAJA = (238, 240, 242); GRIS_TXT = (92, 100, 108); NEGRO = (20, 22, 25)
prod = recortar(R + cfg['foto'])
logo = Image.open(R + 'trabajo/marca/logo-000.png').convert('RGBA')

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def envolver(d, txt, fnt, ancho):
    lineas, act = [], ''
    for w in txt.split():
        prueba = (act + ' ' + w).strip()
        if d.textlength(prueba, font=fnt) <= ancho: act = prueba
        else: lineas.append(act); act = w
    if act: lineas.append(act)
    return lineas

def dibujar(W, H, t):
    post = H < 1500
    c = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(c)
    d.rectangle([0, 0, W, 16], fill=ROJO); d.rectangle([0, 16, W, 24], fill=NEGRO)
    lh = 70 if post else 84
    l = logo.resize((int(logo.width * lh / logo.height), lh)); c.paste(l, (W - l.width - 50, 52), l)
    m = 60; y = 60
    # etiqueta roja
    a = ease(t / 0.5); fe = f(FB, 30 if post else 34)
    tw = d.textlength(cfg['etiqueta'], font=fe); x = m - int((1 - a) * 300)
    d.rounded_rectangle([x, y + 10, x + tw + 44, y + 10 + (54 if post else 60)], radius=10, fill=ROJO)
    d.text((x + 22, y + 10 + (27 if post else 30)), cfg['etiqueta'], font=fe, fill='white', anchor='lm')
    y += 110 if post else 130
    # título
    a = ease((t - 0.3) / 0.5); ft = f(FB, 64 if post else 78)
    lin = envolver(d, cfg['titulo'].upper(), ft, W - 2 * m)
    col = tuple(int(255 - (255 - v) * a) for v in NEGRO)
    for i, s in enumerate(lin): d.text((m, y + i * (74 if post else 90)), s, font=ft, fill=col)
    y += len(lin) * (74 if post else 90) + 20
    # producto: ocupa el espacio libre entre el título y el bloque de datos
    ph = 150 if post else 210; bh = 150 if post else 190
    fd = f(FM, 32 if post else 38); dl = envolver(d, cfg['descripcion'], fd, W - 2 * m)[:3]
    alto_desc = len(dl) * (44 if post else 54)
    y_box = H - ph - (40 if post else 70) - alto_desc - (24 if post else 44) - bh
    a = ease((t - 0.6) / 0.7)
    alto = y_box - y - (30 if post else 50)
    if a > 0:
        sc = 0.85 + 0.15 * a
        r = min((W - 2 * m) / prod.width, alto / prod.height) * sc
        p = prod.resize((max(1, int(prod.width * r)), max(1, int(prod.height * r))), Image.LANCZOS)
        if a < 1:
            al = p.split()[3].point(lambda v: int(v * a)); p.putalpha(al)
        c.paste(p, ((W - p.width) // 2, y + (alto - p.height) // 2), p)
    y = y_box
    # 3 recuadros
    gap = 20; bw = (W - 2 * m - 2 * gap) // 3
    for i, (val, rot) in enumerate(cfg['datos']):
        a = ease((t - 1.4 - 0.3 * i) / 0.4)
        if a <= 0: continue
        bx = m + i * (bw + gap); dy = int((1 - a) * 40)
        d.rounded_rectangle([bx, y + dy, bx + bw, y + bh + dy], radius=18, fill=GRIS_CAJA)
        fv = f(FB, 46 if post else 54)
        while d.textlength(val, font=fv) > bw - 24: fv = f(FB, fv.size - 2)
        d.text((bx + bw // 2, y + dy + bh * 0.42), val, font=fv, fill=NEGRO, anchor='mm')
        d.text((bx + bw // 2, y + dy + bh * 0.78), rot.upper(), font=f(FM, 24 if post else 28), fill=GRIS_TXT, anchor='mm')
    y += bh + (24 if post else 44)
    # descripción
    a = ease((t - 2.5) / 0.5)
    if a > 0:
        col = tuple(int(255 - (255 - v) * a) for v in GRIS_TXT)
        for i, s in enumerate(dl):
            d.text((m, y + i * (44 if post else 54)), s, font=fd, fill=col)
    # pie oscuro
    d.rectangle([0, H - ph, W, H], fill=CARBON)
    d.text((W // 2, H - ph * 0.62), 'PIDE POR WHATSAPP +56 9 4969 1686', font=f(FB, 38 if post else 44), fill='white', anchor='mm')
    d.text((W // 2, H - ph * 0.28), 'EL SEÑOR DE LOS TARROS · elsenordelostarros.cl', font=f(FM, 28 if post else 32), fill=(255, 199, 44), anchor='mm')
    return c

dibujar(1080, 1350, 9).save(out + '-post.jpg', quality=93)
FPS, DUR = 30, 8
pr = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out + '.mp4'], stdin=subprocess.PIPE)
for i in range(FPS * DUR): pr.stdin.write(dibujar(1080, 1920, i / FPS).tobytes())
pr.stdin.close(); pr.wait(); print('ok', out)
