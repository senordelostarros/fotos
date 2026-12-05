from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
W,H=A4; C=HexColor('#1D2126'); Y=HexColor('#FFC72C'); T=HexColor('#6FC8DA'); G=HexColor('#5b646d'); L=HexColor('#e3e7eb'); V=HexColor('#2ea05a')
out='trabajo/cotizaciones/Cotizacion_Ditec_Eliminadores_Olores_1dic2026.pdf'
c=canvas.Canvas(out,pagesize=A4); c.setTitle('Cotización Ditec - Eliminadores de olores')
def cl(v): return '$'+f'{round(v):,}'.replace(',','.')
c.setFillColor(C); c.rect(0,H-120,W,120,fill=1,stroke=0)
logo=ImageReader('trabajo/marca/logo-encabezado-ancho-v2.jpg'); iw,ih=logo.getSize(); lh=44; c.drawImage(logo,36,H-82,width=lh*iw/ih,height=lh)
c.setFillColor(Y); c.setFont('Helvetica-Bold',22); c.drawRightString(W-36,H-58,'COTIZACIÓN')
c.setFillColor(white); c.setFont('Helvetica',10); c.drawRightString(W-36,H-76,'N° 2026-1201-01'); c.drawRightString(W-36,H-90,'Fecha: 1 de diciembre de 2026')
c.setFillColor(T); c.rect(0,H-126,W,6,fill=1,stroke=0)
y=H-160; c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y,'Señores:'); c.setFont('Helvetica',10)
for i,t in enumerate(['Ditec','Atención: Sr. Marcelo Maturana']): c.drawString(36,y-15-14*i,t)
c.setFont('Helvetica-Bold',11); c.drawString(330,y,'De:'); c.setFont('Helvetica',10)
for i,t in enumerate(['El Señor de los Tarros SPA','Renato González Madrid','WhatsApp +56 9 4969 1686','elsenordelostarros.cl']): c.drawString(330,y-15-14*i,t)
# banner descuento
y=H-262; c.setFillColor(Y); c.roundRect(36,y,W-72,38,8,fill=1,stroke=0); c.setFillColor(C)
c.setFont('Helvetica-Bold',15); c.drawCentredString(W/2,y+20,'15% DE DESCUENTO comprando 12 unidades')
c.setFont('Helvetica',9.5); c.drawCentredString(W/2,y+7,'Precio con descuento por cada producto al llevar 12 unidades o más')
# tabla
y=H-300; c.setFillColor(C); c.rect(36,y,W-72,24,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',9.5)
for x,t in [(46,'Producto'),(300,'Cant.'),(340,'P. lista'),(400,'Dcto.'),(445,'P. unitario'),(512,'Total')]: c.drawString(x,y+8,t)
items=[('img-eox-eo05.jpg','Air Refresher Fresh EOX','Tratamiento de olores · Código EO05F01 · lata 100 ml',['Encapsula y elimina olores de forma permanente','Aroma fresco que dura semanas','No deja residuos ni manchas','Aroma Fresh'],7990),
('img-acpro.jpg','AC-Pro Cleaner eliminador de olores','Prodiquim · aerosol 450 ml',['Ataca químicamente la fuente del mal olor','Ideal para sistemas de aire acondicionado','No daña plásticos ni piezas eléctricas','No mancha tapices'],22900)]
neto=0; rh=140
for img,n,sub,bul,p in items:
    y-=rh; c.setStrokeColor(L); c.setFillColor(white); c.rect(36,y,W-72,rh,fill=1,stroke=1)
    c.drawImage(ImageReader('trabajo/cotizaciones/'+img),44,y+10,width=56,height=rh-20,preserveAspectRatio=True,anchor='c',mask='auto')
    c.setFillColor(C); c.setFont('Helvetica-Bold',10); c.drawString(110,y+rh-22,n)
    c.setFont('Helvetica',8.5); c.setFillColor(G); c.drawString(110,y+rh-36,sub)
    for i,t in enumerate(bul): c.drawString(110,y+rh-56-13*i,'• '+t)
    pu=round(p*0.85); tot=12*pu; neto+=tot
    c.setFillColor(C); c.setFont('Helvetica',10); c.drawString(306,y+rh-22,'12'); c.drawString(340,y+rh-22,cl(p))
    c.setFillColor(V); c.setFont('Helvetica-Bold',10); c.drawString(400,y+rh-22,'-15%')
    c.setFillColor(C); c.drawString(445,y+rh-22,cl(pu)); c.drawRightString(W-44,y+rh-22,cl(tot))
    c.setFont('Helvetica',8); c.setFillColor(G); c.drawString(340,y+rh-36,'Ahorro: '+cl(12*(p-pu)))
y-=80; iva=round(neto*0.19)
for i,(k,v) in enumerate([('Neto',neto),('IVA 19%',iva)]):
    c.setFont('Helvetica',10); c.setFillColor(C); c.drawString(400,y+50-16*i,k); c.drawRightString(W-46,y+50-16*i,cl(v))
c.setFillColor(Y); c.rect(390,y-4,W-426,26,fill=1,stroke=0); c.setFillColor(C); c.setFont('Helvetica-Bold',12); c.drawString(400,y+5,'TOTAL'); c.drawRightString(W-46,y+5,cl(neto+iva))
c.setFillColor(G); c.setFont('Helvetica',9); c.drawString(36,y+50,'Precio por menos de 12 unidades (precio lista):')
c.drawString(36,y+36,'• Air Refresher Fresh EOX 100 ml: '+cl(7990)+' + IVA'); c.drawString(36,y+22,'• AC-Pro Cleaner 450 ml: '+cl(22900)+' + IVA')
y-=50; c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y,'Condiciones'); c.setFont('Helvetica',9.5); c.setFillColor(G)
for i,t in enumerate(['• Precios netos en pesos chilenos; se agrega IVA 19%. Emitimos factura.','• Descuento de 15% aplicable al comprar 12 unidades o más de cada producto.','• Validez de la cotización: 15 días.','• Despacho en 24 horas. Sin costo dentro de Américo Vespucio en compras sobre $50.000 + IVA.','• Sujeto a disponibilidad de stock al momento de confirmar. Hoja de seguridad (HDS) a solicitud.']): c.drawString(36,y-16-14*i,t)
c.setFillColor(C); c.rect(0,0,W,46,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',10)
c.drawCentredString(W/2,26,'El Señor de los Tarros SPA · Insumos para talleres automotrices e industria'); c.setFillColor(Y); c.setFont('Helvetica',9); c.drawCentredString(W/2,12,'WhatsApp +56 9 4969 1686 · elsenordelostarros.cl')
c.save(); print(out, neto, iva, neto+iva)
