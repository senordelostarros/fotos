"""Realza fotos oficiales lavadas (blanquecinas): oscurece medios, más contraste y nitidez; el fondo blanco queda blanco.
Uso: python3 realzar_foto.py entrada.jpg [salida.jpg]"""
import sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
def realzar(im):
    a=np.asarray(im.convert('RGB')).astype(float)/255
    im=Image.fromarray((a**1.35*255).astype('uint8'))
    im=ImageEnhance.Color(im).enhance(1.05)
    im=ImageEnhance.Contrast(im).enhance(1.08)
    return im.filter(ImageFilter.UnsharpMask(radius=2,percent=110,threshold=2))
if __name__=='__main__':
    realzar(Image.open(sys.argv[1])).save(sys.argv[-1],quality=92)
