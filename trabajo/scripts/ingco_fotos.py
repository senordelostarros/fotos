# Baja fotos de ingco.cl (sitio oficial INGCO Chile). Entrada marcas/ingco-pedir.txt (código por línea).
# Salida marcas/ingco/<COD>-<n>.jpg y marcas/ingco-log.txt
import urllib.request, re, os, html
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
os.makedirs('marcas/ingco',exist_ok=True); log=[]
for cod in [l.strip() for l in open('marcas/ingco-pedir.txt') if l.strip()]:
    try:
        t=get(f'https://ingco.cl/?s={cod}&post_type=product').decode('utf8','ignore')
        prods=sorted(set(re.findall(r'href=["\'](https?://ingco\.cl/producto/[^"\']*?-'+re.escape(cod.lower())+r'-\d+/?)["\']',t,re.I)))
        if not prods:
            prods=sorted(set('https://ingco.cl'+p for p in re.findall(r'href=["\'](/producto/[^"\']*?-'+re.escape(cod.lower())+r'-\d+/?)["\']',t,re.I)))
        if not prods: log.append(f'{cod}\tSIN_PRODUCTO'); continue
        p=get(prods[0]).decode('utf8','ignore')
        imgs=re.findall(r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)',p)
        imgs+=re.findall(r'(?:data-large_image|data-src|src)=["\']([^"\']+/(?:wp-content|uploads|media|images)[^"\']+\.(?:jpe?g|png|webp))',p,re.I)
        vistos=[]; 
        for u in imgs:
            u=html.unescape(u).split('?')[0]
            u=re.sub(r'-\d+x\d+(\.\w+)$',r'\1',u)
            if u not in vistos and 'logo' not in u.lower() and 'icon' not in u.lower(): vistos.append(u)
        n=0
        for u in vistos[:6]:
            try:
                b=get(u if u.startswith('http') else 'https://ingco.cl'+u)
                if len(b)<8000: continue
                ext=os.path.splitext(u)[1].lower() or '.jpg'
                open(f'marcas/ingco/{cod}-{n}{ext}','wb').write(b); n+=1
                if n>=3: break
            except Exception: pass
        log.append(f'{cod}\t{"OK" if n else "SIN_FOTO"}\t{n}\t{prods[0]}')
    except Exception as e: log.append(f'{cod}\tERROR\t{str(e)[:80]}')
open('marcas/ingco-log.txt','w').write('\n'.join(log)+'\n'); print('\n'.join(log))
