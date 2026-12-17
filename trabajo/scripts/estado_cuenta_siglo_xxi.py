from datetime import date
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
W,H=A4; C=HexColor('#1D2126'); Y=HexColor('#FFC72C'); T=HexColor('#6FC8DA'); G=HexColor('#5b646d'); L=HexColor('#e3e7eb'); R=HexColor('#C0392B')
hoy=date(2026,12,17)
D=[(4942,"2026-06-17","2026-07-17",153129),(5132,"2026-09-11","2026-10-11",15351),(5208,"2026-10-20","2026-11-19",23550),(5225,"2026-10-29","2026-11-28",172550),(5232,"2026-10-30","2026-11-29",184807),(5233,"2026-10-30","2026-11-29",21420),(5237,"2026-10-30","2026-11-29",67116),(5251,"2026-11-06","2026-12-06",35581),(5255,"2026-11-09","2026-12-09",378341),(5256,"2026-11-09","2026-12-09",304402),(5261,"2026-11-11","2026-11-11",45220),(5269,"2026-11-16","2026-12-16",142443),(5270,"2026-11-16","2026-12-16",94724)]
tot=sum(x[3] for x in D); assert tot==1638634
def cl(v): return '$'+f'{round(v):,}'.replace(',','.')
f=lambda s:"-".join(reversed(s.split("-")))
out='trabajo/clientes/Estado_de_cuenta_Siglo_XXI_17dic2026.pdf'
import os; os.makedirs('trabajo/clientes',exist_ok=True)
c=canvas.Canvas(out,pagesize=A4); c.setTitle('Estado de cuenta - Comercial Automotriz Siglo XXI')
c.setFillColor(C); c.rect(0,H-120,W,120,fill=1,stroke=0)
logo=ImageReader('trabajo/marca/logo-encabezado-ancho-v2.jpg'); iw,ih=logo.getSize(); lh=38; c.drawImage(logo,36,H-82,width=lh*iw/ih,height=lh)
c.setFillColor(Y); c.setFont('Helvetica-Bold',17); c.drawRightString(W-36,H-56,'ESTADO DE CUENTA')
c.setFillColor(white); c.setFont('Helvetica',10); c.drawRightString(W-36,H-76,'Facturas vencidas'); c.drawRightString(W-36,H-90,'Fecha: 17 de diciembre de 2026')
c.setFillColor(T); c.rect(0,H-126,W,6,fill=1,stroke=0)
y=H-160; c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y,'Señores:')
c.setFont('Helvetica-Bold',10); c.drawString(36,y-16,'Comercial Automotriz Siglo XXI Limitada'); c.setFont('Helvetica',9.5); c.setFillColor(G); c.drawString(36,y-30,'RUT 78.770.630-4')
y-=60; c.setFillColor(C); c.setFont('Helvetica',10)
for l in ['Junto con saludar, les enviamos el detalle de las facturas que a la fecha se encuentran vencidas.',
          'Les agradeceremos regularizar el pago a la brevedad o indicarnos una fecha de pago.']:
    c.drawString(36,y,l); y-=15
y-=14
cols=[(36,'N° factura'),(130,'Emisión'),(225,'Vencimiento'),(325,'Días vencida')]
c.setFillColor(C); c.rect(36,y-6,W-72,24,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',9.5)
for x,t in cols: c.drawString(x+10,y+2,t)
c.drawRightString(W-46,y+2,'Monto')
rh=20
for i,(n,e,v,m) in enumerate(D):
    y-=rh; d=(hoy-date.fromisoformat(v)).days
    c.setFillColor(HexColor('#f5f7f8') if i%2 else white); c.setStrokeColor(L); c.rect(36,y-6,W-72,rh,fill=1,stroke=1)
    c.setFillColor(C); c.setFont('Helvetica',9.5)
    c.drawString(46,y,str(n)); c.drawString(140,y,f(e)); c.drawString(235,y,f(v))
    c.setFillColor(R if d>60 else C); c.setFont('Helvetica-Bold' if d>60 else 'Helvetica',9.5); c.drawString(335,y,(f'{d} día' if d==1 else f'{d} días'))
    c.setFillColor(C); c.setFont('Helvetica',9.5); c.drawRightString(W-46,y,cl(m))
y-=34
c.setFillColor(Y); c.rect(330,y-6,W-366,28,fill=1,stroke=0); c.setFillColor(C); c.setFont('Helvetica-Bold',12)
c.drawString(340,y+4,f'TOTAL ADEUDADO'); c.drawRightString(W-46,y+4,cl(tot))
c.setFont('Helvetica',9); c.setFillColor(G); c.drawString(36,y+4,f'{len(D)} facturas vencidas')
y-=46; c.setFillColor(C); c.setFont('Helvetica-Bold',11); c.drawString(36,y,'Forma de pago'); c.setFont('Helvetica',9.5); c.setFillColor(G); y-=16
for l in ['Transferencia bancaria. Para recibir los datos de transferencia o coordinar el pago, escríbanos',
          'al WhatsApp +56 9 4969 1686.',
          'Si alguna de estas facturas ya fue pagada, les pedimos enviarnos el comprobante para actualizar',
          'nuestros registros.']:
    c.drawString(36,y,l); y-=14
y-=20; c.setFillColor(C); c.setFont('Helvetica',10); c.drawString(36,y,'Agradecemos su preferencia.'); c.setFont('Helvetica-Bold',10); c.drawString(36,y-16,'El Señor de los Tarros SPA')
c.setFillColor(C); c.rect(0,0,W,46,fill=1,stroke=0); c.setFillColor(white); c.setFont('Helvetica-Bold',10)
c.drawCentredString(W/2,26,'El Señor de los Tarros SPA · Insumos para talleres automotrices e industria'); c.setFillColor(Y); c.setFont('Helvetica',9); c.drawCentredString(W/2,12,'WhatsApp +56 9 4969 1686 · elsenordelostarros.cl')
c.save(); print(out)
