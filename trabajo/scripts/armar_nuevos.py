"""Arma jumpseller/crear.json con productos nuevos de la lista dic-2026 que tienen foto oficial.
Uso: python3 armar_nuevos.py yato|ingco"""
import csv, re, glob, json, sys, html, unicodedata
MARCA = sys.argv[1].lower()
L = {r['CODIGO'].strip(): r for r in csv.DictReader(open('trabajo/datos/lista-precios-dic-2026.csv'))}
P = list(csv.DictReader(open('trabajo/datos/productos-api.csv')))
norm = lambda s: re.sub(r'[\s/\-]+', '', s.upper())
skus = {norm(p['SKU']) for p in P if p['SKU']}
BASE = 'https://senordelostarros.github.io/fotos/'

SIGLAS = r'\b(obd|eobd|led|uv|lcd|usb|hss|tin|co|crmo|cr-v|pe|pu|pvc|lm|ip\d+|sk\d\w*|ph\d|pz\d|sl|t\d+|e\d+|m\d+|xl|2xl|l|ac)\b'
def nombre(t):
    t = ' '.join(t.strip().split('\n')[0].split()).strip(' .-')
    if len(t) > 95 and '.' in t[:95]: t = t[:t.index('.')]
    if sum(c.isupper() for c in t) > 0.6 * sum(c.isalpha() for c in t):
        t = t.lower()
        t = re.sub(SIGLAS, lambda m: m.group(0).upper(), t)
        t = re.sub(r'(\d)\s?v\b', r'\1 V', t); t = re.sub(r'(\d)\s?ah\b', r'\1 Ah', t, flags=re.I)
        t = re.sub(r'(\d)\s?kw\b', r'\1 kW', t); t = re.sub(r'(\d)\s?nm\b', r'\1 Nm', t)
        t = re.sub(r'\bco-hss\b', 'Co-HSS', t, flags=re.I); t = re.sub(r'\byato\b', 'YATO', t); t = re.sub(r'\bingco\b', 'INGCO', t)
    t = t.replace('JUEGGO', 'JUEGO').replace('INALAMBRCIA', 'INALÁMBRICA').replace('trasferencia', 'transferencia').replace('Pistola pintada', 'Pistola de pintar')
    t = re.sub(r'\s+', ' ', t).strip(' .,:')
    return t[0].upper() + t[1:]

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:90]

def descripcion(nom, txt, cod, marca=None):
    ls = [' '.join(l.split()) for l in txt.split('\n')][1:]
    ls = [l for l in ls if l]
    out, li = [f'<p>{html.escape(nom)}.</p>'], []
    for l in ls:
        if re.match(r'^[●•\-–]\s*', l) or (':' in l and len(l) < 70):
            li.append(html.escape(re.sub(r'^[●•\-–]\s*', '', l)))
        else:
            if li: out.append('<ul>' + ''.join(f'<li>{x}</li>' for x in li) + '</ul>'); li = []
            out.append(f'<p>{html.escape(l)}</p>')
    if li: out.append('<ul>' + ''.join(f'<li>{x}</li>' for x in li) + '</ul>')
    out.append(f'<p>Código {cod} · Marca {marca or MARCA.upper()}.</p>')
    out.append('<p><b>Producto a pedido: despacho en 2 a 4 días hábiles.</b> Precio neto + IVA. Emitimos factura.</p>')
    return ''.join(out)

