from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
import textwrap
W,H=A4; C=HexColor('#1D2126'); Y=HexColor('#FFC72C'); T=HexColor('#6FC8DA'); G=HexColor('#5b646d'); L=HexColor('#e3e7eb')
import sys
NETO=int(sys.argv[1]) if len(sys.argv)>1 else 169890
CLI=sys.argv[2] if len(sys.argv)>2 else ''
ATN=sys.argv[3] if len(sys.argv)>3 else ''
NUM=sys.argv[4] if len(sys.argv)>4 else '2026-1203-01'
FECHA=sys.argv[5] if len(sys.argv)>5 else '3 de diciembre de 2026'
out=sys.argv[6] if len(sys.argv)>6 else 'trabajo/cotizaciones/Cotizacion_Gata_Caiman_DOGU_3T_3dic2026.pdf'
c=canvas.Canvas(out,pagesize=A4); c.setTitle('Cotización Gata caimán DOGU 3 ton')
def cl(v): return '$'+f'{round(v):,}'.replace(',','.')
c.setFillColor(C); c.rect(0,H-120,W,120,fill=1,stroke=0)
logo=ImageReader('trabajo/marca/logo-encabezado-ancho-v2.jpg'); iw,ih=logo.getSize(); c.drawImage(logo,36,H-82,width=44*iw/ih,height=44)
c.setFillColor(Y); c.setFont('Helvetica-Bold',22); c.drawRightString(W-36,H-58,'COTIZACIÓN')
c.setFillColor(white); c.setFont('Helvetica',10); c.drawRightString(W-36,H-76,'N° '+NUM); c.drawRightString(W-36,H-90,'Fecha: '+FECHA)
c.setFillColor(T); c.rect(0,H-126,W,6,fill=1,stroke=0)
y=H-158; c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y,'Señores:'); c.setFont('Helvetica',10)
if CLI:
    c.setFillColor(C); c.setFont('Helvetica',10); c.drawString(36,y-15,CLI); c.drawString(36,y-29,'Atención: '+ATN)
else:
    c.setStrokeColor(L); c.line(36,y-20,280,y-20); c.line(36,y-38,280,y-38); c.setFillColor(G); c.setFont('Helvetica',8); c.drawString(36,y-30,'Empresa'); c.drawString(36,y-48,'Atención')
c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(330,y,'De:'); c.setFont('Helvetica',10)
for i,t in enumerate(['El Señor de los Tarros SPA','Renato González Madrid','WhatsApp +56 9 4969 1686','elsenordelostarros.cl']): c.drawString(330,y-15-14*i,t)
# producto
y=H-250; c.setFillColor(C); c.setFont('Helvetica-Bold',16); c.drawString(36,y,'Gata caimán perfil bajo 3 toneladas · Aluminio')
c.setFont('Helvetica',10); c.setFillColor(G); c.drawString(36,y-16,'Marca DOGU · Modelo KN102105')
img=ImageReader('trabajo/cotizaciones/img-gata-dogu-kn102105.jpg')
c.setStrokeColor(L); c.roundRect(36,y-215,220,185,10,fill=0,stroke=1); c.drawImage(img,46,y-207,width=200,height=170,preserveAspectRatio=True,anchor='c')
desc=('Gata caimán de perfil bajo, fabricada en aluminio de alta resistencia, ideal para talleres mecánicos y trabajos exigentes. '
 'Su diseño liviano incluye asa de transporte que facilita su manipulación, y sus ruedas de fierro giratorias en 360° permiten un posicionamiento preciso y sin esfuerzo. '
 'Incorpora sistema de bomba dual para una elevación rápida y eficiente. Diseño patentado para trabajo pesado, con durabilidad y rendimiento profesional.')
c.setFillColor(C); c.setFont('Helvetica',9.5); yy=y-42
for ln in textwrap.wrap(desc,62): c.drawString(272,yy,ln); yy-=13.5
yy-=6; c.setFont('Helvetica-Bold',9.5)
for b in ['Perfil bajo: entra bajo autos rebajados (83 mm)','Bomba dual: sube rápido con pocos bombeos','Aluminio: solo 27,6 kg, fácil de mover']:
    c.setFillColor(Y); c.circle(276,yy+3,3,fill=1,stroke=0); c.setFillColor(C); c.drawString(284,yy,b); yy-=14
# ficha tecnica
y=y-238; c.setFillColor(C); c.setFont('Helvetica-Bold',12); c.drawString(36,y,'Ficha técnica')
rows=[('Modelo','KN102105'),('Tipo','Gata caimán'),('Capacidad de carga','3 toneladas'),('Altura mínima','83 mm'),('Altura máxima','465 mm'),('Dimensiones embalaje','710 x 378 x 175 mm'),('Peso neto','27,6 kg'),('Peso bruto','29 kg')]
y-=8
for i,(k,v) in enumerate(rows):
    y-=15; c.setFillColor(HexColor('#f6f7f9') if i%2==0 else white); c.rect(36,y-4,W-72,15,fill=1,stroke=0)
    c.setFillColor(C); c.setFont('Helvetica-Bold',9.5); c.drawString(44,y,k); c.setFont('Helvetica',9.5); c.drawString(240,y,v)
# precio
y-=32; neto=NETO; iva=round(neto*0.19)
c.setFillColor(C); c.rect(36,y,W-72,22,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',9.5)
for x,t in [(44,'Descripción'),(330,'Cant.'),(380,'P. unitario'),(470,'Total')]: c.drawString(x,y+7,t)
y-=22; c.setStrokeColor(L); c.setFillColor(white); c.rect(36,y,W-72,22,fill=1,stroke=1); c.setFillColor(C); c.setFont('Helvetica',9.5)
c.drawString(44,y+7,'Gata caimán aluminio 3 ton DOGU KN102105'); c.drawString(338,y+7,'1'); c.drawString(380,y+7,cl(neto)); c.drawRightString(W-44,y+7,cl(neto))
y-=20
for i,(k,v) in enumerate([('Neto',neto),('IVA 19%',iva)]): c.drawString(400,y-16*i,k); c.drawRightString(W-46,y-16*i,cl(v))
y-=50; c.setFillColor(Y); c.rect(390,y,W-426,26,fill=1,stroke=0); c.setFillColor(C); c.setFont('Helvetica-Bold',12); c.drawString(400,y+9,'TOTAL'); c.drawRightString(W-46,y+9,cl(neto+iva))
c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y+40,'Condiciones'); c.setFont('Helvetica',9); c.setFillColor(G)
for i,t in enumerate(['• Precios netos en pesos chilenos; se agrega IVA 19%. Emitimos factura.','• Validez de la cotización: 15 días.','• Despacho en 24 horas. Sin costo dentro de Américo','  Vespucio en compras sobre $50.000 + IVA.','• Sujeto a disponibilidad de stock al confirmar.']): c.drawString(36,y+24-13*i,t)
c.setFillColor(C); c.rect(0,0,W,46,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',10)
c.drawCentredString(W/2,26,'El Señor de los Tarros SPA · Insumos para talleres automotrices e industria'); c.setFillColor(Y); c.setFont('Helvetica',9); c.drawCentredString(W/2,12,'WhatsApp +56 9 4969 1686 · elsenordelostarros.cl')
c.save(); print(out,neto,iva,neto+iva)
