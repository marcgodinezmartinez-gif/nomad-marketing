"""Pone los rótulos (tiras de papel del vídeo 01) encima de las escenas y de las fotos, y saca las tarjetas de 1080×1350.

    /opt/v01/.venv/bin/python montar.py [quien|reyes|londres]

Lee tmp/<escena>.png (escenas.py) y banco/fotos/post/. Escribe salida/carruseles/<carrusel>/NN.jpg y una hoja con todas."""
import sys, os
A = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(f'{A}/../..'); sys.path.insert(0, f'{RAIZ}/marketing/video-01')
from rotulos import tira, SERIF, SANS
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import numpy as np
W, H = 1080, 1350; BOLD = SANS.replace('600SemiBold/InstrumentSans_600SemiBold', '700Bold/InstrumentSans_700Bold'); IZQ = 74

# Una línea es (texto, tamaño, color, giro[, x]). Las grandes van en serif; por debajo de 80, en sans.
T, S = 116, 54
CARRUSELES = {
 'quien': [
  ('q1', [('En todo viaje con amigos', 100, 'papel', .8), ('hay seis personas.', 100, 'menta', -.8, 130), ('¿Cuál eres?', S, 'papel', .7, 150)]),
  ('q2', [('El que organiza.', T+16, 'papel', .8), ('Lleva el plan, las reservas y un plan B.', 48, 'menta', -.6, 100)]),
  ('q3', [('El que dice', T, 'papel', .8), ('«me da igual».', T, 'papel', -.7, 120), ('No le da igual.', S, 'menta', .7, 100)]),
  ('q4', [('El que pregunta', T, 'papel', .8), ('a dónde vamos.', T, 'papel', -.7, 120), ('Ya en el aeropuerto.', S, 'menta', .7, 100)]),
  ('q5', [('El que llega el último.', T, 'papel', .8), ('Siempre.', S+4, 'menta', -.8, 110)]),
  ('q6', [('El que dice', T, 'papel', .8), ('«luego te lo paso».', T, 'papel', -.7, 110), ('Fue en agosto.', S, 'menta', .7, 100)]),
  ('q7', [('El que hace 400 fotos.', T, 'papel', .8), ('Y no manda ninguna.', S, 'menta', -.8, 110)]),
  ('q8', [('Mándaselo al que organiza.', 98, 'papel', .7), ('Se lo merece.', S+4, 'menta', -.8, 110)], ('El plan, escrito. Las cuentas, hechas.',)),
 ],
 'reyes': [
  ('r1', [('¿Y si en Reyes regalas', 108, 'papel', .8), ('un viaje ya organizado?', 108, 'menta', -.7, 90)]),
  ('r2', [('1. Elige la ciudad', T, 'papel', .8), ('y los días.', T, 'papel', -.8, 150)]),
  ('r3', [('2. Hazle el plan.', T+6, 'papel', .8), ('Nomad te lo escribe día a día, con sus horas.', 43, 'menta', -.5, 84)]),
  ('r4', [('3. Una pista por día,', 108, 'papel', .8), ('cada una en su sobre.', 108, 'papel', -.7, 110)]),
  ('r5', [('4. En el último sobre,', 108, 'papel', .8), ('la ciudad.', 108, 'menta', -.8, 150)]),
  ('r6', [('5. Y el código del viaje,', 104, 'papel', .8), ('para que lo lleve en su móvil.', S, 'menta', -.6, 100)]),
  ('r7', [('Guárdalo para', T+4, 'papel', .8), ('la noche del 5.', T+4, 'menta', -.8, 130)], ('Desde 2,99 € el viaje.',)),
 ],
 # Fotos reales. El penúltimo dato es la altura a la que empiezan los rótulos: donde la foto deja sitio.
 'londres': [
  ('f-londres-gallery-noche', [('Londres en viernes:', 118, 'papel', .8), ('cuatro museos gratis', 104, 'papel', -.6, 100), ('abiertos hasta tarde.', 104, 'menta', .6, 74)], (), 905),
  ('f-londres-british', [('British Museum', 128, 'papel', .8), ('Los viernes, hasta las 20:30.', 60, 'menta', -.7, 96), ('Gratis. Recomiendan reservar antes.', 46, 'papel', .5, 74)], (), 960),
  ('f-londres-gallery', [('National Gallery', 128, 'papel', .8), ('Los viernes, hasta las 21:00.', 60, 'menta', -.7, 96), ('Gratis.', 46, 'papel', .6, 74)], (), 960),
  ('f-londres-tate', [('Tate Modern', 128, 'papel', .8), ('Viernes y sábados, hasta las 21:00.', 56, 'menta', -.6, 90), ('La colección, gratis.', 46, 'papel', .6, 74)], (), 960),
  ('f-londres-va', [('Victoria and Albert', 124, 'papel', .8), ('Los viernes, hasta las 22:00.', 60, 'menta', -.7, 96), ('Gratis y sin reserva.', 46, 'papel', .6, 74)], (), 960),
  ('f-londres-anochecer', [('No intentes los cuatro.', T, 'papel', .8), ('Elige uno o dos y ve sin prisa.', 58, 'menta', -.7, 100)], (), 110),
  ('f-londres-va-torre', [('Y dentro, que alguien', 108, 'papel', .8), ('te lo cuente.', 108, 'menta', -.8, 130)], ('Obra a obra. Desde 2,99 € el viaje.',), 74),
 ]}

