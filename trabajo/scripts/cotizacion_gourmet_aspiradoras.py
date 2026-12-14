from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
W,H=A4; C=HexColor('#1D2126'); Y=HexColor('#FFC72C'); T=HexColor('#6FC8DA'); G=HexColor('#5b646d'); L=HexColor('#e3e7eb'); F=HexColor('#f4f6f8')
out='trabajo/cotizaciones/Cotizacion_Gourmet_Aspiradoras_YATO_14dic2026.pdf'
c=canvas.Canvas(out,pagesize=A4); c.setTitle('Cotización Sociedad Gourmet J&T SpA - Aspiradoras YATO')
def cl(v): return '$'+f'{round(v):,}'.replace(',','.')
c.setFillColor(C); c.rect(0,H-120,W,120,fill=1,stroke=0)
logo=ImageReader('trabajo/marca/logo-encabezado-ancho-v2.jpg'); iw,ih=logo.getSize(); lh=44; c.drawImage(logo,36,H-82,width=lh*iw/ih,height=lh)
c.setFillColor(Y); c.setFont('Helvetica-Bold',22); c.drawRightString(W-36,H-58,'COTIZACIÓN')
c.setFillColor(white); c.setFont('Helvetica',10); c.drawRightString(W-36,H-76,'N° 2026-1214-01'); c.drawRightString(W-36,H-90,'Fecha: 14 de diciembre de 2026')
c.setFillColor(T); c.rect(0,H-126,W,6,fill=1,stroke=0)
y=H-156; c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y,'Señores:'); c.setFont('Helvetica',9.5)
for i,t in enumerate(['SOCIEDAD GOURMET J&T SPA','Atención: Sr. Julián']): c.drawString(36,y-15-13.5*i,t)
c.setFont('Helvetica-Bold',11); c.drawString(330,y,'De:'); c.setFont('Helvetica',9.5)
for i,t in enumerate(['El Señor de los Tarros SPA','Renato González Madrid','WhatsApp +56 9 4969 1686','elsenordelostarros.cl']): c.drawString(330,y-15-13.5*i,t)
y=H-232; c.setFillColor(C); c.setFont('Helvetica-Bold',12); c.drawString(36,y,'Dos opciones de aspiradora seco-húmedo YATO')
c.setFont('Helvetica',9); c.setFillColor(G); c.drawString(36,y-14,'Se cotizan como alternativas: elija la que mejor se ajuste a su uso.')
items=[('OPCIÓN 1','img-YT85701.jpg','Aspiradora de taller 30 L · 1400 W','YATO · Código YT85701',
        ['Succión 18 kPa · depósito de 30 L','Uso en seco y mojado, regulación en 2 etapas','Filtro HEPA, tubo telescópico antiestático','Enchufe para herramientas con arranque automático','Función soplador · carcasa metálica · cable 5 m'],137489),
       ('OPCIÓN 2','img-YT85710.jpg','Aspiradora industrial 70 L · 2400 W','YATO · Código YT85710',
        ['Succión 18 kPa · depósito de 70 L','Uso en seco y mojado, regulación en 2 etapas','Filtros HEPA y de espuma','Boquilla ancha, tubo largo antiestático, ruedas sólidas','Carcasa metálica · cable 5 m'],274989)]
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
rows=[('','Opción 1 · YT85701','Opción 2 · YT85710'),('Potencia','1400 W','2400 W (más potente)'),('Depósito','30 L','70 L (más del doble)'),
      ('Filtros','HEPA','HEPA + espuma'),('Movilidad','Compacta, ocupa poco espacio','Ruedas sólidas, boquilla ancha'),
      ('Extras','Enchufe para herramientas y soplador','Pensada para superficies grandes'),('Ideal para','Taller y limpieza diaria','Hoteles, oficinas, comercios, edificios'),
      ('Precio neto',cl(137489),cl(274989))]
y-=10; x0,x1,x2=36,150,370; rw=16
for i,(a,b,d) in enumerate(rows):
    y-=rw
    if i==0: c.setFillColor(C); c.rect(36,y,W-72,rw,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',9)
    else:
        c.setFillColor(F if i%2 else white); c.rect(36,y,W-72,rw,fill=1,stroke=0); c.setFillColor(C); c.setFont('Helvetica-Bold',8.5); c.drawString(x0+8,y+5,a); c.setFont('Helvetica',8.5)
    c.drawString(x1,y+5,b); c.drawString(x2,y+5,d)
y-=26; c.setFillColor(C); c.setFont('Helvetica-Bold',8.8)
c.drawString(36,y,'Recomendación: si la limpieza es diaria y en espacios acotados, la Opción 1 rinde y cuesta la mitad.')
c.setFont('Helvetica',8.8); c.drawString(36,y-13,'Para superficies grandes o mucha suciedad y agua, la Opción 2 se vacía menos veces y trabaja más rápido.')
y-=34; c.setFont('Helvetica-Bold',10.5); c.drawString(36,y,'Condiciones'); c.setFont('Helvetica',8.8); c.setFillColor(G)
for i,t in enumerate(['• Precios netos en pesos chilenos; se agrega IVA 19%. Emitimos factura. Validez: 15 días.','• Despacho en 24 horas; sin costo dentro de Américo Vespucio en compras sobre $50.000 + IVA.','• Sujeto a disponibilidad de stock al momento de confirmar la compra.']): c.drawString(36,y-14-13*i,t)
c.setFillColor(C); c.rect(0,0,W,40,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',9.5)
c.drawCentredString(W/2,23,'El Señor de los Tarros SPA · Insumos para talleres automotrices e industria'); c.setFillColor(Y); c.setFont('Helvetica',8.5); c.drawCentredString(W/2,10,'WhatsApp +56 9 4969 1686 · elsenordelostarros.cl')
c.save(); print(out, y)
