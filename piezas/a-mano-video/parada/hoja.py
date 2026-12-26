# python3 hoja.py <carpeta> <salida.jpg> [ancho] : los fotogramas de una carpeta, en una hoja
import sys, glob
from PIL import Image, ImageDraw
F = sorted(glob.glob(sys.argv[1] + '/*.jpg')); w = int(sys.argv[3]) if len(sys.argv) > 3 else 300; h = w * 16 // 9; n = min(len(F), 2000 // w if w > 300 else 8); f = -(-len(F) // n)
m = Image.new('RGB', (n * w, f * h))
for i, q in enumerate(F): m.paste(Image.open(q).resize((w, h), Image.LANCZOS), (i % n * w, i // n * h)); ImageDraw.Draw(m).text((i % n * w + 6, i // n * h + 4), f'{int(q[-8:-4]) / 30:.1f}', fill=(255, 255, 0))
m.save(sys.argv[2], quality=88); print(m.size, len(F))