def base(n):
    if n.startswith('f-'): return Image.open(f'{RAIZ}/banco/fotos/post/{n}.jpg').convert('RGBA')
    return Image.open(f'{A}/tmp/{n}.png').convert('RGB').resize((W, H), Image.LANCZOS).convert('RGBA')
def rotula(im, lineas, y=74, color_abajo=None):
    for i, l in enumerate(lineas):
        tx, tam, col, giro = l[:4]; x = l[4] if len(l) > 4 else IZQ; se = tam >= 80
        z = tira(tx, tam, col, SERIF if se else SANS, 0, .30 if se else .42, .07 if se else .20)
        while z.size[0]-80 > W-x-46: tam -= 2; z = tira(tx, tam, col, SERIF if se else SANS, 0, .30 if se else .42, .07 if se else .20)
        h = z.size[1]-80; z = z.rotate(giro, Image.BICUBIC, expand=True); im.alpha_composite(z, (x-40, max(0, y-40))); y += h-(6 if se else 0)
        if i+1 < len(lineas) and lineas[i+1][1] < 80 <= tam: y += 6
    return y
def firma(im, lineas, y=1160):
    """La única marca del carrusel: icono, nombre exacto de la tienda y una frase."""
    w, h = 932, 142; x = (W-w)//2; ca = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ca)
    so = Image.new('L', (W, H), 0); ImageDraw.Draw(so).rounded_rectangle((x+4, y+12, x+w+4, y+h+12), 34, fill=110); so = so.filter(ImageFilter.GaussianBlur(14)); im.paste((3, 25, 24), (0, 0), so)
    d.rounded_rectangle((x, y, x+w, y+h), 34, fill='#FFFDF9'); ic = Image.open(f'{RAIZ}/banco/marca/icono-app.png').convert('RGB').resize((102, 102), Image.LANCZOS); m = Image.new('L', (408, 408), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 407, 407), 92, fill=255); ca.paste(ic, (x+20, y+20), m.resize((102, 102), Image.LANCZOS))
    d.text((x+148, y+22), 'Nomad: guía de viajes', font=ImageFont.truetype(BOLD, 46), fill='#14120F'); d.text((x+148, y+80), lineas[0], font=ImageFont.truetype(SANS, 36), fill='#0F766E'); im.alpha_composite(ca)
def recorte_app(im, ruta, caja, ancho, y, giro=0, radio=40):
    """Un trozo de una captura real de la app, sin retocar, como una tarjeta."""
    c = Image.open(f'{RAIZ}/banco/capturas/{ruta}').convert('RGB').crop(caja); k = ancho/c.size[0]; c = c.resize((ancho, round(c.size[1]*k)), Image.LANCZOS); m = Image.new('L', (c.size[0]*3, c.size[1]*3), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, m.size[0]-1, m.size[1]-1), radio*3, fill=255); c.putalpha(m.resize(c.size, Image.LANCZOS))
    p = Image.new('RGBA', (c.size[0]+160, c.size[1]+160), (0, 0, 0, 0)); so = Image.new('L', p.size, 0); so.paste(c.getchannel('A').point(lambda v: v*140//255), (86, 104)); p.paste((2, 20, 19, 255), (0, 0), so.filter(ImageFilter.GaussianBlur(26))); p.putalpha(so.filter(ImageFilter.GaussianBlur(26))); p.alpha_composite(c, (80, 80)); p = p.rotate(giro, Image.BICUBIC, expand=True); im.alpha_composite(p, ((W-p.size[0])//2, y-80))
def hoja(rs, sal):
    n = len(rs); c = 4; f = (n+c-1)//c; w = 540; h = 675; g = 24; o = Image.new('RGB', (c*w+(c+1)*g, f*h+(f+1)*g), '#EDEAE4')
    for k, r in enumerate(rs): o.paste(Image.open(r).resize((w, h), Image.LANCZOS), (g+k % c*(w+g), g+k//c*(h+g)))
    o.save(sal, quality=90)
def guarda(im, car, k):
    d = f'{RAIZ}/salida/carruseles/{car}'; os.makedirs(d, exist_ok=True); p = f'{d}/{k:02d}.jpg'; im.convert('RGB').save(p, quality=95, subsampling=0); return p

if __name__ == '__main__':
    for car in (sys.argv[1:] or list(CARRUSELES)):
        rs = []
        for k, t in enumerate(CARRUSELES[car], 1):
            im = base(t[0]); rotula(im, t[1], t[3] if len(t) > 3 else 74)
            if t[0] == 'r3': recorte_app(im, 'plan-paris-dic-680.webp', (8, 244, 672, 838), 930, 420, -1.2)
            if t[0] == 'f-londres-va-torre': recorte_app(im, 'plan-londres-viernes-680.webp', (0, 545, 680, 962), 940, 545, -1.2)
            if len(t) > 2 and t[2]: firma(im, t[2])
            rs.append(guarda(im, car, k))
        hoja(rs, f'{RAIZ}/salida/carruseles/{car}.jpg'); print(car, len(rs))
