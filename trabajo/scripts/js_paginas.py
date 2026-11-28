import os, json, base64, urllib.request, urllib.error
A='Basic '+base64.b64encode(f"{os.environ['JS_LOGIN']}:{os.environ['JS_TOKEN']}".encode()).decode()
def api(p,data=None,m='GET'):
    r=urllib.request.Request('https://api.jumpseller.com/v1/'+p,method=m,headers=dict({'Authorization':A,'User-Agent':'sdt-bot'},**({'Content-Type':'application/json'} if data else {})),data=json.dumps(data).encode() if data else None)
    try: return json.loads(urllib.request.urlopen(r,timeout=60).read())
    except urllib.error.HTTPError as e: raise Exception(f'{e.code} {e.read()[:300]}')
cfg=json.load(open('jumpseller/paginas.json')); log=[]
existentes={x['page']['permalink']:x['page']['id'] for x in api('pages.json')}
for pg in cfg.get('crear',[]):
    try:
        if pg['permalink'] in existentes:
            r=api(f'pages/{existentes[pg["permalink"]]}.json',{'page':pg},'PUT'); log.append('ACTUALIZADA '+pg['permalink'])
        else:
            r=api('pages.json',{'page':pg},'POST'); r=r.get('page',r); log.append(f'CREADA id {r.get("id")} /{r.get("permalink")} status {r.get("status")}')
    except Exception as e: log.append('ERROR '+pg['permalink']+' '+str(e))
for pg in cfg.get('actualizar',[]):
    try:
        i=pg.pop('id'); r=api(f'pages/{i}.json',{'page':pg},'PUT'); r=r.get('page',r); log.append(f'ACTUALIZADA id {i} titulo {r.get("title")} status {r.get("status")} /{r.get("permalink")}')
    except Exception as e: log.append('ERROR act '+str(e))
open('jumpseller/paginas-log.txt','w').write('\n'.join(log)+'\n'); print(log)
