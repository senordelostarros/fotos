import cairocffi as cairo, math, random, os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
B=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(B,'..','navidad-clientes'); os.makedirs(OUT,exist_ok=True)
FD='/usr/share/fonts/truetype/google-fonts/'
def F(n,s): return ImageFont.truetype(FD+n,s)
random.seed(7)
def fondo():
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    g=cairo.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,.05,.09,.16); g.add_color_stop_rgb(.65,.09,.13,.17); g.add_color_stop_rgb(1,.11,.13,.15)
    c.set_source(g); c.paint()
    # resplandor detras del arbol
    r=cairo.RadialGradient(870,760,20,870,760,520); r.add_color_stop_rgba(0,1,.78,.17,.28); r.add_color_stop_rgba(1,1,.78,.17,0)
    c.set_source(r); c.paint()
    # bokeh
    cols=[(1,.78,.17),(.44,.78,.85),(1,.35,.3),(1,1,1)]
    for i in range(46):
        x,y=random.uniform(0,W),random.uniform(80,900); rr=random.uniform(8,34); col=random.choice(cols)
        rg=cairo.RadialGradient(x,y,0,x,y,rr); rg.add_color_stop_rgba(0,*col,.38); rg.add_color_stop_rgba(1,*col,0)
        c.set_source(rg); c.arc(x,y,rr,0,2*math.pi); c.fill()
    # suelo nevado
    c.move_to(0,1150); c.curve_to(300,1100,700,1180,W,1120); c.line_to(W,H); c.line_to(0,H); c.close_path()
    gs=cairo.LinearGradient(0,1100,0,H); gs.add_color_stop_rgb(0,.93,.96,1); gs.add_color_stop_rgb(1,.80,.86,.93); c.set_source(gs); c.fill()
    # arbol
    cx,top,base=870,330,1120
    c.set_source_rgb(.35,.2,.1); c.rectangle(cx-26,base-30,52,70); c.fill()
    capas=[(top+40,330,180),(top+190,520,250),(top+370,720,320)]
    for i,(y0,y1,hw) in enumerate(capas):
        y0b=top+i*150
        gt=cairo.LinearGradient(cx-hw,0,cx+hw,0); gt.add_color_stop_rgb(0,.05,.35,.2); gt.add_color_stop_rgb(.5,.1,.52,.3); gt.add_color_stop_rgb(1,.04,.3,.17)
        c.set_source(gt); c.move_to(cx,y0b)
        yb=y0b+260+i*40
        c.curve_to(cx-hw*.35,y0b+120,cx-hw*.8,yb-40,cx-hw,yb)
        for k in range(6):  # borde ondulado
            x1=cx-hw+(k+1)*hw*2/6; c.curve_to(x1-hw*2/12,yb+28,x1-hw*2/12,yb+28,x1,yb)
        c.curve_to(cx+hw*.8,yb-40,cx+hw*.35,y0b+120,cx,y0b); c.fill()
    # guirnalda de luces en el arbol
    lights=[]
    for i,(a,b2,hw,yy) in enumerate([(0,0,140,top+210),(0,0,215,top+380),(0,0,275,top+560),(0,0,310,top+740)]):
        c.set_source_rgba(1,.85,.4,.55); c.set_line_width(3)
        c.move_to(cx-hw,yy-30); c.curve_to(cx-hw/2,yy+40,cx+hw/2,yy+10,cx+hw,yy-50); c.stroke()
        for t in np.linspace(.05,.95,7):
            bx=(1-t)**3*(cx-hw)+3*(1-t)**2*t*(cx-hw/2)+3*(1-t)*t*t*(cx+hw/2)+t**3*(cx+hw)
            by=(1-t)**3*(yy-30)+3*(1-t)**2*t*(yy+40)+3*(1-t)*t*t*(yy+10)+t**3*(yy-50)
            lights.append((bx,by))
    for j,(bx,by) in enumerate(lights):
        col=cols[j%3]
        rg=cairo.RadialGradient(bx,by,0,bx,by,22); rg.add_color_stop_rgba(0,*col,.9); rg.add_color_stop_rgba(.3,*col,.5); rg.add_color_stop_rgba(1,*col,0)
        c.set_source(rg); c.arc(bx,by,22,0,2*math.pi); c.fill()
        c.set_source_rgb(1,1,.95); c.arc(bx,by,4,0,2*math.pi); c.fill()
    # adornos
    for (ox,oy,rad,col) in [(cx-80,top+300,16,(.85,.15,.15)),(cx+90,top+330,15,(1,.78,.17)),(cx-160,top+480,18,(.44,.78,.85)),(cx+150,top+500,17,(.85,.15,.15)),(cx-20,top+470,15,(1,.78,.17)),(cx-205,top+680,19,(1,.78,.17)),(cx+60,top+660,18,(.85,.15,.15)),(cx+215,top+690,17,(.44,.78,.85)),(cx-90,top+640,16,(.44,.78,.85))]:
        rg=cairo.RadialGradient(ox-rad*.35,oy-rad*.35,1,ox,oy,rad); rg.add_color_stop_rgb(0,min(1,col[0]+.4),min(1,col[1]+.4),min(1,col[2]+.4)); rg.add_color_stop_rgb(1,*col)
        c.set_source(rg); c.arc(ox,oy,rad,0,2*math.pi); c.fill()
    # estrella
    rg=cairo.RadialGradient(cx,top-10,0,cx,top-10,90); rg.add_color_stop_rgba(0,1,.85,.3,.8); rg.add_color_stop_rgba(1,1,.85,.3,0); c.set_source(rg); c.arc(cx,top-10,90,0,2*math.pi); c.fill()
    c.set_source_rgb(1,.8,.2)
    for k in range(10):
        a=-math.pi/2+k*math.pi/5; rr=48 if k%2==0 else 20
        (c.move_to if k==0 else c.line_to)(cx+rr*math.cos(a),top-10+rr*math.sin(a))
    c.close_path(); c.fill()
    # regalos
    for (gx,gw,gh,col,cin) in [(cx-290,110,90,(.85,.15,.15),(1,.78,.17)),(cx+70,120,100,(.44,.78,.85),(1,1,1)),(cx-160,80,70,(1,.78,.17),(.85,.15,.15))]:
        gy=base+20-gh; c.set_source_rgb(*col); c.rectangle(gx,gy,gw,gh); c.fill()
        c.set_source_rgb(*cin); c.rectangle(gx+gw/2-7,gy,14,gh); c.fill(); c.rectangle(gx,gy+gh*.35,gw,12); c.fill()
        c.set_line_width(7); c.arc(gx+gw/2-14,gy-8,12,0,2*math.pi); c.stroke(); c.arc(gx+gw/2+14,gy-8,12,0,2*math.pi); c.stroke()
    # luces colgando arriba
    c.set_source_rgba(.15,.15,.15,1); c.set_line_width(3)
    pts=[]
    for seg in range(4):
        x0,x1=seg*W/4,(seg+1)*W/4
        c.move_to(x0,0); c.curve_to(x0+W/12,70,x1-W/12,70,x1,0); c.stroke()
        for t in np.linspace(.12,.88,5):
            bx=(1-t)**3*x0+3*(1-t)**2*t*(x0+W/12)+3*(1-t)*t*t*(x1-W/12)+t**3*x1
            by=3*(1-t)**2*t*70+3*(1-t)*t*t*70
            pts.append((bx,by+14))
    for j,(bx,by) in enumerate(pts):
        col=[(1,.3,.3),(1,.78,.17),(.44,.78,.85),(.4,.9,.5)][j%4]
        rg=cairo.RadialGradient(bx,by,0,bx,by,30); rg.add_color_stop_rgba(0,*col,.75); rg.add_color_stop_rgba(1,*col,0); c.set_source(rg); c.arc(bx,by,30,0,2*math.pi); c.fill()
        c.set_source_rgb(*col); c.save(); c.translate(bx,by); c.scale(1,1.4); c.arc(0,0,8,0,2*math.pi); c.restore(); c.fill()
    # nieve cayendo
    for i in range(160):
        x,y=random.uniform(0,W),random.uniform(0,1150); rr=random.uniform(1.5,4.5)
        c.set_source_rgba(1,1,1,random.uniform(.4,.9)); c.arc(x,y,rr,0,2*math.pi); c.fill()
    s.write_to_png('/tmp/fondo_nav.png')
    return Image.open('/tmp/fondo_nav.png').convert('RGB')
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
    d.text((X,330),"Navidad!",font=F('Poppins-Bold.ttf',118),fill=GOLD)
    d.text((X,480),"y un próspero 2027",font=F('Poppins-Light.ttf',44),fill=(255,255,255))
    d.rectangle([X,560,X+90,566],fill=TURQ)
    y=600
    if nombre:
        fN=F('Poppins-Bold.ttf',48)
        for ln in wrap(d,nombre,fN,470): d.text((X,y),ln,font=fN,fill=(255,255,255)); y+=62
    if empresa:
        fE=F('Poppins-Medium.ttf',30)
        for ln in wrap(d,empresa,fE,470): d.text((X,y),ln,font=fE,fill=GOLD); y+=42
    y+=22
    msg=("Gracias por su confianza y preferencia este año. Que el 2027 venga con salud y muchos éxitos." if usted else
         "Gracias por tu confianza y preferencia este año. Que el 2027 venga con salud y muchos éxitos.")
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
