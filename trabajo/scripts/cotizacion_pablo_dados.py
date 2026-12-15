from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
W,H=A4; C=HexColor('#1D2126'); Y=HexColor('#FFC72C'); T=HexColor('#6FC8DA'); G=HexColor('#5b646d'); L=HexColor('#e3e7eb'); F=HexColor('#f4f6f8')
out='trabajo/cotizaciones/Cotizacion_Pablo_Rafael_Dados_3-8_15dic2026.pdf'
c=canvas.Canvas(out,pagesize=A4); c.setTitle('Cotización Pablo Rafael - Juegos de dados 3/8')
def cl(v): return '$'+f'{round(v):,}'.replace(',','.')
c.setFillColor(C); c.rect(0,H-120,W,120,fill=1,stroke=0)
logo=ImageReader('trabajo/marca/logo-encabezado-ancho-v2.jpg'); iw,ih=logo.getSize(); lh=44; c.drawImage(logo,36,H-82,width=lh*iw/ih,height=lh)
c.setFillColor(Y); c.setFont('Helvetica-Bold',22); c.drawRightString(W-36,H-58,'COTIZACIÓN')
c.setFillColor(white); c.setFont('Helvetica',10); c.drawRightString(W-36,H-76,'N° 2026-1215-01'); c.drawRightString(W-36,H-90,'Fecha: 15 de diciembre de 2026')
c.setFillColor(T); c.rect(0,H-126,W,6,fill=1,stroke=0)
y=H-156; c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y,'Señores:'); c.setFont('Helvetica',9.5)
for i,t in enumerate(['Atención: Sr. Pablo Rafael']): c.drawString(36,y-15-13.5*i,t)
c.setFont('Helvetica-Bold',11); c.drawString(330,y,'De:'); c.setFont('Helvetica',9.5)
for i,t in enumerate(['El Señor de los Tarros SPA','Renato González Madrid','WhatsApp +56 9 4969 1686','elsenordelostarros.cl']): c.drawString(330,y-15-13.5*i,t)
y=H-232; c.setFillColor(C); c.setFont('Helvetica-Bold',12); c.drawString(36,y,'Dos opciones de juego de dados hexagonales 3/8"')
c.setFont('Helvetica',9); c.setFillColor(G); c.drawString(36,y-14,'Se cotizan como alternativas: elija la que mejor se ajuste a su uso.')
items=[('OPCIÓN 1','img-YT38561.jpg','Juego de dados 3/8" · 22 piezas','YATO · Código YT38561 · acero CrV',
        ['17 dados de 6 a 22 mm, perfil AS-Drive','Chicharra de 72 dientes, 200 mm','Barrote corredizo 200 mm y cardán','2 extensiones: 75 y 150 mm','Maletín'],52789),
       ('OPCIÓN 2','img-B3020M.jpg','Juego de dados 3/8" · 20 piezas','FIXMAN · Código B3020M',
        ['Dados hexagonales de 8 a 22 mm','Chicharra','Barrote corredizo y cardán','2 extensiones','Maletín'],43989)]
rh=128; y-=24
for tag,img,n,sub,bul,p in items:
    y-=rh; c.setStrokeColor(L); c.setFillColor(white); c.rect(36,y,W-72,rh,fill=1,stroke=1)
    c.drawImage(ImageReader('trabajo/cotizaciones/'+img),44,y+8,width=110,height=rh-16,preserveAspectRatio=True,anchor='c',mask='auto')
    c.setFillColor(Y); c.rect(176,y+rh-24,62,16,fill=1,stroke=0); c.setFillColor(C); c.setFont('Helvetica-Bold',8.5); c.drawCentredString(207,y+rh-19,tag)
    c.setFont('Helvetica-Bold',10.5); c.drawString(246,y+rh-20,n)
    c.setFont('Helvetica',8); c.setFillColor(G); c.drawString(176,y+rh-38,sub)
    c.setFont('Helvetica',8.5); c.setFillColor(C)
    for i,t in enumerate(bul): c.drawString(176,y+rh-54-13*i,'• '+t)
    iva=round(p*0.19)
    c.setFont('Helvetica',8.5); c.setFillColor(G); c.drawRightString(W-46,y+44,'Neto '+cl(p)+' + IVA '+cl(iva))
    c.setFillColor(Y); c.rect(W-176,y+10,130,24,fill=1,stroke=0); c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawRightString(W-54,y+18,'Total '+cl(p+iva))
    y-=8
y-=20; c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y,'¿Cuál le conviene?')
rows=[('','Opción 1 · YATO YT38561','Opción 2 · FIXMAN B3020M'),('Piezas','22','20'),('Dados','17 · de 6 a 22 mm','De 8 a 22 mm (sin 6 y 7 mm)'),
      ('Perfil del dado','AS-Drive: menos riesgo de redondear','Hexagonal estándar'),('Chicharra','72 dientes, 200 mm','Incluida'),
      ('Accesorios','Barrote, cardán, 2 extensiones','Barrote, cardán, 2 extensiones'),('Ideal para','Uso diario en taller, pernos apretados','Uso general a menor costo'),
      ('Precio neto',cl(52789),cl(43989))]
y-=10; x0,x1,x2=36,150,370; rw=16
for i,(a,b,d) in enumerate(rows):
    y-=rw
    if i==0: c.setFillColor(C); c.rect(36,y,W-72,rw,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',9)
    else:
        c.setFillColor(F if i%2 else white); c.rect(36,y,W-72,rw,fill=1,stroke=0); c.setFillColor(C); c.setFont('Helvetica-Bold',8.5); c.drawString(x0+8,y+5,a); c.setFont('Helvetica',8.5)
    c.drawString(x1,y+5,b); c.drawString(x2,y+5,d)
y-=26; c.setFillColor(C); c.setFont('Helvetica-Bold',8.8)
c.drawString(36,y,'Recomendación: para trabajo diario en taller, la YATO suma las medidas 6 y 7 mm y el perfil AS-Drive.')
c.setFont('Helvetica',8.8); c.drawString(36,y-13,'Si no necesita medidas chicas, la FIXMAN cubre de 8 a 22 mm con los mismos accesorios y $8.800 menos.')
y-=34; c.setFont('Helvetica-Bold',10.5); c.drawString(36,y,'Condiciones'); c.setFont('Helvetica',8.8); c.setFillColor(G)
for i,t in enumerate(['• Precios netos en pesos chilenos; se agrega IVA 19%. Emitimos factura. Validez: 15 días.','• Despacho en 24 horas; sin costo dentro de Américo Vespucio en compras sobre $50.000 + IVA.','• Sujeto a disponibilidad de stock al momento de confirmar la compra.']): c.drawString(36,y-14-13*i,t)
c.setFillColor(C); c.rect(0,0,W,40,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',9.5)
c.drawCentredString(W/2,23,'El Señor de los Tarros SPA · Insumos para talleres automotrices e industria'); c.setFillColor(Y); c.setFont('Helvetica',8.5); c.drawCentredString(W/2,10,'WhatsApp +56 9 4969 1686 · elsenordelostarros.cl')
c.save(); print(out, y)
