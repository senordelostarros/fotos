import qrcode
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('PB','/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'))
pdfmetrics.registerFont(TTFont('PM','/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'))
pdfmetrics.registerFont(TTFont('PR','/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf'))
C=(29/255,33/255,38/255);Y=(1,199/255,44/255);T=(111/255,200/255,218/255);G=(.36,.39,.42)
qr=qrcode.make('https://wa.me/56949691686?text=Hola%20Renato%2C%20te%20escribo%20por%20mi%20pedido',border=1).get_image()
qr.save('/tmp/qr_wa.png')
logo=ImageReader('trabajo/marca/logo-000.png')
W,H=A4;cw,ch=9.5*cm,6.8*cm;mx=(W-2*cw)/2;my=(H-4*ch)/2
c=canvas.Canvas('trabajo/tarjetas/Tarjeta_gracias_pedidos.pdf',pagesize=A4);c.setTitle('Tarjeta de gracias para pedidos')
def card(x,y):
    c.setStrokeColorRGB(.85,.85,.85);c.setLineWidth(.4);c.setDash(2,2);c.rect(x,y,cw,ch);c.setDash()
    c.setFillColorRGB(*C);c.rect(x,y+ch-1.35*cm,cw,1.35*cm,stroke=0,fill=1)
    iw,ih=logo.getSize();lh=1.0*cm;c.drawImage(logo,x+.35*cm,y+ch-1.18*cm,width=lh*iw/ih,height=lh,mask='auto')
    c.setFillColorRGB(*Y);c.setFont('PB',13);c.drawRightString(x+cw-.4*cm,y+ch-.85*cm,'¡Gracias por tu compra!')
    c.setFillColorRGB(*C);c.setFont('PM',8.6)
    ty=y+ch-1.95*cm
    for l in ['Soy Renato, el Señor de los Tarros.','Si tienes cualquier duda con tu','producto, escríbeme directo:']:
        c.drawString(x+.4*cm,ty,l);ty-=.42*cm
    c.setFont('PB',11);c.drawString(x+.4*cm,ty-.05*cm,'+56 9 4969 1686');ty-=.62*cm
    c.setFillColorRGB(*G);c.setFont('PR',7.4)
    for l in ['🔧','']: pass
    for l in ['• Si no era el adecuado, lo cambiamos (10 días).','• ¿Te gustó? Déjanos una reseña en Google.']:
        c.drawString(x+.4*cm,ty,l);ty-=.36*cm
    c.drawImage('/tmp/qr_wa.png',x+cw-2.55*cm,y+.95*cm,width=2.15*cm,height=2.15*cm)
    c.setFont('PR',6.2);c.drawCentredString(x+cw-1.48*cm,y+.68*cm,'Escanea y escríbeme')
    c.setStrokeColorRGB(*G);c.setLineWidth(.5);c.line(x+.4*cm,y+.62*cm,x+4.2*cm,y+.62*cm)
    c.setFont('PR',6.2);c.drawString(x+.4*cm,y+.33*cm,'Firma')
    c.setFillColorRGB(*T);c.rect(x,y,cw,.12*cm,stroke=0,fill=1)
    c.setFillColorRGB(*C);c.setFont('PM',6.6);c.drawRightString(x+cw-.4*cm,y+.33*cm,'elsenordelostarros.cl')
for r in range(4):
    for k in range(2): card(mx+k*cw,my+r*ch)
c.showPage();c.save();print('ok')
