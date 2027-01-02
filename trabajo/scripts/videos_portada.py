"""Actualiza el bloque 'Mira nuestros videos' de la portada (banner.html).
Uso: python3 trabajo/scripts/videos_portada.py trabajo/reels-23dic
Crea portadas JPG livianas y escribe las 3 tarjetas dentro de banner.html (entre VIDEOS-INI y VIDEOS-FIN)."""
import os, re, subprocess, sys
car=sys.argv[1].rstrip('/'); B='https://senordelostarros.github.io/fotos/'
orden=[('uso-real-','Bomba del día'),('trivia-','Trivia de taller')]
html=''
for pre,tit in orden:
    for f in sorted(os.listdir(car)):
        if f.startswith(pre) and f.endswith('.mp4'):
            v=f'{car}/{f}'; p=v[:-4]+'-poster.jpg'
            t='15' if pre=='uso-real-' else '2.5'
            subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',t,'-i',v,'-frames:v','1','-vf','scale=360:-2','-q:v','5',p],check=True)
            html+=f'<a href="{B}{v}" target="_blank" rel="noopener"><img loading="lazy" src="{B}{p}" alt="{tit}"><i></i><b>{tit}</b></a>'
# formato Ficha de taller (desde 2 ene 2027): la ficha con etiqueta BOMBA va primero
import json
fichas=[f for f in sorted(os.listdir(car)) if f.startswith('ficha-') and f.endswith('.mp4')]
def es_bomba(f):
    try: return 'BOMBA' in json.load(open(f'{car}/{f[:-4]}.json'))['etiqueta'].upper()
    except Exception: return False
for f in sorted(fichas,key=lambda f: not es_bomba(f)):
    tit='Bomba del día' if es_bomba(f) else 'Ficha de taller'
    v=f'{car}/{f}'; p=v[:-4]+'-poster.jpg'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','4','-i',v,'-frames:v','1','-vf','scale=360:-2','-q:v','5',p],check=True)
    html+=f'<a href="{B}{v}" target="_blank" rel="noopener"><img loading="lazy" src="{B}{p}" alt="{tit}"><i></i><b>{tit}</b></a>'
s=open('banner.html').read()
s,n=re.subn(r'<!--VIDEOS-INI-->.*?<!--VIDEOS-FIN-->','<!--VIDEOS-INI-->'+html+'<!--VIDEOS-FIN-->',s,flags=re.S)
assert n==1
open('banner.html','w').write(s); print('ok', html.count('<a '),'videos')
