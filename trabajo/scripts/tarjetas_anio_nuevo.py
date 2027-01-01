import cairocffi as cairo, math, random, os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
B=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(B,'..','anio-nuevo-clientes'); os.makedirs(OUT,exist_ok=True)
FD='/usr/share/fonts/truetype/google-fonts/'
def F(n,s): return ImageFont.truetype(FD+n,s)
random.seed(7)
def fondo():
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    g=cairo.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,.04,.06,.14); g.add_color_stop_rgb(.6,.08,.11,.18); g.add_color_stop_rgb(1,.11,.13,.15)
    c.set_source(g); c.paint()
    cols=[(1,.78,.17),(.44,.78,.85),(1,.35,.3),(1,1,1),(.4,.9,.5)]
    # fuegos artificiales
    for (fx,fy,R,col) in [(830,300,230,(1,.78,.17)),(640,160,140,(.44,.78,.85)),(960,620,160,(1,.35,.3)),(720,520,110,(1,1,1))]:
        rg=cairo.RadialGradient(fx,fy,0,fx,fy,R*1.1); rg.add_color_stop_rgba(0,*col,.22); rg.add_color_stop_rgba(1,*col,0); c.set_source(rg); c.arc(fx,fy,R*1.1,0,2*math.pi); c.fill()
        n=28
        for k in range(n):
            a=2*math.pi*k/n+random.uniform(-.05,.05); r1=R*random.uniform(.25,.35); r2=R*random.uniform(.85,1.0)
            c.set_line_width(random.uniform(2.5,4.5)); c.set_line_cap(cairo.LINE_CAP_ROUND)
            lg=cairo.LinearGradient(fx+r1*math.cos(a),fy+r1*math.sin(a),fx+r2*math.cos(a),fy+r2*math.sin(a))
            lg.add_color_stop_rgba(0,*col,0); lg.add_color_stop_rgba(1,*col,.95); c.set_source(lg)
            c.move_to(fx+r1*math.cos(a),fy+r1*math.sin(a)); c.line_to(fx+r2*math.cos(a),fy+r2*math.sin(a)); c.stroke()
            c.set_source_rgba(*col,1); c.arc(fx+(r2+8)*math.cos(a),fy+(r2+8)*math.sin(a),3.2,0,2*math.pi); c.fill()
    # confeti
    for i in range(170):
        x,y=random.uniform(0,W),random.uniform(0,1160); col=random.choice(cols)
        c.save(); c.translate(x,y); c.rotate(random.uniform(0,math.pi)); c.set_source_rgba(*col,random.uniform(.55,.95))
        if random.random()<.6: c.rectangle(-6,-2.5,12,5)
        else: c.arc(0,0,3,0,2*math.pi)
        c.fill(); c.restore()
    # copas brindando (simples)
    for (gx,ang) in [(760,-.18),(880,.18)]:
        c.save(); c.translate(gx,1010); c.rotate(ang); c.set_source_rgba(1,1,1,.9); c.set_line_width(5)
        c.move_to(-42,-150); c.curve_to(-42,-60,42,-60,42,-150); c.stroke()
        c.set_source_rgba(1,.78,.17,.85); c.move_to(-38,-120); c.curve_to(-36,-68,36,-68,38,-120); c.close_path(); c.fill()
        c.set_source_rgba(1,1,1,.9); c.move_to(0,-84); c.line_to(0,0); c.stroke(); c.move_to(-34,0); c.line_to(34,0); c.stroke(); c.restore()
    s.write_to_png('/tmp/fondo_an.png')
    return Image.open('/tmp/fondo_an.png').convert('RGB')
BG=fondo()
LOGO=Image.open(os.path.join(B,'..','marca','logo-000.png')).convert('RGBA')
def wrap(d,t,f,w):
    out=[];l=''
    for p in t.split():
        q=(l+' '+p).strip()
        if d.textlength(q,font=f)<=w: l=q
        else: out.append(l); l=p
    out.append(l); return out
