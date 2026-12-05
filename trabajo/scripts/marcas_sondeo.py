# Sondeo: prueba URLs candidatas de sitios oficiales y anota estado + imágenes que contienen el código.
import urllib.request, re, json
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15'}
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30); b=r.read(); return r.status, r.headers.get('Content-Type',''), b, r.url
    except Exception as e: return str(e)[:80], '', b'', u
pruebas={
 'truper': [('PTI-300','14234'),('GRAS-3',None),('MEA-200X',None)],
 'ingco': [('HKSPAR1082',None),('HKSD0818',None),('HTCS221321',None)],
}
urls={
 'truper':['https://www.truper.com/media/import/imagenes/{num}.jpg','https://www.truper.com/buscar?q={cod}','https://www.truper.com/index.php?route=product/search&search={cod}','https://www.truper.com/catalogo/buscar?search={cod}','https://www.truper.com/productos/busqueda?search={cod}'],
 'ingco':['https://www.ingco.com/search?keyword={cod}','https://www.ingco.com/en/search?keyword={cod}','https://www.ingcotools.com/search?q={cod}','https://ingco.cl/?s={cod}&post_type=product','https://www.ingco.cl/search?q={cod}','https://ingco.com.co/search?q={cod}','https://www.ingco.com.mx/search?q={cod}','https://ingcoperu.com/?s={cod}&post_type=product'],
}
out=[]
for marca,items in pruebas.items():
    for cod,num in items:
        for t in urls[marca]:
            if '{num}' in t and not num: continue
            u=t.format(cod=cod,num=num)
            st,ct,b,fin=get(u)
            txt=b.decode('utf8','ignore') if 'html' in ct or 'json' in ct else ''
            imgs=sorted(set(re.findall(r'(?:src|data-src|href)=["\']([^"\']+\.(?:jpg|jpeg|png|webp)[^"\']*)',txt)))
            con=[i for i in imgs if cod.lower().replace('-','') in i.lower().replace('-','')][:5]
            links=sorted(set(re.findall(r'href=["\']([^"\']*'+re.escape(cod.lower())+r'[^"\']*)',txt.lower())))[:5]
            out.append({'marca':marca,'cod':cod,'url':u,'final':fin,'estado':st,'tipo':ct,'bytes':len(b),'imgs_cod':con,'links_cod':links,'n_imgs':len(imgs)})
json.dump(out,open('marcas/sondeo.json','w'),indent=1,ensure_ascii=False)
