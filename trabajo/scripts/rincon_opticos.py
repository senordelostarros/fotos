import json, urllib.parse
Y='#FFC72C'; C='#1D2126'; T='#6FC8DA'
def prod(img,nombre,cod,precio,perma):
    wa='https://wa.me/56949691686?text='+urllib.parse.quote(f'Hola, me interesa: {nombre} ({cod})')
    p='$'+f'{precio:,}'.replace(',','.')
    return f'<div style="display:flex;gap:12px;align-items:center;border:1px solid #e3e7eb;border-radius:14px;padding:10px;margin:8px 0;flex-wrap:wrap"><img src="{img}" alt="" style="width:110px;height:110px;object-fit:contain;background:#fff"><div style="flex:1;min-width:180px"><b>{nombre}</b><span style="display:block;color:#5b6670;font-size:13px">Código {cod}</span><span style="display:block;font-size:19px;font-weight:800;margin:4px 0">{p} + IVA</span><a href="https://elsenordelostarros.cl/{perma}" target="_top" style="display:inline-block;background:{Y};color:{C};font-weight:700;text-decoration:none;padding:8px 14px;border-radius:10px;font-size:14px">Ver en la tienda</a> <a href="{wa}" target="_blank" style="display:inline-block;border:2px solid {C};color:{C};font-weight:700;text-decoration:none;padding:6px 12px;border-radius:10px;font-size:14px">WhatsApp</a></div></div>'
def tabla(cab,filas):
    h=f'<table style="width:100%;border-collapse:collapse;font-size:15px;margin:8px 0"><tr style="background:{C};color:#fff">'+''.join(f'<th style="padding:8px 10px;text-align:left">{x}</th>' for x in cab)+'</tr>'
    for a,b in filas: h+=f'<tr><td style="padding:8px 10px;border-bottom:1px solid #e3e7eb;font-weight:700">{a}</td><td style="padding:8px 10px;border-bottom:1px solid #e3e7eb">{b}</td></tr>'
    return h+'</table>'
