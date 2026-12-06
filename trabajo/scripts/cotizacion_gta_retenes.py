from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
W,H=A4; C=HexColor('#1D2126'); Y=HexColor('#FFC72C'); T=HexColor('#6FC8DA'); G=HexColor('#5b646d'); L=HexColor('#e3e7eb')
out='trabajo/cotizaciones/Cotizacion_GTA_Chile_Retenes_5dic2026.pdf'
c=canvas.Canvas(out,pagesize=A4); c.setTitle('Cotización GTA Chile SpA - Herramientas para retenes y rodamientos')
def cl(v): return '$'+f'{round(v):,}'.replace(',','.')
c.setFillColor(C); c.rect(0,H-120,W,120,fill=1,stroke=0)
logo=ImageReader('trabajo/marca/logo-encabezado-ancho-v2.jpg'); iw,ih=logo.getSize(); lh=44; c.drawImage(logo,36,H-82,width=lh*iw/ih,height=lh)
c.setFillColor(Y); c.setFont('Helvetica-Bold',22); c.drawRightString(W-36,H-58,'COTIZACIÓN')
c.setFillColor(white); c.setFont('Helvetica',10); c.drawRightString(W-36,H-76,'N° 2026-1205-01'); c.drawRightString(W-36,H-90,'Fecha: 5 de diciembre de 2026')
c.setFillColor(T); c.rect(0,H-126,W,6,fill=1,stroke=0)
y=H-160; c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y,'Señores:'); c.setFont('Helvetica',9.5)
for i,t in enumerate(['GTA CHILE SPA','RUT 76.741.387-4','Giro: Obras de ingeniería','Pasaje Mirasol 775, Oficina 201','Antofagasta, Chile']): c.drawString(36,y-15-13.5*i,t)
c.setFont('Helvetica-Bold',11); c.drawString(330,y,'De:'); c.setFont('Helvetica',9.5)
for i,t in enumerate(['El Señor de los Tarros SPA','Renato González Madrid','WhatsApp +56 9 4969 1686','elsenordelostarros.cl']): c.drawString(330,y-15-13.5*i,t)
y=H-262; c.setFillColor(C); c.rect(36,y,W-72,24,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',9.5)
for x,t in [(46,'Producto'),(360,'Cant.'),(405,'P. unitario'),(500,'Total')]: c.drawString(x,y+8,t)
items=[('img-sam-a3605.jpg','Extractor e instalador de retenes','Marca SAM PRO TOOLS · Código A3605 · estuche plástico',
        ['Anillos de distintos diámetros para instalar retenes a escuadra','Extractor de tornillo para retirar retenes sin dañar el alojamiento','Uso en mantención de motores y equipos','Ordenado en maletín rígido'],106150),
       ('img-sam-dnd0026.jpg','Kit instalador de retenes y rodamientos','17 piezas · SAM PRO TOOLS · Código DND0026 · 10 a 38 mm',
        ['Discos de empuje de 10 a 38 mm','3 mangos de distintos largos','Instala retenes y rodamientos sin golpear la pista','Ordenado en maletín rígido'],47289)]
neto=0; rh=150
for img,n,sub,bul,p in items:
    y-=rh; c.setStrokeColor(L); c.setFillColor(white); c.rect(36,y,W-72,rh,fill=1,stroke=1)
    c.drawImage(ImageReader('trabajo/cotizaciones/'+img),44,y+10,width=120,height=rh-20,preserveAspectRatio=True,anchor='c',mask='auto')
    c.setFillColor(C); c.setFont('Helvetica-Bold',10); c.drawString(176,y+rh-22,n)
    c.setFont('Helvetica',8); c.setFillColor(G); c.drawString(176,y+rh-36,sub)
    c.setFont('Helvetica',8.5)
    for i,t in enumerate(bul): c.drawString(176,y+rh-58-14*i,'• '+t)
    neto+=p
    c.setFillColor(C); c.setFont('Helvetica',10); c.drawString(368,y+rh-22,'1'); c.drawString(405,y+rh-22,cl(p)); c.setFont('Helvetica-Bold',10); c.drawRightString(W-44,y+rh-22,cl(p))
y-=70; iva=round(neto*0.19)
for i,(k,v) in enumerate([('Neto',neto),('IVA 19%',iva)]):
    c.setFont('Helvetica',10); c.setFillColor(C); c.drawString(400,y+46-16*i,k); c.drawRightString(W-46,y+46-16*i,cl(v))
c.setFillColor(Y); c.rect(390,y-6,W-426,26,fill=1,stroke=0); c.setFillColor(C); c.setFont('Helvetica-Bold',12); c.drawString(400,y+3,'TOTAL'); c.drawRightString(W-46,y+3,cl(neto+iva))
y-=50; c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y,'Condiciones'); c.setFont('Helvetica',9.5); c.setFillColor(G)
for i,t in enumerate(['• Precios netos en pesos chilenos; se agrega IVA 19%. Emitimos factura.','• Validez de la cotización: 15 días.','• Despacho a Antofagasta por transporte a convenir; costo de envío no incluido.','• Sujeto a disponibilidad de stock al momento de confirmar la compra.']): c.drawString(36,y-16-14*i,t)
c.setFillColor(C); c.rect(0,0,W,46,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',10)
c.drawCentredString(W/2,26,'El Señor de los Tarros SPA · Insumos para talleres automotrices e industria'); c.setFillColor(Y); c.setFont('Helvetica',9); c.drawCentredString(W/2,12,'WhatsApp +56 9 4969 1686 · elsenordelostarros.cl')
c.save(); print(out, neto, iva, neto+iva)