def tarjeta(arch,nombre,empresa,usted=False):
    im=BG.copy(); d=ImageDraw.Draw(im)
    X=70; GOLD=(255,199,44); TURQ=(111,200,218)
    d.text((X,150),"EL SEÑOR DE LOS TARROS",font=F('Poppins-Medium.ttf',26),fill=TURQ)
    d.text((X,200),"¡Feliz",font=F('Poppins-Bold.ttf',118),fill=GOLD)
    d.text((X,330),"2027!",font=F('Poppins-Bold.ttf',118),fill=GOLD)
    d.text((X,480),"Año nuevo, taller nuevo",font=F('Poppins-Light.ttf',44),fill=(255,255,255))
    d.rectangle([X,560,X+90,566],fill=TURQ)
    y=600
    if nombre:
        fN=F('Poppins-Bold.ttf',48)
        for ln in wrap(d,nombre,fN,470): d.text((X,y),ln,font=fN,fill=(255,255,255)); y+=62
    if empresa:
        fE=F('Poppins-Medium.ttf',30)
        for ln in wrap(d,empresa,fE,470): d.text((X,y),ln,font=fE,fill=GOLD); y+=42
    y+=22
    msg=("Gracias por confiar en nosotros en 2026. Le deseamos un 2027 lleno de salud, trabajo y buenos negocios. Seguimos a su disposición." if usted else
         "Gracias por confiar en nosotros en 2026. Te deseamos un 2027 lleno de salud, trabajo y buenos negocios. Seguimos a tu disposición.")
    fM=F('Poppins-Regular.ttf',30)
    for ln in wrap(d,msg,fM,450): d.text((X,y),ln,font=fM,fill=(225,232,238)); y+=44
    # pie con logo
    d.rounded_rectangle([60,1190,W-60,1300],radius=26,fill=(255,255,255))
    lg=LOGO.copy(); lh=70; lg=lg.resize((int(lg.width*lh/lg.height),lh),Image.LANCZOS)
    im.paste(lg,(90,1210),lg)
    fP=F('Poppins-Medium.ttf',24)
    d.text((W-90,1228),"WhatsApp +56 9 4969 1686",font=fP,fill=(29,33,38),anchor="ra")
    d.text((W-90,1262),"elsenordelostarros.cl",font=fP,fill=(90,98,106),anchor="ra")
    im.save(os.path.join(OUT,arch),quality=92)
C=[('01-Kaufmann.jpg','Karin Espinoza','Kaufmann',0),('02-Achondo.jpg','Francisco Pinto','Automotriz Achondo',0),
('03-JPN.jpg','Don Manuel','Comercial Automotriz JPN',1),('04-Siglo-XXI.jpg','Rodrigo','Comercial Automotriz Siglo XXI',0),
('05-Mecpro.jpg','Equipo Mecpro','',1),('06-LINK.jpg','Greimar Leal','LINK',0),('07-Servicio-Gracia.jpg','Equipo Servicio Gracia','',1),
('08-Valenzuela.jpg','Valenzuela','',1),('09-Authievre.jpg','Don Danilo','Authievre Motors Center',1),('10-Ditec.jpg','Marcelo Maturana','Ditec',0),
('11-Gourmet.jpg','Julián','Sociedad Gourmet J&T',0),('12-Grbac.jpg','Enio Grbac','',0),('13-Astara.jpg','Leonardo Beiza','Astara Logística',0),
('14-Cruz-y-Cia.jpg','Frank Navea','Cruz y Cía',0),('15-Hormitec.jpg','Equipo Hormitec','',1),('16-Battaglia.jpg','Equipo Battaglia','',1),
('17-Klassik-Car.jpg','Hans Irarrazaval','Klassik Car',0),('18-GTA-Chile.jpg','Equipo GTA Chile','Antofagasta',1),('19-Dadoss.jpg','Jonatan','Dadoss SpA',0),
('20-Tamarugo.jpg','Ian Dempster','Tamarugo Construcciones',0),('21-FF-Hidraulica.jpg','Equipo F&F Hidráulica','',1),
('22-Larrain-y-Valdes.jpg','Equipo Larraín y Valdés','',1),('23-Noack.jpg','Equipo Noack','',1),('24-General.jpg','','',0)]
import sys
sel=C if len(sys.argv)<2 else [x for x in C if x[0].startswith(sys.argv[1])]
for a,n,e,u in sel: tarjeta(a,n,e,bool(u))
print(len(sel))
