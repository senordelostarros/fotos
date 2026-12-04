# Exporta todos los productos de Jumpseller por API a trabajo/datos/productos-api.csv (mismas columnas que la exportación manual).
import os, json, csv, base64, urllib.request, time
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['JS_LOGIN']}:{os.environ['JS_TOKEN']}".encode()).decode()
def get(path):
    r = urllib.request.Request('https://api.jumpseller.com/v1/' + path, headers={'Authorization': AUTH, 'User-Agent': 'sdt-bot'})
    for i in range(4):
        try: return json.loads(urllib.request.urlopen(r, timeout=60).read())
        except Exception as e:
            if i == 3: raise
            time.sleep(3)
cats, seen, page = {}, set(), 1
while True:
    lote = get(f'categories.json?limit=100&page={page}')
    nuevos = [c.get('category', c) for c in lote if c.get('category', c)['id'] not in seen]
    if not nuevos: break
    for c in nuevos: seen.add(c['id']); cats[c['id']] = c
    page += 1
def nombre_cat(c):
    p = cats.get(c.get('parent_id'))
    return f"{p['name']} / {c['name']}" if p else c['name']
rows, seen, page = [], set(), 1
while True:
    lote = get(f'products.json?limit=100&page={page}')
    nuevos = [p.get('product', p) for p in lote if p.get('product', p)['id'] not in seen]
    if not nuevos: break
    for p in nuevos:
        seen.add(p['id'])
        cs = [nombre_cat(cats.get(c['id'], c)) for c in p.get('categories') or []]
        rows.append({'Permalink': p.get('permalink', ''), 'Name': p.get('name', ''), 'SKU': p.get('sku') or '',
                     'Price': p.get('price') or 0, 'Images': ','.join(i.get('url', '') for i in p.get('images') or []),
                     'Status': p.get('status', ''), 'Brand': p.get('brand') or '', 'Categories': ','.join(cs),
                     'Stock': p.get('stock', 0), 'Stock Unlimited': 'YES' if p.get('stock_unlimited') else 'NO', 'Id': p['id']})
    page += 1
with open('trabajo/datos/productos-api.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows), 'productos,', len(cats), 'categorías')
