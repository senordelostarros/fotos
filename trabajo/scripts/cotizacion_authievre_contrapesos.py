from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
W,H=A4; C=HexColor('#1D2126'); Y=HexColor('#FFC72C'); T=HexColor('#6FC8DA'); G=HexColor('#5b646d'); L=HexColor('#e3e7eb')
out='trabajo/cotizaciones/Cotizacion_Authievre_contrapesos_28dic2026.pdf'
c=canvas.Canvas(out,pagesize=A4); c.setTitle('Cotización Authievre Motors Center')
def cl(v): return '$'+f'{round(v):,}'.replace(',','.')
c.setFillColor(C); c.rect(0,H-120,W,120,fill=1,stroke=0)
logo=ImageReader('trabajo/marca/logo-encabezado-ancho-v2.jpg'); iw,ih=logo.getSize(); lh=44; c.drawImage(logo,36,H-82,width=lh*iw/ih,height=lh)
c.setFillColor(Y); c.setFont('Helvetica-Bold',22); c.drawRightString(W-36,H-58,'COTIZACIÓN')
c.setFillColor(white); c.setFont('Helvetica',10); c.drawRightString(W-36,H-76,'N° 2026-1228-01'); c.drawRightString(W-36,H-90,'Fecha: 28 de diciembre de 2026')
c.setFillColor(T); c.rect(0,H-126,W,6,fill=1,stroke=0)
y=H-160; c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y,'Señores:'); c.setFont('Helvetica',9.5)
c.drawString(36,y-15,'AUTHIEVRE MOTORS CENTER'); c.drawString(36,y-29,'Sucursal Américo Vespucio'); c.drawString(36,y-43,'Atención: Francisco')
c.setFont('Helvetica-Bold',11); c.drawString(330,y,'De:'); c.setFont('Helvetica',9.5)
for i,t in enumerate(['El Señor de los Tarros SPA','Renato González Madrid','WhatsApp +56 9 4969 1686','elsenordelostarros.cl']): c.drawString(330,y-15-13.5*i,t)
y=H-262; c.setFillColor(C); c.rect(36,y,W-72,24,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',9.5)
for x,t in [(46,'Producto'),(330,'Cant.'),(395,'P. unitario'),(500,'Total')]: c.drawString(x,y+8,t)
items=[('Contrapesos adhesivos THORTOOLS','1 caja',1,39900)]
neto=0; rh=150
for n,u,q,p in items:
    y-=rh; c.setStrokeColor(L); c.setFillColor(white); c.rect(36,y,W-72,rh,fill=1,stroke=1)
    c.drawImage(ImageReader('trabajo/fotos-clientes/plomo-ta0510-rec.jpg'),44,y+6,width=136,height=138,preserveAspectRatio=True); c.setFillColor(C); c.setFont('Helvetica-Bold',10); c.drawString(190,y+80,n); c.setFont('Helvetica',9); c.setFillColor(G); c.drawString(190,y+64,'Código TA0510 · para auto y camioneta');c.drawString(190,y+52,'Plomo adhesivo de 5 y 10 g');c.drawString(190,y+40,'5 y 10 g x 4 = 60 g por tira');c.drawString(190,y+28,'Unidad de venta: caja de 100 tiras'); c.setFillColor(C)
    c.setFont('Helvetica',10); c.drawString(338,y+72,u); c.drawString(395,y+72,cl(p)); c.setFont('Helvetica-Bold',10); c.drawRightString(W-44,y+72,cl(p*q))
    neto+=p*q
y-=70; iva=round(neto*0.19)
for i,(k,v) in enumerate([('Neto',neto),('IVA 19%',iva)]):
    c.setFont('Helvetica',10); c.setFillColor(C); c.drawString(400,y+46-16*i,k); c.drawRightString(W-46,y+46-16*i,cl(v))
c.setFillColor(Y); c.rect(390,y-6,W-426,26,fill=1,stroke=0); c.setFillColor(C); c.setFont('Helvetica-Bold',12); c.drawString(400,y+3,'TOTAL'); c.drawRightString(W-46,y+3,cl(neto+iva))
y-=50; c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y,'Condiciones'); c.setFont('Helvetica',9.5); c.setFillColor(G)
for i,t in enumerate(['• Precios netos en pesos chilenos; se agrega IVA 19%. Emitimos factura.','• Validez de la cotización: 15 días.','• Despacho en 24 horas; sin costo en Santiago en compras sobre $30.000 + IVA.','• Sujeto a disponibilidad de stock al momento de confirmar la compra.']): c.drawString(36,y-16-14*i,t)
c.setFillColor(C); c.rect(0,0,W,46,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',10)
c.drawCentredString(W/2,26,'El Señor de los Tarros SPA · Insumos para talleres automotrices e industria'); c.setFillColor(Y); c.setFont('Helvetica',9); c.drawCentredString(W/2,12,'WhatsApp +56 9 4969 1686 · elsenordelostarros.cl')
c.save(); print(out, neto, iva, neto+iva)
