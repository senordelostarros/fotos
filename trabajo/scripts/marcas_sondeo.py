# Sondeo: prueba URLs candidatas de sitios oficiales y anota estado + imágenes que contienen el código.
import urllib.request, re, json
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15'}
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30); b=r.read(); return r.status, r.headers.get('Content-Type',''), b, r.url
    except Exception as e: return str(e)[:80], '', b'', u
pruebas={
 'truper': [('14234','14234')],
 'wadfow': [('WWQ1D14',None)],
 'bahco': [('SL25L',None)],
 'irimo': [('070421',None)],
 'kendo': [('90274',None)],
 'crossman': [('99-089',None)],
 'tactix': [('320230',None)],
 'delius': [('244808',None)],
 'action': [('64826004',None)],
 'thortools': [('KEP100',None)],
}
urls={
 'truper':['https://www.truper.com/ficha_merca/ficha-print.php?code={cod}','https://www.truper.com/catalogo/producto/{cod}','https://www.truper.com/producto/{cod}'],
 'wadfow':['https://www.wadfow.com/search?keyword={cod}','https://wadfow.com/?s={cod}','https://www.wadfow.cl/search?q={cod}','https://wadfow.cl/?s={cod}&post_type=product'],
 'bahco':['https://www.bahco.com/int_es/catalogsearch/result/?q={cod}','https://www.bahco.com/int_en/catalogsearch/result/?q={cod}'],
 'irimo':['https://www.irimo.com/es/search?q={cod}','https://irimo.es/?s={cod}'],
 'kendo':['https://www.kendo-tools.com/search?q={cod}','https://kendo.cl/?s={cod}&post_type=product','https://www.kendotools.com/search?q={cod}'],
 'crossman':['https://www.crossman.com.tw/search?q={cod}','https://crossman.cl/?s={cod}&post_type=product'],
 'tactix':['https://tactix.com.au/?s={cod}&post_type=product','https://www.tactix.com.au/search?q={cod}'],
 'delius':['https://delius.cl/?s={cod}&post_type=product','https://www.delius.cl/search?q={cod}'],
 'action':['https://action.cl/?s={cod}&post_type=product','https://www.actiontools.cl/search?q={cod}'],
 'thortools':['https://thortools.cl/?s={cod}&post_type=product','https://www.thortools.cl/search?q={cod}'],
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
