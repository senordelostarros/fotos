import os, json, base64, urllib.request, urllib.error
A='Basic '+base64.b64encode(f"{os.environ['JS_LOGIN']}:{os.environ['JS_TOKEN']}".encode()).decode()
out=[]
for p in ['pages.json','pages/2918133.json','pages/2316292.json','pages/categories.json','page_categories.json','pages/categories/1021877.json']:
    try:
        b=urllib.request.urlopen(urllib.request.Request('https://api.jumpseller.com/v1/'+p,headers={'Authorization':A,'User-Agent':'sdt-bot'}),timeout=60).read()
        d=json.loads(b)
        def strip(x):
            if isinstance(x,dict): return {k:('<...>' if k=='body' else strip(v)) for k,v in x.items()}
            if isinstance(x,list): return [strip(i) for i in x]
            return x
        out.append(f'{p}\t200\t{json.dumps(strip(d),ensure_ascii=False)[:1500]}')
    except urllib.error.HTTPError as e: out.append(f'{p}\t{e.code}')
open('jumpseller/sondeo.txt','w').write('\n'.join(out)+'\n')
