import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insta import f, FB, FM, FR, CARBON, TURQ, AMAR, BLANCO, recortar, colocar
from PIL import Image, ImageDraw
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
W, H = 1080, 1350; OUT = R + 'trabajo/tecnicos/torque/'; os.makedirs(OUT, exist_ok=True)
FOTO = R + 'ms-llave-de-torque-cuadrante-12-dual-nm-y-ftlb-20-100-nm-y-15-75-lbpie.jpg'
GR = (90, 98, 108); ROJO = (214, 69, 65); VERDE = (46, 160, 90)
logo = Image.open(R + 'trabajo/marca/logo-000.png').convert('RGBA')
def wrap(d, t, fo, mw):
    out, cur = [], ''
    for w in t.split():
        s = (cur + ' ' + w).strip()
        if d.textlength(s, font=fo) <= mw: cur = s
        else: out.append(cur); cur = w
    return out + [cur]
def para(d, t, x, y, fo, mw, fill, gap=10):
    for l in wrap(d, t, fo, mw): d.text((x, y), l, font=fo, fill=fill); y += fo.size + gap
    return y
def base(n, titulo):
    c = Image.new('RGB', (W, H), BLANCO); d = ImageDraw.Draw(c)
    d.rectangle([0, 0, W, 150], fill=CARBON)
    l = logo.resize((int(logo.width * 100 / logo.height), 100)); c.paste(l, (40, 25), l)
    d.text((W - 50, 75), f'{n}/5', font=f(FB, 40), fill=AMAR, anchor='rm')
    if titulo: d.text((70, 200), titulo, font=f(FB, 62), fill=CARBON); d.rectangle([70, 285, 230, 295], fill=AMAR)
    d.rectangle([0, H - 70, W, H], fill=AMAR); d.text((W // 2, H - 35), 'Tips de taller · El Señor de los Tarros', font=f(FM, 30), fill=CARBON, anchor='mm')
    if titulo: colocar(c, recortar(FOTO), (160, 1010, W - 160, 1260))
    return c, d
# 1 portada
c = Image.new('RGB', (W, H), CARBON); d = ImageDraw.Draw(c)
l = logo.resize((int(logo.width * 150 / logo.height), 150)); c.paste(l, ((W - l.width) // 2, 60), l)
d.text((W // 2, 300), 'TIP DE TALLER', font=f(FB, 40), fill=TURQ, anchor='mm')
y = 360
for t, col in (('¿Estás usando', BLANCO), ('mal tu llave', BLANCO), ('de torque?', AMAR)):
    d.text((W // 2, y), t, font=f(FB, 96), fill=col, anchor='mt'); y += 112
d.rounded_rectangle([90, 730, W - 90, 1170], radius=36, fill=BLANCO); colocar(c, recortar(FOTO), (130, 760, W - 130, 1140))
d.text((W // 2, 1240), '3 errores que la descalibran · desliza >>', font=f(FM, 38), fill=AMAR, anchor='mm')
c.save(OUT + '1-portada.jpg', quality=92)
# 2 para qué sirve
c, d = base(2, 'Para qué sirve')
y = para(d, 'Aprieta pernos y tuercas al torque exacto que indica el fabricante.', 70, 340, f(FB, 46), W - 140, CARBON)
y = para(d, 'Si aprietas de más, puedes romper el perno o barrer el hilo. Si aprietas de menos, se suelta con la vibración.', 70, y + 30, f(FR, 40), W - 140, GR)
d.text((70, y + 50), 'Se usa en:', font=f(FB, 42), fill=CARBON); y += 120
for t in ('Tuercas de rueda', 'Tapa de culata y cárter', 'Bujías y piezas de aluminio'):
    d.ellipse([75, y + 12, 99, y + 36], fill=AMAR); d.text((120, y), t, font=f(FM, 42), fill=CARBON); y += 72
c.save(OUT + '2-para-que-sirve.jpg', quality=92)
# 3 cómo se usa
c, d = base(3, 'Cómo se usa')
y = 350
for i, (t, s) in enumerate((('Busca el torque', 'Está en el manual del vehículo o de la pieza, en Nm o lb·pie.'),
                            ('Marca el valor', 'Gira el mango hasta que la escala muestre el torque exacto.'),
                            ('Aprieta hasta el "clic"', 'Tira suave y parejo. Cuando suena el clic, detente: ya está.')), 1):
    d.ellipse([70, y, 150, y + 80], fill=AMAR); d.text((110, y + 40), str(i), font=f(FB, 48), fill=CARBON, anchor='mm')
    d.text((180, y + 2), t, font=f(FB, 46), fill=CARBON); yy = para(d, s, 180, y + 64, f(FR, 38), W - 250, GR)
    y = max(yy, y + 150) + 40
c.save(OUT + '3-como-se-usa.jpg', quality=92)
# 4 errores
c, d = base(4, 'Errores que la descalibran')
y = 350
for t, s in (('Guardarla apretada', 'Después de usarla, déjala en el valor más bajo de la escala (no bajo cero).'),
             ('Usarla para soltar pernos', 'Para soltar usa un barrote o una llave común.'),
             ('Seguir apretando después del clic', 'El clic avisa que llegaste. Más fuerza = más torque del indicado.')):
    d.ellipse([70, y + 4, 130, y + 64], fill=ROJO); d.text((100, y + 34), 'X', font=f(FB, 38), fill=BLANCO, anchor='mm')
    d.text((155, y + 6), t, font=f(FB, 42), fill=CARBON); y = para(d, s, 155, y + 66, f(FR, 36), W - 225, GR) + 40
d.rounded_rectangle([70, y + 10, W - 70, y + 190], radius=24, fill=(234, 247, 239))
d.text((110, y + 40), 'Tip:', font=f(FB, 40), fill=VERDE); para(d, 'manda a revisar su calibración una vez al año o si se cayó.', 200, y + 40, f(FM, 36), W - 320, CARBON)
c.save(OUT + '4-errores.jpg', quality=92)
# 5 cierre
c, d = base(5, None)
d.rounded_rectangle([90, 190, W - 90, 760], radius=36, fill=(245, 247, 248)); colocar(c, recortar(FOTO), (130, 220, W - 130, 730))
y = para(d, 'Llave de torque 1/2" dual 20-100 Nm YATO', 90, 800, f(FB, 50), W - 180, CARBON)
d.text((90, y + 10), 'Código YT-07413 · escala en Nm y lb·pie', font=f(FR, 36), fill=GR)
d.rounded_rectangle([90, y + 80, 640, y + 180], radius=50, fill=AMAR); d.text((365, y + 130), '$131.989 + IVA', font=f(FB, 52), fill=CARBON, anchor='mm')
d.text((90, y + 220), 'WhatsApp +56 9 4969 1686 · elsenordelostarros.cl', font=f(FM, 34), fill=CARBON)
d.text((90, y + 270), 'Guárdalo para tu próximo trabajo', font=f(FB, 36), fill=(74, 160, 178))
c.save(OUT + '5-producto.jpg', quality=92)
print('ok')
