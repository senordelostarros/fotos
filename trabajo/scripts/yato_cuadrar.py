# Cuadra fotos oficiales YATO a 1000x1000 fondo blanco. Uso: yato_cuadrar.py entrada salida
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB'); w,h=im.size; s=max(w,h)
c=Image.new('RGB',(s,s),'white'); c.paste(im,((s-w)//2,(s-h)//2))
c=c.resize((1000,1000),Image.LANCZOS)
c.save(sys.argv[2],quality=92)
