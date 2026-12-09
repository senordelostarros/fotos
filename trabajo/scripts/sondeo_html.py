# Guarda el HTML de unas URLs para inspeccionar (marcas/html/*.html)
import urllib.request, os
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15'}
os.makedirs('marcas/html',exist_ok=True)
for i,u in enumerate(l.strip() for l in open('marcas/sondeo-urls.txt') if l.strip()):
    try: b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
    except Exception as e: b=('ERROR '+str(e)).encode()
    open(f'marcas/html/{i}.html','wb').write(b[:600000])
