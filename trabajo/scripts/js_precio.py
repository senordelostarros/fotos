# Cambia precio/stock/descripción/imagenes (imagenes = lista de URLs: agrega nuevas y borra las viejas) de productos por id (precio y descripcion opcionales). Lee jumpseller/precio.json: [{"id":..,"precio":..,"nota":".."}]
import os, json, base64, urllib.request, urllib.error, datetime
def api(path, data=None, m='GET'):
    r = urllib.request.Request('https://api.jumpseller.com/v1/' + path, method=m, data=json.dumps(data).encode() if data else None,
                               headers={'Authorization': AUTH, 'Content-Type': 'application/json', 'User-Agent': 'sdt-bot'})
    b = urllib.request.urlopen(r, timeout=90).read(); return json.loads(b) if b.strip() else {}
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['JS_LOGIN']}:{os.environ['JS_TOKEN']}".encode()).decode()
log = [f'{datetime.datetime.utcnow():%Y-%m-%d %H:%M} UTC']
for it in json.load(open('jumpseller/precio.json')):
    body = {'product': {}}
    if 'precio' in it: body['product']['price'] = it['precio']
    if 'descripcion' in it: body['product']['description'] = it['descripcion']
    if 'stock' in it: body['product']['stock'] = it['stock']
    if 'nombre' in it: body['product']['name'] = it['nombre']
    if 'marca' in it: body['product']['brand'] = it['marca']
    if 'estado' in it: body['product']['status'] = it['estado']
    if not body['product']: body = None
    r = urllib.request.Request(f"https://api.jumpseller.com/v1/products/{it['id']}.json", method='PUT' if body else 'GET', data=json.dumps(body).encode() if body else None,
                               headers={'Authorization': AUTH, 'Content-Type': 'application/json', 'User-Agent': 'sdt-bot'})
    try:
        p = json.loads(urllib.request.urlopen(r, timeout=60).read()); p = p.get('product', p)
        log.append(f"OK {it['id']} {p.get('name')} precio {p.get('price')} {it.get('nota','')}")
    except urllib.error.HTTPError as e: log.append(f"ERROR {it['id']}: {e.code} {e.read()[:200]}"); continue
    if it.get('imagenes'):
        try:
            full = api(f"products/{it['id']}.json"); full = full.get('product', full)
            viejas = [i.get('image', i).get('id') for i in full.get('images', [])]
            for u in it['imagenes']: api(f"products/{it['id']}/images.json", {'image': {'url': u}}, 'POST')
            for iid in viejas: api(f"products/{it['id']}/images/{iid}.json", None, 'DELETE')
            log.append(f"   fotos: {len(it['imagenes'])} nuevas, {len(viejas)} borradas")
        except urllib.error.HTTPError as e: log.append(f"   ERROR fotos: {e.code} {e.read()[:200]}")
old = open('jumpseller/precio-log.txt').read() if os.path.exists('jumpseller/precio-log.txt') else ''
open('jumpseller/precio-log.txt', 'w').write('\n'.join(log) + '\n\n' + old); print('\n'.join(log))
