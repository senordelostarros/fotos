import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import insta
from insta import publicacion, recortar, colocar, W, H, f, FB, FM, FR, GRIS, CARBON, AMAR, BLANCO, TURQ
from PIL import Image, ImageDraw
B=os.path.dirname(os.path.abspath(__file__))
insta.LOGO=os.path.join(B,'..','marca','logo-000.png'); insta.OUT=os.path.join(B,'..','instagram','regalos-navidad')
F=os.path.join(B,'..','fotos-regalos')+'/'
PW,PH=W-120,650
P=[('02','YT76052','ms-cuchillo-con-hoja-negra-drop-point-95-mm-de-largo.jpg','Cuchillo hoja negra drop point YATO','Hoja 95 mm · corta cinturón y martillo de ventana','$20.779'),
   ('03','YT76051','YT-76051-0.jpg','Cuchillo negro plegable YATO','190 mm  ·  YT76051','$16.049'),
   ('04','YT8001','YT-8001-0.jpg','Hacha de mano YATO','Mango de madera de nogal  ·  YT8001','$17.589'),
   ('05','HMFK8158','HMFK8158-0.jpg','Cortapluma multifunción INGCO','15 aplicaciones  ·  HMFK8158','$11.539'),
   ('06','2820EF1','ms-navaja-para-electricista-plegable-mango-de-madera.jpg','Navaja de electricista BAHCO','Plegable · mango de madera  ·  2820EF1','$10.989'),
   ('07','YT76050','YT-76050-0.jpg','Cuchillo con mosquetón YATO','125 mm  ·  YT76050','$6.919'),
   ('08','672-220-1','ms-cuchillo-multiusos-con-hoja-de-acero-inoxidable-220-mm.jpg','Cuchillo multiusos IRIMO','Hoja de acero inoxidable  ·  220 mm','$6.589')]
for n,cod,foto,tit,det,pr in P:
    publicacion(f'{n}-{cod}.jpg',[(recortar(F+foto),(40,40,PW-40,PH-30))],'Regalos de Navidad',tit,det,pr,'+ IVA')
def base():
    img=Image.new('RGB',(W,H),BLANCO); d=ImageDraw.Draw(img)
    logo=Image.open(insta.LOGO).convert('RGB'); lw=300; logo=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS); img.paste(logo,(60,52))
    d.rectangle([0,H-102,W,H-96],fill=TURQ); d.rectangle([0,H-96,W,H],fill=CARBON)
    d.text((60,H-48),"Pedidos por WhatsApp  +56 9 4969 1686",font=f(FB,32),fill=AMAR,anchor="lm")
    d.text((W-60,H-48),"elsenordelostarros.cl",font=f(FM,26),fill=BLANCO,anchor="rm")
    return img,d
# portada
img,d=base()
fotos=[('YT-76051-0.jpg',(60,250,530,540)),('ms-cuchillo-con-hoja-negra-drop-point-95-mm-de-largo.jpg',(550,250,1020,540)),
       ('HMFK8158-0.jpg',(80,560,520,900)),('YT-8001-0.jpg',(560,560,1010,900))]
for fo,caja in fotos: colocar(img,recortar(F+fo),caja)
d=ImageDraw.Draw(img)
d.text((W-60,78),"REGALOS DE NAVIDAD",font=f(FB,26),fill=(40,140,160),anchor="ra")
d.text((60,925),"Regalos para",font=f(FB,72),fill=CARBON)
d.text((60,1010),"el maestro",font=f(FB,72),fill=(230,170,0))
d.text((60,1112),"Cuchillos, navajas y más desde $6.589 + IVA",font=f(FM,32),fill=(110,116,124))
d.rounded_rectangle([60,1168,W-60,1232],radius=32,fill=CARBON)
d.text((W//2,1200),"Desliza y mira los 7 regalos",font=f(FB,30),fill=AMAR,anchor="mm")
img.save(os.path.join(insta.OUT,'01-portada.jpg'),quality=92)
# cierre
img,d=base()
d.text((W-60,78),"REGALOS DE NAVIDAD",font=f(FB,26),fill=(40,140,160),anchor="ra")
d.text((W//2,330),"¿Cuál le regalas",font=f(FB,76),fill=CARBON,anchor="mm")
d.text((W//2,420),"a tu maestro?",font=f(FB,76),fill=(230,170,0),anchor="mm")
lin=["Pide hasta el miércoles 23","Despacho en 24 horas","Gratis en Santiago sobre $30.000 + IVA","Emitimos factura"]
y=560
for t in lin:
    d.ellipse([150,y-14,178,y+14],fill=TURQ); d.text((205,y),t,font=f(FM,40),fill=CARBON,anchor="lm"); y+=95
d.rounded_rectangle([110,1000,W-110,1120],radius=60,fill=AMAR)
d.text((W//2,1060),"Escríbenos al WhatsApp",font=f(FB,46),fill=CARBON,anchor="mm")
d.text((W//2,1170),"+56 9 4969 1686",font=f(FB,40),fill=CARBON,anchor="mm")
img.save(os.path.join(insta.OUT,'09-cierre.jpg'),quality=92)
print('ok')
