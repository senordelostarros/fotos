# Borra productos en Jumpseller por id, listados en jumpseller/borrar.txt (un id por línea, "#" = comentario).
import os, base64, urllib.request, urllib.error
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['JS_LOGIN']}:{os.environ['JS_TOKEN']}".encode()).decode()
log = []
for l in open('jumpseller/borrar.txt'):
    pid = l.split('#')[0].strip()
    if not pid: continue
    r = urllib.request.Request(f'https://api.jumpseller.com/v1/products/{pid}.json', method='DELETE', headers={'Authorization': AUTH, 'User-Agent': 'sdt-bot'})
    try: urllib.request.urlopen(r, timeout=60); log.append(f'BORRADO {pid} {l.split("#",1)[1].strip() if "#" in l else ""}')
    except urllib.error.HTTPError as e: log.append(f'ERROR {pid}: {e.code} {e.read()[:200]}')
old = open('jumpseller/borrar-log.txt').read() if os.path.exists('jumpseller/borrar-log.txt') else ''
open('jumpseller/borrar-log.txt', 'w').write('\n'.join(log) + '\n\n' + old); print('\n'.join(log))
