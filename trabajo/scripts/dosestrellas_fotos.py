# Busca fotos de productos en dosestrellas.cl (distribuidor) por código del proveedor.
# Lee marcas/de-pedir.txt (CODIGO;MARCA). Entra a la ficha del producto y guarda hasta 3 fotos grandes:
# marcas/de/<COD>-N.jpg ; log marcas/de-log.txt (COD, estado, sku, nombre, ancho)
import urllib.request, urllib.parse, re, os, html, time, io
from PIL import Image
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
norm=lambda s: re.sub(r'[^A-Z0-9]','',s.upper())
os.makedirs('marcas/de',exist_ok=True)
for f in os.listdir('marcas/de'): os.remove('marcas/de/'+f)
log=[]
ITEM=re.compile(r'<div class="item"><a href="(ficha/[^"]+)"[^>]*><img src="([^"]+)".*?class="sku">sku: (\d+)</a><a [^>]*class="name">([^<]+)</a>',re.S)
for linea in open('marcas/de-pedir.txt'):
    if ';' not in linea: continue
    cod,marca=[x.strip() for x in linea.split(';',1)]
    try: t=get('https://dosestrellas.cl/busquedas?buscar='+urllib.parse.quote(cod)).decode('utf8','ignore')
    except Exception as e: log.append(f'{cod}\tERROR\t{e}'); continue
    res='SIN_PRODUCTO'
    for ficha,img,sku,nombre in ITEM.findall(t):
        nombre=html.unescape(nombre).strip()
        if norm(cod) not in [norm(x) for x in re.findall(r'#\s*([^\s(]+)',nombre)]: continue
        urls=[img]
        try:
            f=get('https://dosestrellas.cl/'+ficha).decode('utf8','ignore')
            a=f.find('slider-ficha-for'); b=f.find('slider-ficha-nav', a)
            gal=f[a:b] if a>0 and b>a else ''
            urls=list(dict.fromkeys(re.findall(r'https://dosestrellas-ecommerce\.s3\.amazonaws\.com/imagenes/productos/[^"\' )]+',gal)))[:6] or urls
        except Exception: pass
        fotos=[]
        for u in urls:
            try:
                b=get(u); w,h=Image.open(io.BytesIO(b)).size; fotos.append((w,b))
            except Exception: pass
        fotos.sort(key=lambda x:-x[0])
        base=cod.replace('/','_')
        for k,(w,b) in enumerate(fotos[:3]): open(f'marcas/de/{base}-{k}.jpg','wb').write(b)
        res=f'OK\t{sku}\t{nombre}\t{fotos[0][0] if fotos else 0}' if fotos else 'SIN_FOTO'
        break
    log.append(f'{cod}\t{res}'); time.sleep(0.3)
open('marcas/de-log.txt','w').write('\n'.join(log)+'\n')
print(sum('\tOK\t' in l for l in log),'OK de',len(log))
