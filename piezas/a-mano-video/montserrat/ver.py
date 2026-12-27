# hoja de contactos de las fotos de la mesa que ya hay:  $PY ver.py <alto> salida.jpg [t0 t1 paso]
import sys, os, json, math
from PIL import Image, ImageDraw
AQ = os.path.dirname(os.path.abspath(__file__)); Q = json.load(open(AQ + '/act/cuadros.json')); a = sys.argv; d = AQ + ('/baja/t' if a[1] == '1920' else '/baja/t' + a[1]); t0, t1, p = (float(x) for x in (a[3:6] or (0, 99, .1))); I = []; u = None
i = t0
while i < min(t1, len(Q['L']) / 10):
    h = Q['L'][int(i * 10 + 1e-6)]
    if h and h != u and os.path.exists(f'{d}/{h}.png'): I.append((i, f'{d}/{h}.png')); u = h
    i += p
n = 12; w, h = 210, 373; o = Image.new('RGB', (n * (w + 4), math.ceil(len(I) / n) * (h + 4)), 'white'); D = ImageDraw.Draw(o)
for k, (t, f) in enumerate(I): x, y = k % n * (w + 4), k // n * (h + 4); o.paste(Image.open(f).convert('RGB').resize((w, h), 3), (x, y)); D.text((x + 5, y + 5), f'{t:.1f}', fill='yellow')
o.save(a[2], quality=88); print(len(I))
