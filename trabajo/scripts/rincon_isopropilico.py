exec(open('/tmp/head.py').read()) if False else None
import json, urllib.parse, os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'rincon_opticos.py')).read()
exec(src[:src.index("body=f'''")])
def tabla3(cab,filas,ancho=None):
    h=f'<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:14.5px;margin:8px 0"><tr style="background:{C};color:#fff">'+''.join(f'<th style="padding:8px 10px;text-align:left">{x}</th>' for x in cab)+'</tr>'
    for f in filas: h+='<tr>'+''.join(f'<td style="padding:8px 10px;border-bottom:1px solid #e3e7eb;vertical-align:top{";font-weight:700" if i==0 else ""}">{x}</td>' for i,x in enumerate(f))+'</tr>'
    return h+'</table></div>'
OK='<span style="color:#2ea05a;font-weight:800">SÍ</span>'
OJO='<span style="color:#d98a00;font-weight:800">CON CUIDADO</span>'
NO='<span style="color:#d9534f;font-weight:800">NO</span>'
body=f'''<div style="font-family:Poppins,Arial,sans-serif;max-width:860px;margin:auto">
<div style="background:{C};color:#fff;border-radius:16px;padding:22px;text-align:center"><span style="color:{T};font-weight:700;letter-spacing:.12em;font-size:13px">TIP DE TALLER · DETAILING E INTERIOR</span><h2 style="color:#fff;margin:8px 0 0;font-size:28px">Alcohol isopropílico en el interior del auto: <span style="color:{Y}">dónde sirve y dónde hace daño</span></h2><p style="color:#c9d0d6;margin:8px 0 0">Manchas pegadas en tevinil, plásticos y techo, sin arruinar el material</p></div>
<p style="margin-top:18px">El alcohol isopropílico es uno de los productos más útiles en el detailing interior: saca manchas de grasa, tinta, pegamento y residuos de cinta que el jabón no mueve, y se evapora sin dejar residuo. Pero es un <b>solvente</b>, y mal usado reseca el tevinil, destiñe el cuero, mancha pantallas y puede descolgar el techo. Aquí va todo lo que hay que saber para usarlo bien.</p>
<h3>Qué es y por qué limpia</h3>
<p>Es el <b>2-propanol</b> (isopropanol o IPA, fórmula C₃H₈O, CAS 67-63-0). Disuelve grasas, aceites, adhesivos y tintas, se mezcla con agua en cualquier proporción y se evapora rápido. Se vende principalmente en dos versiones:</p>
{tabla(['Versión','Uso recomendado'],[
 ('Al 70 % (con 30 % de agua)','La más indicada para limpiar y desinfectar superficies: el agua hace que se evapore más lento y actúe un poco más, con menos agresividad.'),
 ('Al 99 % (puro)','Desengrase técnico: preparar superficies antes de pegar o sellar, electrónica, vidrios. En el habitáculo conviene diluirlo.')])}
<h3>Datos técnicos que importan</h3>
{tabla(['Propiedad','Valor y qué significa en la práctica'],[
 ('Punto de inflamación','11,7 °C: a temperatura ambiente ya desprende vapores que pueden encenderse. Nada de cigarros, chispas ni llamas cerca.'),
 ('Punto de ebullición','83 °C. Evapora rápido, sobre todo con el auto caliente.'),
 ('Densidad del vapor','2,1 veces más pesado que el aire: se acumula abajo, en el piso del auto. Hay que ventilar con puertas abiertas.'),
 ('Densidad del líquido','0,79 (más liviano que el agua).'),
 ('Clasificación de peligro','Líquido y vapores muy inflamables (H225), irrita los ojos (H319) y en espacios cerrados puede dar somnolencia o mareo (H336).')])}
<p style="color:#5b6670;font-size:13px">Datos de la Ficha Internacional de Seguridad Química ICSC 0554 y de fichas de seguridad según el reglamento europeo CLP.</p>
<h3>Superficie por superficie: ¿se puede?</h3>
{tabla3(['Superficie','¿Alcohol isopropílico?','Cómo y por qué'],[
 ('Plásticos duros (tablero, consola, paneles, pilares)',OK,'Diluido y aplicado con paño. Saca grasa, marcas de dedos, restos de cinta y pegamento. Un gran proveedor de interiores (Yanfeng) prueba sus plásticos y molduras contra alcohol isopropílico puro.'),
 ('Tevinil y cuero sintético (asientos, puertas)',OJO,'Solo para manchas puntuales, diluido, y nunca de rutina. Usado seguido o frotando fuerte daña la capa superior: el material queda opaco, pierde textura y se mancha con más facilidad. Terminar con acondicionador.'),
 ('Cuero natural',NO,'Le quita los aceites y puede desteñirlo y agrietarlo. Kia, por ejemplo, advierte en su manual que las soluciones con mucho alcohol pueden desteñir o levantar la superficie del cuero. Usar limpiador de cuero.'),
 ('Techo de tela',OJO,'Solo a toques y casi sin líquido (ver paso a paso). El techo es tela pegada sobre espuma: si se moja, el pegamento cede y la tela se descuelga.'),
 ('Techo de vinilo',OJO,'Paño apenas humedecido, sin frotar fuerte.'),
 ('Vidrios por dentro',OK,'Excelente para la película grasosa que empaña el parabrisas. No deja residuo.'),
 ('Pantallas táctiles',NO,'Tienen capa antirreflejo y antihuellas que el alcohol puede dañar; varios fabricantes lo prohíben. Nunca rociar: el líquido puede entrar a la electrónica. Usar limpiador de pantallas.'),
 ('Gomas y burletes de puertas',NO,'Puede deteriorar el recubrimiento de los sellos.'),
 ('Pintura (exterior)',OJO,'Bien diluido (alrededor de 1 parte de alcohol al 70 % por 3 de agua destilada) para desengrasar antes de cera o sellador. Nunca sobre pintura recién hecha.')])}
{caja('#d9534f','#fdecea','<b>Regla de oro:</b> el alcohol se aplica <b>al paño, no a la superficie</b>, y siempre se prueba primero en una zona escondida (bajo el asiento, parte baja de un panel). Si el paño se tiñe o la superficie cambia de brillo, se detiene.')}
<h3>Cómo diluirlo</h3>
{tabla(['Para tener 1 litro de mezcla al 50 %','Mezcla'],[
 ('Partiendo de alcohol al 70 %','715 ml de alcohol + 285 ml de agua destilada'),
 ('Partiendo de alcohol al 99 %','505 ml de alcohol + 495 ml de agua destilada (en la práctica, mitad y mitad)')])}
<p>Usa agua destilada para que no queden marcas de sarro. Para el tevinil y las manchas en el techo, la mezcla al 50 % es un buen punto de partida; si la mancha no sale, se repite antes de subir la concentración.</p>
<h3>Paso a paso: manchas en tevinil y plásticos</h3>
{paso(1,'Aspira y limpia en seco','Saca polvo y arenilla con aspiradora y brocha. Si frotas con tierra encima, rayas el material.')}
{paso(2,'Prueba en zona escondida','Humedece una punta del paño de microfibra con la mezcla y pásala en un lugar que no se vea. Espera un minuto y revisa brillo y color.')}
{paso(3,'Aplica en la mancha, sin empapar','Con el paño humedecido (no mojado), da toques y pasadas cortas sobre la mancha. Deja actuar unos segundos y retira. Repite si hace falta; no frotes fuerte.')}
{paso(4,'Retira el residuo','Pasa un paño limpio apenas húmedo con agua para sacar restos de alcohol y suciedad disuelta.')}
{paso(5,'Hidrata y protege','En tevinil y cuero sintético, termina con acondicionador o protector de vinilo: el alcohol reseca y el acondicionador repone la superficie.')}
<h3>Paso a paso: manchas pegadas en el techo</h3>
{paso(1,'Protege lo de abajo','Cubre asientos y consola con una toalla o plástico. Una gota que cae puede manchar la tapicería.')}
{paso(2,'Producto al algodón o paño, nunca al techo','Humedece un algodón o la punta de un paño de microfibra blanco con la mezcla. Nunca rocíes directo al techo.')}
{paso(3,'Solo toques, sin frotar','Da toques suaves sobre la mancha y cambia a una parte limpia del paño a medida que se ensucia. Frotar estira la tela y la separa de la espuma.')}
{paso(4,'Seca con aire, sin calor','Deja secar con puertas abiertas o con aire frío o tibio de un secador a distancia. Nada de pistola de calor: el pegamento del techo se ablanda con temperatura.')}
{caja('#d98a00','#fff4e0','<b>Ojo con el techo descolgado:</b> si la tela ya está suelta o con globos, no le pongas ningún líquido; solo acelera el despegue. Primero hay que volver a pegarlo.')}
{caja(T,'#eaf6f9','<b>Dato de fábrica:</b> un boletín técnico de Subaru para sacar manchas del techo indica mezclar 1 parte de quitamanchas OxiClean con 9 partes de alcohol isopropílico al 91 %, aplicarlo con algodón <b>solo a toques, sin frotar</b>, proteger el interior de abajo y secar sin calor alto.')}
<h3>Seguridad al trabajar dentro del auto</h3>
<ul style="padding-left:20px">
<li style="margin:6px 0"><b>Ventila:</b> puertas abiertas mientras trabajas y hasta que se vaya el olor. El vapor se junta en el piso.</li>
<li style="margin:6px 0"><b>Sin fuego ni chispas:</b> no fumes y trabaja con el motor apagado.</li>
<li style="margin:6px 0"><b>Auto frío y a la sombra:</b> con el habitáculo caliente se evapora demasiado rápido y hay más vapor.</li>
<li style="margin:6px 0"><b>Guantes de nitrilo y cuidado con los ojos:</b> reseca la piel e irrita los ojos.</li>
<li style="margin:6px 0"><b>Guárdalo bien tapado</b> y lejos del calor y de los niños.</li></ul>
<h3>Errores que arruinan el interior</h3>
<ul style="padding-left:20px">
<li style="margin:6px 0"><b>Usarlo puro y de rutina</b> en tevinil o cuero: con el tiempo queda opaco, duro y agrietado.</li>
<li style="margin:6px 0"><b>Rociar directo:</b> empapa telas, techo y pantallas.</li>
<li style="margin:6px 0"><b>Frotar fuerte el techo:</b> la tela se despega de la espuma.</li>
<li style="margin:6px 0"><b>No probar antes:</b> algunos tevinil y plásticos pintados sueltan color.</li>
<li style="margin:6px 0"><b>Olvidar el acondicionador</b> después de limpiar tevinil o cuero sintético.</li></ul>
{caja(Y,'#fff8e1','<b>¿Preparas autos para la venta?</b> El alcohol isopropílico es para manchas puntuales. Para la limpieza general de tapices usa un limpiador de tapiz en espuma y deja el alcohol para lo que el limpiador no saca.')}
<h3>Insumos para limpiar el interior</h3>
{prod(IMG+'27696373/hh328xjkl/Imagenes/600111.png','Paño de limpieza de microfibra 40x40 cm','600111',1639,'pano-de-limpieza-de-microfibra-40x40-cms')}
{prod(IMG+'36892906/fotos/ms-pack-30-panos-de-microfibra-40x40-cm-amarillo.jpg','Pack 30 paños de microfibra 40x40 cm','PA63F5AMA',32900,'pack-30-panos-de-microfibra-40x40-cm-amarillo')}
{prod(IMG+'27805116/fotos/ms-limpia-tapiz-espuma.jpg','Senfineco Limpia Tapiz en Espuma 650 ml','11605',4860,'limpia-tapiz-espuma')}
<p style="color:#5b6670">¿Necesitas alcohol isopropílico, acondicionador de vinilo o productos a granel para tu compraventa o lavado? Escríbenos al <a href="https://wa.me/56949691686" target="_blank" style="color:{C};font-weight:700">WhatsApp +56 9 4969 1686</a> y te cotizamos.</p>
<p style="color:#8a949c;font-size:12.5px;margin-top:20px"><b>Fuentes:</b> Ficha Internacional de Seguridad Química ICSC 0554 (propan-2-ol); manual de limpieza interior de Tesla; manual del propietario de Kia (cuidado del interior); boletín técnico de Subaru sobre manchas en el techo (NHTSA); Consumer Reports; guías de detailing de Chemical Guys y Detailed Image.</p>
</div>'''
os.makedirs(os.path.join(HERE,'..','rincon'),exist_ok=True)
open(os.path.join(HERE,'..','rincon','alcohol-isopropilico.html'),'w').write(body)
print(len(body))
