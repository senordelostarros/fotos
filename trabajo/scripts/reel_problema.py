# Reel "Problema -> Solución" (uso real) para la bomba del día. 1080x1920, ~17 s.
# Uso: python3 reel_problema.py config.json salida.mp4 tmpdir
import os, sys, json, math, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insta import f, FB, FM, CARBON, TURQ, AMAR, BLANCO, GRIS, recortar, colocar
from PIL import Image, ImageDraw, ImageFilter
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
cfg = json.load(open(sys.argv[1])); OUT = sys.argv[2]; TMP = sys.argv[3]
W, H, FPS = 1080, 1920, 30
ROJO = (224, 71, 58); VERDE = (46, 160, 90)
shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
prod = recortar(R + cfg['foto'])
logo = Image.open(R + 'trabajo/marca/logo-000.png').convert('RGBA')
def cl(n): return '$' + f'{round(n):,}'.replace(',', '.')
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def wrap(d, txt, font, maxw):
    out, line = [], ''
    for w in txt.split():
        t = (line + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: line = t
        else: out.append(line); line = w
    out.append(line); return out
def textos(d, lines, y, font, fill, lh):
    for l in lines: d.text((W // 2, y), l, font=font, fill=fill, anchor='mt'); y += lh
    return y
def franjas(d, y, color):
    for x in range(-60, W + 60, 70): d.polygon([(x, y), (x + 35, y), (x + 5, y + 28), (x - 30, y + 28)], fill=color)
def base(fondo=CARBON):
    c = Image.new('RGB', (W, H), fondo); d = ImageDraw.Draw(c)
    l = logo.resize((int(logo.width * 90 / logo.height), 90)); c.paste(l, ((W - l.width) // 2, 70), l)
    return c, d
def pie(d):
    d.rectangle([0, H - 120, W, H], fill=AMAR)
    d.text((W // 2, H - 60), 'Pedidos WhatsApp +56 9 4969 1686', font=f(FB, 40), fill=CARBON, anchor='mm')
frames = []
# Escena 1: problema (0-4 s)
def esc1(t):
    c, d = base((40, 22, 22)); franjas(d, 210, ROJO)
    a = ease(t / 0.6)
    d.text((W // 2, 330), '¿TE HA PASADO?', font=f(FB, 64), fill=ROJO, anchor='mt')
    fz = f(FB, 92); y = 470
    for i, l in enumerate(wrap(d, cfg['problema'], fz, W - 140)):
        if t > 0.3 + i * 0.35: d.text((W // 2, y), l, font=fz, fill=BLANCO, anchor='mt')
        y += 112
    if t > 1.8:
        y += 40; fm = f(FM, 48)
        for l in wrap(d, cfg['consecuencia'], fm, W - 180): d.text((W // 2, y), l, font=fm, fill=GRIS, anchor='mt'); y += 64
    # X roja grande
    if t > 2.6:
        s = 1 + 0.15 * math.sin(t * 8); r = int(150 * s); cx, cy = W // 2, 1450
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=ROJO, width=18)
        k = int(r * 0.55); d.line([cx - k, cy - k, cx + k, cy + k], fill=ROJO, width=22); d.line([cx - k, cy + k, cx + k, cy - k], fill=ROJO, width=22)
    pie(d); return c
# Escena 2: el error (4-7 s)
def esc2(t):
    c, d = base(); franjas(d, 210, AMAR)
    d.text((W // 2, 330), 'EL ERROR MÁS COMÚN', font=f(FB, 60), fill=AMAR, anchor='mt')
    fz = f(FB, 80); y = 480
    y = textos(d, wrap(d, cfg['error'], fz, W - 140), y, fz, BLANCO, 100)
    fm = f(FM, 46); y += 50
    textos(d, wrap(d, cfg['por_que'], fm, W - 180), y, fm, GRIS, 62)
    # llave L dibujada + triángulo de advertencia
    a = math.radians(-18 + 10 * math.sin(t * 5)); cx, cy = W // 2 - 60, 1330
    def rot(x, y): return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a))
    if cfg.get('dibujo') == 'destornillador':
        d.polygon([rot(-300, -38), rot(-80, -38), rot(-80, 38), rot(-300, 38)], fill=(200, 40, 50))
        d.polygon([rot(-80, -12), rot(200, -12), rot(200, 12), rot(-80, 12)], fill=(176, 182, 190))
        d.polygon([rot(200, -18), rot(240, -6), rot(240, 6), rot(200, 18)], fill=(150, 156, 164))
    elif cfg.get('dibujo') != 'ninguno':
        d.line([rot(-260, -40), rot(180, -40), rot(180, 160)], fill=(160, 166, 174), width=46, joint='curve')
    tx, ty = (W // 2, 1230) if cfg.get('dibujo') == 'ninguno' else (W // 2 + 250, 1230)
    d.polygon([(tx, ty - 110), (tx + 120, ty + 100), (tx - 120, ty + 100)], fill=AMAR)
    d.text((tx, ty + 30), '!', font=f(FB, 130), fill=CARBON, anchor='mm')
    pie(d); return c
# Escena 3: la solución con el producto (7-11.5 s)
def esc3(t):
    c, d = base(BLANCO)
    d.rectangle([0, 0, W, 190], fill=CARBON); l = logo.resize((int(logo.width * 90 / logo.height), 90)); c.paste(l, ((W - l.width) // 2, 50), l)
    d.text((W // 2, 250), 'LA SOLUCIÓN', font=f(FB, 64), fill=VERDE, anchor='mt')
    fz = f(FB, 62); y = 340
    y = textos(d, wrap(d, cfg['solucion'], fz, W - 140), y, fz, CARBON, 76)
    z = 1 + 0.10 * ease(t / 4.5); bw, bh = int(880 * z), int(760 * z)
    colocar(c, prod, ((W - bw) // 2, y + 40 + (760 - bh) // 2, (W + bw) // 2, y + 40 + (760 + bh) // 2))
    pie(d); return c
# Escena 4: beneficios (11.5-14 s)
def esc4(t):
    c, d = base()
    d.text((W // 2, 230), cfg['nombre'], font=f(FB, 54), fill=BLANCO, anchor='mt')
    colocar(c, prod, (140, 330, W - 140, 960))
    y = 1030
    for i, b in enumerate(cfg['beneficios']):
        if t > 0.25 + i * 0.45:
            d.rounded_rectangle([90, y, W - 90, y + 120], radius=26, fill=(45, 50, 57))
            d.ellipse([120, y + 30, 180, y + 90], fill=VERDE); d.line([(136, y + 61), (147, y + 73), (166, y + 47)], fill=BLANCO, width=8, joint='curve')
            d.text((210, y + 60), b, font=f(FB, 44), fill=BLANCO, anchor='lm')
        y += 150
    pie(d); return c
# Escena 5: precio bomba (14-18 s)
def esc5(t):
    c, d = base(); franjas(d, 210, AMAR)
    d.text((W // 2, 320), 'BOMBA DEL DÍA', font=f(FB, 84), fill=AMAR, anchor='mt')
    colocar(c, prod, (170, 450, W - 170, 1000))
    d.text((W // 2, 1060), cfg['nombre'], font=f(FB, 48), fill=BLANCO, anchor='mt')
    ant = f'Antes {cl(cfg["precio"])}'; fa = f(FM, 50); y = 1160
    d.text((W // 2, y), ant, font=fa, fill=GRIS, anchor='mt'); tw = d.textlength(ant, font=fa); d.line([(W - tw) // 2, y + 32, (W + tw) // 2, y + 32], fill=ROJO, width=6)
    txt = cl(round(cfg['precio'] * 0.8)) + ' + IVA'; base_sz = 130
    while base_sz > 70 and d.textlength(txt, font=f(FB, base_sz)) * 1.06 > W - 340: base_sz -= 4
    s = 1 + 0.06 * math.sin(t * 6); fp = f(FB, int(base_sz * s))
    d.rounded_rectangle([140, 1250, W - 140, 1440], radius=34, fill=AMAR)
    d.text((W // 2, 1345), cl(round(cfg['precio'] * 0.8)) + ' + IVA', font=fp, fill=CARBON, anchor='mm')
    d.text((W // 2, 1490), '20% menos · solo por hoy', font=f(FB, 50), fill=TURQ, anchor='mt')
    d.text((W // 2, 1575), 'elsenordelostarros.cl', font=f(FM, 44), fill=BLANCO, anchor='mt')
    pie(d); return c
ESC = [(esc1, 4.0), (esc2, 3.2), (esc3, 4.5), (esc4, 2.8), (esc5, 3.5)]
n = 0; prev = None
for fn, dur in ESC:
    tot = int(dur * FPS)
    for i in range(tot):
        im = fn(i / FPS)
        if prev is not None and i < 8: im = Image.blend(prev, im, (i + 1) / 8)
        im.save(f'{TMP}/f{n:04d}.jpg', quality=90); n += 1
    prev = fn((tot - 1) / FPS)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{TMP}/f%04d.jpg',
                '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest', '-c:v', 'libx264', '-preset', 'veryfast',
                '-pix_fmt', 'yuv420p', '-crf', '20', '-c:a', 'aac', OUT], check=True)
print(OUT, n, 'frames')
