# Crea productos en Jumpseller vía API desde jumpseller/crear.json (lista). No crea si el SKU ya existe.
import os, json, time, base64, urllib.request, urllib.error
L, T = os.environ['JS_LOGIN'], os.environ['JS_TOKEN']
AUTH = 'Basic ' + base64.b64encode(f'{L}:{T}'.encode()).decode()
def api(p, data=None, m='GET'):
    r = urllib.request.Request('https://api.jumpseller.com/v1/' + p, method=m, headers={'Authorization': AUTH, 'Content-Type': 'application/json', 'User-Agent': 'sdt-bot'}, data=json.dumps(data).encode() if data else None)
    try: return json.loads(urllib.request.urlopen(r, timeout=60).read())
    except urllib.error.HTTPError as e: raise Exception(f'{e.code} {e.read()[:300]}')
log = []
cats = []; pg = 1
seen = set()
while pg <= 30:
    cs = [c.get('category', c) for c in api(f'categories.json?limit=100&page={pg}')]
    nuevos = [c for c in cs if c.get('id') not in seen]
    if not nuevos: break
    cats += nuevos; seen |= {c.get('id') for c in nuevos}; pg += 1
for it in json.load(open('jumpseller/crear.json')):
    try:
        ex = api('products/search.json?query=' + urllib.request.quote(it['sku']))
        if any((x.get('product', x).get('sku') or '') == it['sku'] for x in ex):
            log.append(f'YA EXISTE sku {it["sku"]}, no se crea'); continue
        ruta = [x.strip().lower() for x in it.get('categoria', '').split(' / ') if x.strip()]
        cat = [c for c in cats if c.get('name', '').strip().lower() == ruta[0] and not c.get('parent_id')] if ruta else []
        if cat and len(ruta) > 1:
            hijo = [c for c in cats if c.get('name', '').strip().lower() == ruta[1] and c.get('parent_id') == cat[0]['id']]
            if hijo: cat = hijo + cat
        prod = {'name': it['nombre'], 'price': it['precio'], 'sku': it['sku'], 'stock': it.get('stock', 10), 'status': 'available',
                'description': it.get('descripcion', ''), 'brand': it.get('marca', ''), 'permalink': it.get('permalink')}
        if it.get('barcode'): prod['barcode'] = it['barcode']
        if it.get('ilimitado'): prod['stock_unlimited'] = True
        if cat: prod['categories'] = [{'id': c['id']} for c in cat]
        p = api('products.json', {'product': prod}, 'POST'); p = p.get('product', p)
        log.append(f'CREADO {p.get("name")} id {p["id"]} precio {p.get("price")} permalink {p.get("permalink")} categoria {" / ".join(c["name"] for c in reversed(cat)) if cat else "(ninguna)"}')
        for u in it.get('imagenes', []):
            api(f'products/{p["id"]}/images.json', {'image': {'url': u}}, 'POST'); log.append('   foto OK'); time.sleep(0.3)
    except Exception as e: log.append(f'ERROR {it.get("sku")}: {e}')
    time.sleep(0.5)
old = open('jumpseller/crear-log.txt').read() if os.path.exists('jumpseller/crear-log.txt') else ''
open('jumpseller/crear-log.txt', 'w').write('\n'.join(log) + '\n\n' + old); print('\n'.join(log))
