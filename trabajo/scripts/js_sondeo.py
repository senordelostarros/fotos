import os, json, base64, urllib.request, urllib.error
A='Basic '+base64.b64encode(f"{os.environ['JS_LOGIN']}:{os.environ['JS_TOKEN']}".encode()).decode()
out=[]
for p in ['pages.json','pages/categories.json','themes.json','menus.json','navigation.json','store/info.json','hooks.json','jsapps.json','apps.json','custom_fields.json']:
    try:
        b=urllib.request.urlopen(urllib.request.Request('https://api.jumpseller.com/v1/'+p,headers={'Authorization':A,'User-Agent':'sdt-bot'}),timeout=60).read()
        out.append(f'{p}\t200\t{b[:300].decode("utf-8","ignore")}')
    except urllib.error.HTTPError as e: out.append(f'{p}\t{e.code}')
    except Exception as e: out.append(f'{p}\tERR {e}')
open('jumpseller/sondeo.txt','w').write('\n'.join(out)+'\n')
