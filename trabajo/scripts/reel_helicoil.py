# Reel elaborado "problema complejo -> solución paso a paso": reparación de hilo barrido con insertos (helicoil).
# Uso: python3 reel_helicoil.py salida.mp4 tmpdir
import os, sys, math, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insta import f, FB, FM, CARBON, TURQ, AMAR, BLANCO, GRIS, recortar, colocar
from PIL import Image, ImageDraw
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
OUT, TMP = sys.argv[1], sys.argv[2]
W, H, FPS = 1080, 1920, 30
ROJO = (224, 71, 58); VERDE = (46, 160, 90); ALU = (176, 184, 194); ALU2 = (140, 148, 160); ACERO = (205, 210, 216)
shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
kit = recortar(R + 'yato/raw/YT-1763-0.jpg'); caja = recortar(R + 'yato/raw/YT-1763-1.jpg')
logo = Image.open(R + 'trabajo/marca/logo-000.png').convert('RGBA')
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def wrap(d, txt, font, maxw):
    out, line = [], ''
    for w in txt.split():
        t = (line + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: line = t
        else: out.append(line); line = w
    out.append(line); return out
def textos(d, txt, y, size, fill, maxw=W - 140, font=FB, lh=1.22):
    fo = f(font, size)
    for l in wrap(d, txt, fo, maxw): d.text((W // 2, y), l, font=fo, fill=fill, anchor='mt'); y += int(size * lh)
    return y
def franjas(d, y, color):
    for x in range(-60, W + 60, 70): d.polygon([(x, y), (x + 35, y), (x + 5, y + 28), (x - 30, y + 28)], fill=color)
def base(fondo=CARBON):
    c = Image.new('RGB', (W, H), fondo); d = ImageDraw.Draw(c)
    l = logo.resize((int(logo.width * 84 / logo.height), 84)); c.paste(l, ((W - l.width) // 2, 60), l)
    return c, d
def pie(d, txt='Pedidos WhatsApp +56 9 4969 1686'):
    d.rectangle([0, H - 110, W, H], fill=AMAR); d.text((W // 2, H - 55), txt, font=f(FB, 40), fill=CARBON, anchor='mm')
# ---- dibujo de corte del bloque de aluminio con agujero roscado ----
def bloque(d, x0, y0, w, h, agujero_w, prof, hilo='bueno', t=0.0):
    capa = Image.new('RGB', (w, h), ALU); dc = ImageDraw.Draw(capa)
    for k in range(0, w + h, 28): dc.line([(k, 0), (k - h, h)], fill=ALU2, width=3)  # achurado corte
    d._image.paste(capa, (x0, y0))
    d.rectangle([x0, y0, x0 + w, y0 + h], outline=(90, 98, 110), width=4)
    cx = x0 + w // 2; hx0, hx1 = cx - agujero_w // 2, cx + agujero_w // 2
    d.rectangle([hx0, y0, hx1, y0 + prof], fill=(40, 44, 50))
    paso = 26
    for yy in range(y0 + 14, y0 + prof - 8, paso):
        if hilo == 'bueno':
            for sx, sg in ((hx0, 1), (hx1, -1)):
                d.polygon([(sx, yy), (sx + sg * 16, yy + paso // 2), (sx, yy + paso)], fill=ALU)
        elif hilo == 'barrido':
            for sx, sg in ((hx0, 1), (hx1, -1)):
                rot = (yy // paso) % 3 != 0
                if not rot: d.polygon([(sx, yy), (sx + sg * 16, yy + paso // 2), (sx, yy + paso)], fill=ALU)
                else: d.line([(sx + sg * 3, yy + 4), (sx + sg * 6, yy + paso - 4)], fill=ROJO, width=4)
        elif hilo == 'macho':  # hilo nuevo más grande cortado por el macho
            for sx, sg in ((hx0, 1), (hx1, -1)):
                d.polygon([(sx, yy), (sx + sg * 20, yy + paso // 2), (sx, yy + paso)], fill=ALU)
    return cx, hx0, hx1
def giro(d, cx, cy, r=34, col=AMAR):
    d.arc([cx - r, cy - r, cx + r, cy + r], 200, 520, fill=col, width=9)
    a = math.radians(520 - 360); ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
    d.polygon([(ex + 16, ey - 4), (ex - 10, ey - 14), (ex - 2, ey + 16)], fill=col)
def resorte(d, cx, ytop, ybot, radio, prog=1.0, espiga=True, color=ACERO):
    n = int(30 * prog); paso = (ybot - ytop) / 30
    for i in range(n):
        y = ytop + i * paso
        d.line([(cx - radio, y), (cx + radio, y + paso * 0.5)], fill=color, width=9)
        d.line([(cx + radio, y + paso * 0.5), (cx - radio, y + paso)], fill=(150, 156, 164), width=7)
    if espiga and prog >= 1: d.line([(cx - radio + 6, ybot), (cx + 10, ybot + 24)], fill=color, width=10)
# ---------------------------- escenas ----------------------------
def e_gancho(t):
    c, d = base((38, 20, 20)); franjas(d, 180, ROJO)
    d.text((W // 2, 260), 'PROBLEMA DE TALLER', font=f(FB, 46), fill=ROJO, anchor='mt')
    y = textos(d, 'Se barrió el hilo de un perno en la culata de aluminio', 340, 84, BLANCO)
    if t > 1.2: y = textos(d, '¿Cambiar la culata? Días de espera y mucha plata.', y + 30, 50, GRIS, font=FM)
    sh = int(6 * math.sin(t * 40)) if 1.0 < t < 1.6 else 0
    bloque(d, 190 + sh, 1150, 700, 520, 150, 400, 'barrido')
    # perno que gira en falso
    a = t * 6; cx = W // 2 + sh
    d.rectangle([cx - 60, 1060, cx + 60, 1150], fill=(70, 76, 86)); d.rectangle([cx - 62, 1100 - 20, cx + 62, 1100 + 20], fill=(90, 96, 106))
    giro(d, cx, 1000 + int(4 * math.sin(a)), 40)
    if t > 1.8: d.text((W // 2, 1700), 'El perno gira en falso', font=f(FB, 46), fill=AMAR, anchor='mt')
    pie(d); return c
def e_causa(t):
    c, d = base(); franjas(d, 180, AMAR)
    d.text((W // 2, 260), '¿POR QUÉ PASA?', font=f(FB, 56), fill=AMAR, anchor='mt')
    items = [('Aluminio blando', 'el hilo es más débil que el perno de acero'), ('Apriete de más', 'sin llave de torque se supera el valor del fabricante'),
             ('Perno cruzado', 'entró torcido y cortó el hilo al apretar')]
    y = 420
    for i, (a, b) in enumerate(items):
        if t > 0.3 + i * 0.7:
            d.rounded_rectangle([80, y, W - 80, y + 230], radius=28, fill=(45, 50, 57))
            d.ellipse([110, y + 70, 200, y + 160], fill=ROJO); d.text((155, y + 115), str(i + 1), font=f(FB, 52), fill=BLANCO, anchor='mm')
            d.text((230, y + 50), a, font=f(FB, 50), fill=BLANCO)
            fo = f(FM, 36); yy = y + 118
            for l in wrap(d, b, fo, W - 340): d.text((230, yy), l, font=fo, fill=GRIS); yy += 46
        y += 270
    if t > 2.8: textos(d, 'La buena noticia: tiene arreglo en el mismo taller', 1300, 54, TURQ)
    pie(d); return c
PASOS = [('1', 'Perfora', 'Agranda el agujero con la broca del kit, a la medida exacta.'),
         ('2', 'Rosca', 'Pasa el macho especial: corta un hilo nuevo, más grande.'),
         ('3', 'Instala el inserto', 'Atornilla el resorte de acero con la herramienta del kit.'),
         ('4', 'Quiebra la espiga', 'Con el botador, saca la punta. Hilo nuevo, medida original.')]
def e_paso(k):
    num, tit, txt = PASOS[k]
    def esc(t):
        c, d = base(); d.text((W // 2, 190), 'LA SOLUCIÓN · PASO A PASO', font=f(FB, 40), fill=TURQ, anchor='mt')
        for i in range(4):  # indicador de pasos
            x = W // 2 - 225 + i * 150; col = AMAR if i <= k else (70, 76, 86)
            d.ellipse([x - 34, 260, x + 34, 328], fill=col); d.text((x, 294), str(i + 1), font=f(FB, 40), fill=CARBON if i <= k else GRIS, anchor='mm')
            if i < 3: d.line([x + 40, 294, x + 110, 294], fill=(70, 76, 86), width=6)
        d.text((W // 2, 380), tit, font=f(FB, 76), fill=BLANCO, anchor='mt')
        textos(d, txt, 480, 44, GRIS, font=FM, maxw=W - 180)
        p = ease(t / 2.2)
        if k == 0:  # broca bajando y agrandando
            cx, hx0, hx1 = bloque(d, 190, 1020, 700, 560, int(150 + 30 * p), int(420 * p) + 20, 'barrido' if p < .6 else 'liso')
            yb = 700 + int(330 * p); d.rectangle([cx - 30, 640, cx + 30, yb], fill=(212, 175, 55))
            for yy in range(660, yb - 20, 40): d.line([(cx - 30, yy), (cx + 30, yy + 28)], fill=(160, 125, 30), width=7)
            d.polygon([(cx - 30, yb), (cx + 30, yb), (cx, yb + 40)], fill=(212, 175, 55))
        elif k == 1:  # macho
            cx, hx0, hx1 = bloque(d, 190, 1020, 700, 560, 180, 440, 'macho' if p > .3 else 'liso')
            yb = 700 + int(330 * p); d.rectangle([cx - 36, 640, cx + 36, yb], fill=(150, 156, 166))
            for yy in range(650, yb, 22): d.line([(cx - 40, yy), (cx + 40, yy + 11)], fill=(100, 106, 116), width=5)
            d.rectangle([cx - 140, 600, cx + 140, 640], fill=(200, 40, 50)); giro(d, cx + 200, 600)
        elif k == 2:  # inserto entrando
            cx, hx0, hx1 = bloque(d, 190, 1020, 700, 560, 180, 440, 'macho')
            d.rectangle([cx - 14, 640, cx + 14, 1040], fill=(200, 40, 50)); d.rectangle([cx - 120, 610, cx + 120, 650], fill=(200, 40, 50)); giro(d, cx + 190, 610)
            resorte(d, cx, 1040, 1440, 64, prog=p, espiga=True)
        else:  # espiga quebrada, perno nuevo entra
            cx, hx0, hx1 = bloque(d, 190, 1020, 700, 560, 180, 440, 'macho')
            resorte(d, cx, 1040, 1440, 64, prog=1, espiga=p < .35)
            if p >= .35:
                yp = 760 + int(300 * ease((p - .35) / .65)); d.rectangle([cx - 52, yp, cx + 52, yp + 420], fill=(80, 86, 96))
                for yy in range(yp + 10, yp + 410, 26): d.line([(cx - 52, yy), (cx + 52, yy + 13)], fill=(60, 64, 72), width=5)
                d.rectangle([cx - 100, yp - 80, cx + 100, yp], fill=(70, 76, 86))
            if t > 2.4: d.text((W // 2, 1640), '¡Más firme que el hilo original!', font=f(FB, 50), fill=VERDE, anchor='mt')
        pie(d); return c
    return esc
def e_kit(t):
    c, d = base(BLANCO)
    d.rectangle([0, 0, W, 170], fill=CARBON); l = logo.resize((int(logo.width * 84 / logo.height), 84)); c.paste(l, ((W - l.width) // 2, 43), l)
    d.text((W // 2, 220), 'TODO EN UN SOLO KIT', font=f(FB, 58), fill=VERDE, anchor='mt')
    d.text((W // 2, 300), 'Juego de reparación de hilos YATO M5 a M12', font=f(FB, 42), fill=CARBON, anchor='mt')
    z = 1 + 0.08 * ease(t / 4); bw, bh = int(960 * z), int(520 * z)
    colocar(c, kit, ((W - bw) // 2, 390 + (520 - bh) // 2, (W + bw) // 2, 390 + (520 + bh) // 2))
    y = 960
    for i, b in enumerate(['5 medidas: M5, M6, M8, M10 y M12', 'Brocas, machos, herramienta e insertos', 'Estuche metálico ordenado', 'Ideal para culatas, cárter y bloques']):
        if t > 0.4 + i * 0.4:
            d.rounded_rectangle([80, y, W - 80, y + 110], radius=24, fill=(240, 243, 246))
            d.ellipse([110, y + 27, 166, y + 83], fill=VERDE); d.line([(124, y + 56), (135, y + 67), (153, y + 43)], fill=BLANCO, width=8, joint='curve')
            d.text((190, y + 55), b, font=f(FB, 40), fill=CARBON, anchor='lm')
        y += 132
    pie(d); return c
def e_precio(t):
    c, d = base(); franjas(d, 180, AMAR)
    d.text((W // 2, 260), 'NO CAMBIES LA CULATA', font=f(FB, 70), fill=AMAR, anchor='mt')
    d.text((W // 2, 355), 'Repara el hilo en tu taller', font=f(FM, 50), fill=BLANCO, anchor='mt')
    colocar(c, caja, (150, 450, W - 150, 860)); colocar(c, kit, (110, 820, W - 110, 1180))
    s = 1 + 0.05 * math.sin(t * 6)
    d.rounded_rectangle([150, 1230, W - 150, 1410], radius=34, fill=AMAR)
    d.text((W // 2, 1320), '$87.989 + IVA', font=f(FB, int(110 * s)), fill=CARBON, anchor='mm')
    d.text((W // 2, 1460), 'Código YT-1763 · despacho en 24 h', font=f(FM, 42), fill=TURQ, anchor='mt')
    d.text((W // 2, 1540), 'elsenordelostarros.cl', font=f(FB, 46), fill=BLANCO, anchor='mt')
    pie(d, 'Cotiza por WhatsApp +56 9 4969 1686'); return c
ESC = [(e_gancho, 3.6), (e_causa, 4.6)] + [(e_paso(k), 3.4) for k in range(4)] + [(e_kit, 4.2), (e_precio, 3.8)]
n = 0; prev = None
for fn, dur in ESC:
    tot = int(dur * FPS)
    for i in range(tot):
        im = fn(i / FPS)
        if prev is not None and i < 8: im = Image.blend(prev, im, (i + 1) / 8)
        im.save(f'{TMP}/f{n:04d}.jpg', quality=90); n += 1
    prev = fn((tot - 1) / FPS)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{TMP}/f%04d.jpg', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
                '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-crf', '20', '-c:a', 'aac', OUT], check=True)
print(OUT, n, 'frames', round(n / FPS, 1), 's')