R = [  # (regex sobre texto en minúscula, categoría)
 (r'inal[aá]mbric|\b18 ?v\b|\b12 ?v\b.*chicharra|3[,.]6 ?v|bater[ií]a de (litio|iones)|cargador de bateria\b(?!s)|esmeril|mini esmeril', 'Herramientas eléctricas y neumáticas / Eléctricas e Inalámbricas'),
 (r'neum[aá]tic|acople|manguera|carrete', 'Herramientas eléctricas y neumáticas / Neumáticas y Aire'),
 (r'vapor|hidrolav|aspirador', 'Herramientas eléctricas y neumáticas / Otros'),
 (r'fusible|conectores el|cargador de bater[ií]as|arranque|inversor|rectificador|voltaje|tensi[oó]n', 'Diagnóstico y herramienta especial / Electricidad Automotriz'),
 (r'scanner|probador|comprobador|medidor|tester|refract[oó]metro|aire acondicionado|fugas|vac[ií]o', 'Diagnóstico y herramienta especial / Diagnóstico y Medición'),
 (r'freno', 'Diagnóstico y herramienta especial / Frenos'),
 (r'axial|direcci[oó]n', 'Diagnóstico y herramienta especial / Suspensión y Dirección'),
 (r'pist[oó]n|inyector|buj[ií]as|inducci[oó]n|radios', 'Diagnóstico y herramienta especial / Motor y Distribución'),
 (r'extractor', 'Diagnóstico y herramienta especial / Extractores y Prensas'),
 (r'filtro|jarro|recogedor|bomba|grasa|aceite', 'Equipamiento de taller / Lubricación y Fluidos'),
 (r'l[aá]mpara|linterna|foco', 'Equipamiento de taller / Iluminación'),
 (r'gata|gato', 'Equipamiento de taller / Levante'),
 (r'caja|tablero|mes[oó]n|carro|piso de taller|asiento|platos? magn|porta herramientas|organizador', 'Equipamiento de taller / Carros y Almacenaje'),
 (r'guante', 'Seguridad e higiene / Guantes'),
 (r'pantal[oó]n|calcet|zapat|chaqueta|overol', 'Seguridad e higiene / Ropa y Calzado de Trabajo'),
 (r'golillas|remaches|abrazadera|tornillos? autorr', 'Insumos de taller / Fijación y Sujeción'),
 (r'disco|lija', 'Insumos de taller / Abrasivos'),
 (r'dado|chicharra|extensi[oó]n|adaptador', 'Herramientas manuales / Dados y Chicharras'),
 (r'destornillador|puntillas|puntas', 'Herramientas manuales / Destornilladores y Puntas'),
 (r'llave', 'Herramientas manuales / Llaves'),
 (r'alicate|tenaza|napole[oó]n|cortafr', 'Herramientas manuales / Alicates y Tenazas'),
 (r'martillo|combo|maceta', 'Herramientas manuales / Martillos y Combos'),
 (r'cuchilla|corta ?cart[oó]n|cuchillo|tijera|huincha|flex[oó]metro|nivel|escuadra|l[aá]piz|sierra|segueta|escofina|lima', 'Herramientas manuales / Corte y Medición'),
 (r'juego|set|malet', 'Herramientas manuales / Juegos y Maletas'),
]
def categoria(t):
    t = t.lower()
    for rx, c in R:
        if re.search(rx, t): return c
    return 'Herramientas manuales / Otras herramientas'

DE = {}
if MARCA == 'otras':
    for l in open('marcas/de-log.txt'):
        x = l.rstrip('\n').split('\t')
        if len(x) > 4 and x[1] == 'OK' and int(x[4]) >= 400: DE[x[0]] = x
def fotos(cod):
    if MARCA == 'otras':
        if cod not in DE: return []
        b = cod.replace('/', '_')
        return [BASE + f for f in sorted(glob.glob(f'marcas/de/{b}-*.jpg'))[:3]]
    if MARCA == 'yato':
        c = cod.upper().replace('YT', 'YT-').replace('YT--', 'YT-')
        fs = sorted(glob.glob(f'yato/raw/{c}-*.jpg'))
    else:
        fs = sorted(glob.glob(f'marcas/ingco/{cod}-*.jpg'))
    return [BASE + f for f in fs[:3]]

out, vistos, sinfoto = [], set(), []
for cod, r in L.items():
    if (MARCA != 'otras' and r['MARCA'].upper() != MARCA.upper()) or (MARCA == 'otras' and r['MARCA'] in ('YATO', 'INGCO')) or norm(cod) in skus or norm(cod) in vistos: continue
    vistos.add(norm(cod))
    im = fotos(cod)
    if not im: sinfoto.append(cod); continue
    nom = nombre(r['DESCRIPCION'])
    if MARCA == 'ingco' and 'ingco' not in nom.lower(): pass
    out.append({'nombre': nom, 'sku': cod, 'precio': round(float(r['PRECIO_NETO']) * 1.1), 'ilimitado': True, 'stock': 0,
                'marca': (r['MARCA'].strip() if MARCA == 'otras' else MARCA.upper()), 'categoria': categoria(nom + ' ' + r['DESCRIPCION'][:200]),
                'permalink': slug(nom + ' ' + cod), 'descripcion': descripcion(nom, r['DESCRIPCION'], cod, r['MARCA'].strip()), 'imagenes': im})
import os
A = f'trabajo/datos/nuevos-{MARCA}-ajustes.json'
if os.path.exists(A):
    A = json.load(open(A))
    out = [x for x in out if x['sku'] not in A.get('omitir', [])]
    for x in out:
        n = A.get('nombres', {}).get(x['sku'])
        if n: x['nombre'] = n
        x['categoria'] = A.get('categorias', {}).get(x['sku'], x['categoria'])
for x in out:
    n = x['nombre']
    n = re.sub(r'"t"', '"T"', n); n = re.sub(r'\ballen\b', 'Allen', n); n = re.sub(r'\btorx\b', 'Torx', n)
    n = n.replace('Dado Impacto hex largo ', 'Dado de impacto largo ').replace('Dado impacto hex largo ', 'Dado de impacto largo ')
    n = re.sub(r'(\d)mm\b', r'\1 mm', n)
    x['nombre'] = n
    x['permalink'] = slug(n + ' ' + x['sku'])
    x['descripcion'] = re.sub(r'^<p>.*?</p>', '<p>' + html.escape(n) + '.</p>', x['descripcion'], count=1)
json.dump(out, open(f'trabajo/datos/nuevos-{MARCA}.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), 'con foto ·', len(sinfoto), 'sin foto')
