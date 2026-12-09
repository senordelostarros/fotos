"""Reel de trivia 1080x1920 (~15 s): pregunta con 3 alternativas, cuenta regresiva, respuesta y precio.
Uso: python3 reel_trivia.py config.json salida.mp4 carpeta_tmp
config modo "usos": una herramienta (foto) y 3 usos posibles (opciones).
config modo "cual": una tarea (pregunta) y 3 herramientas (fotos + nombres); una es la correcta.
Campos: modo, pregunta, opciones[3], correcta (0-2), foto | fotos[3], nombre, codigo, precio, explicacion.
"""
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import insta
from insta import f, FB, FM, FR, CARBON, AMAR, TURQ, BLANCO, GRIS, recortar, sombra

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
CFG, OUT, TMP = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
W, H, FPS = 1080, 1920, 30
VERDE, ROJO = (46, 160, 90), (224, 71, 58)
os.makedirs(TMP, exist_ok=True)
MODO = CFG['modo']; LET = 'ABC'
OKS = CFG['correcta'] if isinstance(CFG['correcta'], list) else [CFG['correcta']]
OK = OKS[0]  # producto principal en modo 'cual'
MULTI = len(OKS) > 1 or CFG.get('pista_multiple', False)
N = len(CFG['opciones'])
RESP = ('¡LAS DOS!' if N == 2 else '¡LAS TRES!') if len(OKS) == N else 'RESPUESTA: ' + ' y '.join(LET[i] for i in OKS)
PRECIOS = CFG.get('precios')
insta.LOGO = R + '/trabajo/marca/logo-000.png'
prod_final = None
logo = Image.open(insta.LOGO).convert('RGBA')
if MODO == 'usos':
    prod = recortar(R + '/' + CFG['foto'])
    prods = [prod]
else:
    prods = [recortar(R + '/' + p) for p in CFG['fotos']]
    prod = prods[CFG.get('producto', OK)]
if CFG.get('foto_producto'): prod_final = recortar(R + '/' + CFG['foto_producto'])

def _plano(base, fina, gruesa):
    im = Image.new('RGB', (W, H), base); d = ImageDraw.Draw(im)
    for k in range(0, max(W, H), 30):
        col = gruesa if k % 150 == 0 else fina; w_ = 2 if k % 150 == 0 else 1
        d.line((k, 0, k, H), fill=col, width=w_); d.line((0, k, W, k), fill=col, width=w_)
    return im.convert('RGBA')
fondo_c = _plano((22, 26, 31), (34, 39, 45), (50, 57, 65))
fondo_b = Image.new('RGBA', (W, H), (244, 246, 248, 255))

def cl(v): return '$' + f'{round(v):,}'.replace(',', '.')
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def back(t):
    t = max(0, min(1, t)); c = 1.7
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def fitbox(p, w, h):
    s = min(w / p.width, h / p.height); return p.resize((max(1, int(p.width * s)), max(1, int(p.height * s))), Image.LANCZOS)
