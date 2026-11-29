import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insta import f, FB, FM, FR, CARBON, TURQ, AMAR, BLANCO, recortar, colocar
from PIL import Image, ImageDraw
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
OUT = R + 'trabajo/tecnicos/escaner/'
W, H = 1080, 1350
logo = Image.open(R + 'trabajo/marca/logo-000.png').convert('RGBA')
def tablet(c, box):
    d = ImageDraw.Draw(c); x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=34, fill=(200, 16, 46))
    d.rounded_rectangle([x0 + 34, y0, x1 - 34, y1], radius=20, fill=(42, 46, 53))
    d.text(((x0 + x1) // 2, y0 + 30), 'X431 PRO 3 · 10.1"', font=f(FB, 26), fill=BLANCO, anchor='mm')
    sx0, sy0, sx1, sy1 = x0 + 52, y0 + 58, x1 - 52, y1 - 20
    d.rounded_rectangle([sx0, sy0, sx1, sy1], radius=10, fill=(222, 228, 240))
    cols = [(200, 16, 46), (46, 110, 185), (31, 125, 76), (232, 117, 26), (108, 80, 166), (47, 154, 168), (182, 136, 46), (91, 100, 116)]
    gw, gh = (sx1 - sx0 - 50) / 4, (sy1 - sy0 - 36) / 2
    for i, col in enumerate(cols):
        cx = sx0 + 10 + (i % 4) * (gw + 10); cy = sy0 + 12 + (i // 4) * (gh + 12)
        d.rounded_rectangle([cx, cy, cx + gw, cy + gh], radius=10, fill=col)
c = Image.new('RGB', (W, H), CARBON); d = ImageDraw.Draw(c)
l = logo.resize((int(logo.width * 150 / logo.height), 150)); c.paste(l, ((W - l.width) // 2, 60), l)
d.text((W // 2, 300), 'COMPARATIVA', font=f(FB, 40), fill=TURQ, anchor='mm')
y = 360
for t, col in (('Launch X431 Pro 3', BLANCO), ('vs', AMAR), ('Foxwell i70BT', BLANCO)):
    d.text((W // 2, y), t, font=f(FB, 84), fill=col, anchor='mt'); y += 100
d.rounded_rectangle([60, 700, W - 60, 1170], radius=36, fill=BLANCO)
tablet(c, (95, 800, 525, 1070))
d.text((310, 1110), 'Launch X431 Pro 3', font=f(FB, 32), fill=CARBON, anchor='mm')
colocar(c, recortar(OUT + 'img-000.png'), (565, 760, W - 95, 1080))
d.text((790, 1110), 'Foxwell i70BT', font=f(FB, 32), fill=CARBON, anchor='mm')
d.text((W // 2, 1250), '¿Cuál conviene a tu taller?', font=f(FM, 40), fill=AMAR, anchor='mm')
c.save(OUT + 'portada.jpg', quality=92)
print('ok')
