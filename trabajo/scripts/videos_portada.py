"""Actualiza el bloque 'Mira nuestros videos' de la portada.
Uso: python3 trabajo/scripts/videos_portada.py trabajo/reels-23dic
Crea portadas (poster) JPG y escribe videos.json en la raíz del repo."""
import json, os, subprocess, sys
car=sys.argv[1].rstrip('/')
orden=[('uso-real-','Bomba del día'),('trivia-','Trivia de taller')]
vids=[]
for pre,tit in orden:
    for f in sorted(os.listdir(car)):
        if f.startswith(pre) and f.endswith('.mp4'):
            v=f'{car}/{f}'; p=v[:-4]+'-poster.jpg'
            t='15' if pre=='uso-real-' else '2.5'
            subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',t,'-i',v,'-frames:v','1','-vf','scale=540:-2','-q:v','4',p],check=True)
            vids.append({'v':v,'p':p,'t':tit})
json.dump({'videos':vids},open('videos.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(vids,ensure_ascii=False,indent=1))