def texto(c, txt, font, y, fill, alpha=1, x=None, anchor='mt'):
    if alpha <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((W // 2 if x is None else x, y), txt, font=font, fill=fill + (int(255 * alpha),), anchor=anchor)
    c.alpha_composite(lay)
def lineas(txt, font, ancho):
    d = ImageDraw.Draw(Image.new('RGB', (1, 1))); out, l = [], ''
    for w in txt.split():
        s = (l + ' ' + w).strip()
        if d.textlength(s, font=font) <= ancho: l = s
        else: out.append(l); l = w
    out.append(l); return out
def pastilla(c, txt, font, y, bg, fg, s=1.0, pad=(36, 18)):
    if s <= 0.01: return
    d0 = ImageDraw.Draw(c); w = d0.textlength(txt, font=font); h = font.size
    bw, bh = int(w + pad[0] * 2), int(h + pad[1] * 2 + 8)
    b = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=18, fill=bg + (255,))
    d.text((bw // 2, pad[1]), txt, font=font, fill=fg, anchor='mt')
    if s != 1: b = b.resize((max(1, int(bw * s)), max(1, int(bh * s))), Image.LANCZOS)
    c.alpha_composite(b, (W // 2 - b.width // 2, int(y + bh / 2 - b.height / 2)))
def pegar(c, p, cx, cy, w, h, s=1, caja=True):
    if s <= 0.01: return
    if caja:
        bw, bh = int(w * s) + 40, int(h * s) + 40
        b = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); ImageDraw.Draw(b).rounded_rectangle((0, 0, bw - 1, bh - 1), radius=28, fill=(255, 255, 255, 255))
        c.alpha_composite(b, (int(cx - bw / 2), int(cy - bh / 2)))
    q = fitbox(p, w * s, h * s); sh = sombra(q, blur=24, op=90, dy=18); pad = (sh.width - q.width) // 2
    x, y = int(cx - q.width / 2), int(cy - q.height / 2)
    c.alpha_composite(sh, (x - pad, y - pad)); c.alpha_composite(q, (x, y))
def franja(c):
    d = ImageDraw.Draw(c); d.rectangle((0, H - 150, W, H), fill=AMAR)
    d.text((W // 2, H - 75), 'Pedidos WhatsApp +56 9 4969 1686', font=f(FB, 44), fill=CARBON, anchor='mm')
def logo_en(c, y, w, alpha=1):
    l = logo.resize((w, int(logo.height * w / logo.width)), Image.LANCZOS)
    if alpha < 1: l.putalpha(int(255 * alpha))
    c.alpha_composite(l, (W // 2 - w // 2, y))
def marca(d, x, y, ok, col=BLANCO):
    if ok: d.line((x - 22, y, x - 6, y + 18, x + 24, y - 20), fill=col, width=10, joint='curve')
    else:
        d.line((x - 18, y - 18, x + 18, y + 18), fill=BLANCO, width=10); d.line((x - 18, y + 18, x + 18, y - 18), fill=BLANCO, width=10)

def opciones(c, u, estado):
    """estado: 'pregunta' (aparecen) o 'respuesta' (verde/rojo)."""
    if MODO == 'usos':
        y0, alto = 1000, 150
        for i, op in enumerate(CFG['opciones']):
            a = 1 if estado == 'respuesta' else back((u - .6 - i * .35) / .4)
            if a <= .01: continue
            y = y0 + i * (alto + 26); x0 = 70; bw = int((W - 140) * min(1, a))
            col = CARBON + (235,)
            if estado == 'respuesta': col = (VERDE if i in OKS else (70, 74, 80)) + (255,)
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.rounded_rectangle((x0, y, x0 + bw, y + alto), radius=28, fill=col, outline=AMAR + (255,) if estado != 'respuesta' else None, width=3)
            c.alpha_composite(lay)
            if a > .6:
                d = ImageDraw.Draw(c)
                cc = AMAR if estado != 'respuesta' else (BLANCO if i in OKS else (120, 124, 130))
                d.ellipse((x0 + 26, y + 33, x0 + 110, y + 117), fill=cc)
                if estado == 'respuesta' and i in OKS: marca(d, x0 + 68, y + 75, True, VERDE)
                else: d.text((x0 + 68, y + 75), LET[i], font=f(FB, 54), fill=CARBON, anchor='mm')
                fs = f(FB, 44); ls = lineas(op, fs, W - 140 - 170)
                if len(ls) > 1: fs = f(FB, 38); ls = lineas(op, fs, W - 140 - 170)[:2]
                tcol = BLANCO if (estado != 'respuesta' or i in OKS) else (170, 174, 180)
                for k, l in enumerate(ls):
                    d.text((x0 + 140, y + alto / 2 + (k - (len(ls) - 1) / 2) * (fs.size + 6)), l, font=fs, fill=tcol, anchor='lm')
    else:
        cy, cw = (860, 320) if N == 3 else (860, 400)
        for i in range(N):
            a = 1 if estado == 'respuesta' else back((u - .6 - i * .35) / .4)
            if a <= .01: continue
            cx = (180 + i * 360) if N == 3 else (290 + i * 500)
            pegar(c, prods[i], cx, cy, cw - 40, cw - 40, a)
            d = ImageDraw.Draw(c)
            col = AMAR
            if estado == 'respuesta': col = VERDE if i in OKS else ROJO
            d.ellipse((cx - 50, cy - cw / 2 - 70, cx + 50, cy - cw / 2 + 30), fill=col)
            if estado == 'respuesta': marca(d, cx, cy - cw / 2 - 20, i in OKS)
            else: d.text((cx, cy - cw / 2 - 20), LET[i], font=f(FB, 60), fill=CARBON, anchor='mm')
            if estado == 'respuesta' and i not in OKS:
                lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle((cx - cw / 2, cy - cw / 2, cx + cw / 2, cy + cw / 2), radius=28, fill=(22, 26, 31, 150)); c.alpha_composite(lay)
            fs = f(FB, 40); ls = lineas(CFG['opciones'][i], fs, cw + 10)[:3]
            for k, l in enumerate(ls):
                d.text((cx, cy + cw / 2 + 40 + k * 50), l, font=fs, fill=BLANCO if (estado != 'respuesta' or i in OKS) else (150, 154, 160), anchor='mt')
            if PRECIOS:
                d.text((cx, cy + cw / 2 + 50 + len(ls) * 50), cl(PRECIOS[i]) + ' + IVA', font=f(FB, 46), fill=AMAR, anchor='mt')

ESC = [(0, 6.2), (6.2, 9.2), (9.2, 13.2), (13.2, 16.2)]
TOTAL = ESC[-1][1]
def frame(t):
    if t < ESC[0][1]:
        c = fondo_c.copy(); u = t
        pastilla(c, 'TRIVIA DE TALLER', f(FB, 40), 70, AMAR, CARBON, back(u / .4))
        fs = f(FB, 76); ls = lineas(CFG['pregunta'], fs, W - 120)
        if len(ls) > 3: fs = f(FB, 64); ls = lineas(CFG['pregunta'], fs, W - 120)
        for k, l in enumerate(ls): texto(c, l, fs, 200 + k * (fs.size + 14), BLANCO if k < len(ls) - 1 else AMAR, ease((u - .1 - k * .12) / .4))
        if MODO == 'usos': pegar(c, prod, W // 2, 690, 620, 400, back((u - .3) / .5))
        opciones(c, u, 'pregunta')
        n = 3 - int((u - 2.9) // 1.0)
        if 2.9 <= u and 1 <= n <= 3: pastilla(c, str(n), f(FB, 96), 1600, AMAR, CARBON, back(((u - 2.9) % 1.0) / .35))
        else: texto(c, ('Ojo: puede haber más de una correcta' if MULTI else ('¿A o B? Comenta tu respuesta' if N == 2 else '¿A, B o C? Comenta tu respuesta')), f(FM, 44), 1640, AMAR if MULTI else GRIS, ease((u - 1.6) / .4))
    elif t < ESC[1][1]:
        c = fondo_c.copy(); u = t - ESC[1][0]
        pastilla(c, RESP, f(FB, 64), 120, VERDE, BLANCO, back(u / .4))
        if MODO == 'usos': pegar(c, prod, W // 2, 690, 620, 400)
        opciones(c, u, 'respuesta')
        flash = max(0, 1 - u / .3)
        if flash > 0: c.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(200 * flash))))
    elif t < ESC[2][1]:
        c = fondo_b.copy(); u = t - ESC[2][0]
        d = ImageDraw.Draw(c); d.rectangle((0, 0, W, 230), fill=CARBON)
        texto(c, '¿Por qué?', f(FB, 70), 75, AMAR)
        fs = f(FM, 46)
        for k, l in enumerate(lineas(CFG['explicacion'], fs, W - 140)[:5]): texto(c, l, fs, 280 + k * 62, CARBON, ease((u - .1 - k * .15) / .4))
        pegar(c, prod_final or prod, W // 2, 860, 760, 520, back((u - .3) / .5), caja=False)
        box = Image.new('RGBA', (W, 520), CARBON + (240,)); c.alpha_composite(box, (0, 1250))
        texto(c, CFG['nombre'], f(FB, 50 if len(CFG['nombre']) < 32 else 44), 1290, BLANCO, ease((u - .5) / .4))
        texto(c, 'Código ' + CFG['codigo'], f(FM, 40), 1370, GRIS, ease((u - .7) / .4))
        pastilla(c, cl(CFG['precio']) + ' + IVA', f(FB, 92), 1450, AMAR, CARBON, back((u - 1.0) / .5))
        franja(c)
    else:
        c = fondo_c.copy(); u = t - ESC[3][0]
        logo_en(c, 170, 700, ease(u / .5))
        texto(c, '¿Le achuntaste?', f(FB, 84), 640, BLANCO, ease((u - .2) / .4))
        texto(c, 'Mañana viene otra trivia', f(FB, 58), 750, AMAR, ease((u - .4) / .4))
        pastilla(c, 'elsenordelostarros.cl', f(FB, 62), 930, TURQ, CARBON, back((u - .8) / .5))
        pastilla(c, 'WhatsApp +56 9 4969 1686', f(FB, 58), 1090, AMAR, CARBON, back((u - 1.1) / .5))
        texto(c, 'Precios netos · Emitimos factura', f(FM, 42), 1290, BLANCO, ease((u - 1.5) / .4))
    return c

PREV = (100, 175, 240, 320, 450)
if os.environ.get('PREVIEW'):
    for i in PREV: frame(i / FPS).convert('RGB').resize((360, 640)).save(f'{TMP}/prev{i}.jpg')
    sys.exit(0)
for i in range(int(TOTAL * FPS)):
    frame(i / FPS).convert('RGB').save(f'{TMP}/f{i:04d}.jpg', quality=90)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{TMP}/f%04d.jpg',
                '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-crf', '21', '-movflags', '+faststart',
                '-c:a', 'aac', '-b:a', '128k', OUT], check=True)
print('ok', OUT)
