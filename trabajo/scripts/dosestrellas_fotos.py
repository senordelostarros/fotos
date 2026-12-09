# Busca fotos de productos en dosestrellas.cl (distribuidor) por código del proveedor.
# Lee marcas/de-pedir.txt (CODIGO;MARCA por línea). Guarda marcas/de/<COD>.jpg y log marcas/de-log.txt
import urllib.request, urllib.parse, re, os, html, time
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15'}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
norm=lambda s: re.sub(r'[^A-Z0-9]','',s.upper())
os.makedirs('marcas/de',exist_ok=True); log=[]
for linea in open('marcas/de-pedir.txt'):
    if ';' not in linea: continue
    cod,marca=[x.strip() for x in linea.split(';',1)]
    try:
        t=get('https://dosestrellas.cl/busquedas?buscar='+urllib.parse.quote(cod)).decode('utf8','ignore')
    except Exception as e:
        log.append(f'{cod}\tERROR\t{e}'); continue
    hecho=False
    for m in re.finditer(r'(https://dosestrellas-ecommerce\.s3\.amazonaws\.com/imagenes/productos/[^"\' )]+)',t):
        seg=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' | ',t[m.end():m.end()+1500]))
        nm=re.search(r'sku: (\d+) \| \| ([^|]+)',seg)
        if not nm: continue
        nombre=html.unescape(nm.group(2)).strip()
        codigos=[norm(x) for x in re.findall(r'#\s*([^\s(]+)',nombre)]
        if norm(cod) in codigos:
            try:
                b=get(m.group(1)); open(f'marcas/de/{cod.replace("/","_")}.jpg','wb').write(b)
                log.append(f'{cod}\tOK\t{nm.group(1)}\t{nombre}\t{m.group(1)}'); hecho=True
            except Exception as e: log.append(f'{cod}\tERROR_IMG\t{e}')
            break
    if not hecho and not any(l.startswith(cod+'\t') for l in log): log.append(f'{cod}\tSIN_PRODUCTO')
    time.sleep(0.4)
open('marcas/de-log.txt','w').write('\n'.join(log)+'\n')
print(sum('\tOK\t' in l for l in log),'OK de',len(log))