def caja(color,fondo,txt): return f'<div style="border-left:5px solid {color};background:{fondo};padding:12px 16px;border-radius:8px;margin:16px 0">{txt}</div>'
def paso(n,tit,txt): return f'<div style="display:flex;gap:12px;margin:12px 0"><span style="flex:none;width:36px;height:36px;border-radius:50%;background:{Y};color:{C};font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center">{n}</span><div><b>{tit}</b><br>{txt}</div></div>'
IMG='https://images.jumpseller.com/store/el-senor-de-los-tarros/'
body=f'''<div style="font-family:Poppins,Arial,sans-serif;max-width:860px;margin:auto">
<div style="background:{C};color:#fff;border-radius:16px;padding:22px;text-align:center"><span style="color:{T};font-weight:700;letter-spacing:.12em;font-size:13px">TIP DE TALLER · CARROCERÍA</span><h2 style="color:#fff;margin:8px 0 0;font-size:28px">Cómo pulir ópticos <span style="color:{Y}">opacos o amarillos</span></h2><p style="color:#c9d0d6;margin:8px 0 0">…y cómo lograr que no se vuelvan a poner feos en un par de meses</p></div>
<p style="margin-top:18px">Un óptico opaco no es solo estética: alumbra menos de noche y, en la revisión técnica, las luces y micas en mal estado están entre las causas de rechazo más frecuentes. La buena noticia es que en la mayoría de los casos se recupera con lija, pulido y un buen sellado.</p>
<h3>¿Por qué se ponen amarillos?</h3>
<p>La mica de casi todos los autos modernos es de <b>policarbonato</b>, un plástico muy resistente a los golpes pero que no aguanta bien el sol. De fábrica viene con una capa transparente que lo protege de los rayos UV. Con los años, el sol, la lluvia y la tierra del camino desgastan esa capa; cuando desaparece, el plástico se oxida y queda amarillo, opaco o con “neblina”.</p>
{caja('#d9534f','#fdecea','<b>Clave:</b> al pulir también se saca lo que quedaba de la capa protectora de fábrica. Si después no se sella, el óptico vuelve a ponerse amarillo, y más rápido que antes.')}
<h3>Primero: ¿tu óptico se puede pulir?</h3>
{tabla(['Lo que ves','Qué hacer'],[
 ('Opaco, amarillo o áspero <b>por fuera</b>','Se puede pulir. Es el caso más común.'),
 ('Humedad, gotas o manchas <b>por dentro</b>','Pulir no lo arregla: hay que revisar el sello o la ventilación del óptico.'),
 ('Grietas finas como telaraña (cuarteado)','El daño es profundo; pulir mejora poco. Lo normal es cambiar la mica o el óptico.'),
 ('Reflector interior quemado o pelado','No es la mica: hay que cambiar o restaurar el óptico.')])}
<p><b>Truco para saberlo:</b> pasa la uña o la mano por la mica. Si se siente áspera, la oxidación está por fuera y el pulido funciona.</p>
<h3>¿Y la pasta de dientes?</h3>
<p>La pasta de dientes, el bicarbonato o el repelente pueden aclarar un poco el óptico, pero no sacan la capa oxidada y no lo protegen. El resultado dura poco. Si lo vas a hacer, hazlo bien una vez.</p>
<h3>Lo que necesitas</h3>
{tabla(['Material','Para qué'],[
 ('Agua con jabón y paño de microfibra','Limpiar y secar sin rayar.'),
 ('Cinta de enmascarar','Proteger la pintura y las gomas alrededor del óptico.'),
 ('Lijas al agua grano 800, 1200 (o 1500), 2000 y 3000','Sacar la capa oxidada e ir afinando la superficie. Si está muy dañado, empezar con 400–600.'),
 ('Atomizador con agua','Mantener la lija y la mica siempre mojadas.'),
 ('Pasta de pulir o compuesto abrillantador','Devolver la transparencia.'),
 ('Pulidora con boina o disco de espuma (opcional)','Pulir más rápido y parejo que a mano.'),
 ('Alcohol isopropílico','Desengrasar antes de sellar.'),
 ('Protector UV o barniz transparente','Sellar. Es el paso que hace que el trabajo dure.')])}
<h3>Paso a paso</h3>
{paso(1,'Lava y seca, a la sombra','Lava el óptico con agua y jabón y sécalo bien. Trabaja con el auto a la sombra y la mica fría: con sol, el agua se seca y la pasta se pega.')}
{paso(2,'Enmascara','Cubre con cinta de enmascarar la pintura, el parachoques y las gomas que rodean el óptico. Una pasada de lija fuera de lugar daña la pintura.')}
{paso(3,'Lija en húmedo, de grueso a fino','Empieza con grano 800 (400–600 si está muy dañado), siempre con agua. Lija parejo, sin apretar, hasta que toda la mica quede de un <b>blanco mate uniforme</b>: ese mate es buena señal. Enjuaga y sigue con 1200–1500, después 2000 y por último 3000. Cambia la dirección del lijado en cada grano (por ejemplo, horizontal y luego vertical) para ver cuándo desaparecen las rayas del grano anterior. No te saltes granos.')}
{paso(4,'Pule','Aplica pasta de pulir y trabaja a mano con microfibra o con pulidora a velocidad baja-media, con la boina plana y en pasadas superpuestas. No te quedes en un punto: el policarbonato se deforma con el calor. Sigue hasta que la mica quede transparente.')}
{paso(5,'Desengrasa','Limpia la mica con alcohol isopropílico para sacar restos de pasta y grasa. Si queda grasa, el sellador no se adhiere.')}
{paso(6,'Sella con protección UV','Aplica un protector UV para ópticos o un barniz transparente, en capas delgadas y siguiendo las instrucciones del producto. Un barniz de dos componentes (2K) es el que más dura. Déjalo secar sin mojar ni lavar el tiempo que indique el fabricante.')}
{caja('#2ea05a','#eaf7ef','<b>Tiempo:</b> el lijado es lo más largo, unos 30 a 45 minutos por óptico. El resultado se nota de inmediato y la diferencia de luz de noche es grande.')}
<h3>Errores que arruinan el trabajo</h3>
<ul style="padding-left:20px">
<li style="margin:6px 0"><b>No sellar.</b> Un óptico pulido y sin protección puede volver a amarillear en pocas semanas al sol.</li>
<li style="margin:6px 0"><b>Dejar restos de la capa vieja.</b> Si quedan zonas brillantes o amarillas después del primer grano, sigue lijando: la capa dañada debe salir completa y pareja.</li>
<li style="margin:6px 0"><b>Lijar en seco o saltarse granos.</b> Quedan rayas que el pulido no alcanza a sacar.</li>
<li style="margin:6px 0"><b>Calentar con la pulidora.</b> Mucha velocidad o presión en un mismo punto deforma o mancha el plástico.</li>
<li style="margin:6px 0"><b>No enmascarar.</b> La lija y la pulidora marcan la pintura del parachoques en un segundo.</li></ul>
<h3>Para que duren claros</h3>
<ul style="padding-left:20px">
<li style="margin:6px 0">Revisa el sellado una vez al año y reaplica protector UV si el fabricante lo indica.</li>
<li style="margin:6px 0">Al pulir la carrocería, no pases pasta abrasiva por los ópticos.</li>
<li style="margin:6px 0">Si el auto duerme al sol, una funda o la sombra alargan la vida de la mica.</li></ul>
{caja(Y,'#fff8e1','<b>¿Tienes revisión técnica pronto?</b> Pule y sella los ópticos al menos una semana antes, para que el sellador tenga tiempo de curar, y revisa que todas las ampolletas enciendan.')}
<h3>Herramientas e insumos para pulir ópticos</h3>
{prod(IMG+'27696373/hh328xjkl/Imagenes/600111.png','Paño de limpieza de microfibra 40x40 cm','600111',1639,'pano-de-limpieza-de-microfibra-40x40-cms')}
{prod(IMG+'27698066/fotos/ms-cinta-de-enmascarar-36mm-x-50-mts.jpg','Cinta de enmascarar 36 mm x 50 m','530108',4950,'cinta-de-enmascarar-36mm-x-50-mts')}
{prod(IMG+'27697553/fotos/ms-pasta-de-pulir-con-cera-contenido-300-grs.jpg','Pasta de pulir con cera 300 g','610139',4715,'pasta-de-pulir-con-cera-contenido-300-grs')}
{prod('https://senordelostarros.github.io/fotos/yato/raw/YT-82920-0.jpg','Pulidora roto-orbital inalámbrica YATO 18 V 6" con batería 4 Ah','YT82920',219989,'pulidora-roto-orbital-inalambrica-18-v-6-con-bateria-4-ah')}
<p style="color:#5b6670">¿Necesitas lijas al agua, sellador UV o barniz? Escríbenos al <a href="https://wa.me/56949691686" target="_blank" style="color:{C};font-weight:700">WhatsApp +56 9 4969 1686</a> y te cotizamos.</p>
</div>'''
open('trabajo/rincon/pulir-opticos.html','w').write(body)
print(len(body))
