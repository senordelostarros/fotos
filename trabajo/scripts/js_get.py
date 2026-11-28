import os, json, base64, urllib.request, urllib.error
A='Basic '+base64.b64encode(f"{os.environ['JS_LOGIN']}:{os.environ['JS_TOKEN']}".encode()).decode()
def get(u,auth=True):
    r=urllib.request.Request(u,headers=dict({'User-Agent':'Mozilla/5.0 sdt-bot'},**({'Authorization':A} if auth else {})))
    return urllib.request.urlopen(r,timeout=60)
for pid in open('jumpseller/get.txt').read().split():
    if pid=='pages':
        out={}
        for ep in ('pages.json','pages/categories.json','pages/2316292.json','pages/2918133.json'):
            try: out[ep]=json.loads(get('https://api.jumpseller.com/v1/'+ep).read())
            except urllib.error.HTTPError as e: out[ep]=f'HTTP {e.code} {e.read()[:200]}'
        for path in ('/blog','/blog/llave-de-torque-errores','/llave-de-torque-errores','/rincon-del-mecanico','/blog/rincon-del-mecanico','/pages','/blog/blog'):
            try:
                r=get('https://elsenordelostarros.cl'+path,False); h=r.read().decode('utf8','ignore'); out['URL '+path]=f'{r.status} final={r.url} error={"pudimos encontrar" in h} torque={"torque" in h.lower()}'
            except urllib.error.HTTPError as e: out['URL '+path]=f'HTTP {e.code}'
        import re
        for path in ('/llave-de-torque-errores','/blog','/'):
            try:
                h=get('https://elsenordelostarros.cl'+path,False).read().decode('utf8','ignore')
                out['LINKS '+path]=sorted(set(re.findall(r'<a[^>]+href="([^"]*)"[^>]*>(?:\s|<[^>]+>)*([^<]{0,40})',h)))
                out['LINKS '+path]=[x for x in out['LINKS '+path] if 'blog' in (x[0]+x[1]).lower() or 'rinc' in (x[0]+x[1]).lower()]
            except Exception as e: out['LINKS '+path]=str(e)
        json.dump(out,open('jumpseller/get-pages.json','w'),indent=1,ensure_ascii=False); continue
    p=json.loads(get(f'https://api.jumpseller.com/v1/products/{pid}.json').read()); p=p.get('product',p)
    for k in ('description','images'): p.pop(k,None)
    open(f'jumpseller/get-{pid}.json','w').write(json.dumps(p,indent=1,ensure_ascii=False))
