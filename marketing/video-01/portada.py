"""La portada: el instante en que se cae la torre, con el título dentro del recorte 3:4 de la cuadrícula.
Uso: python portada.py <fotograma.jpg> [salida.jpg]"""
import sys
from PIL import Image, ImageFilter
from rotulos import tira, W, H, AQUI
im = Image.open(sys.argv[1]).convert('RGB')
if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2))
im = im.convert('RGBA')
for tx, x, y, g, c in (('Siempre lo', 395, 372, 2.4, 'papel'), ('organizas tú.', 600, 566, -1.5, 'menta')):
    z = tira(tx, 150, c).rotate(g, Image.BICUBIC, expand=True); im.alpha_composite(z, (x-z.size[0]//2, y-z.size[1]//2))
im.convert('RGB').save(sys.argv[2] if len(sys.argv) > 2 else f'{AQUI}/../out/video-01-portada.jpg', quality=95, subsampling=0)
