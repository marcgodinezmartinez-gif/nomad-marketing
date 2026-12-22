"""Las escenas de papel de los carruseles «Quién es quién» y «Reyes», con el motor del vídeo 01.

    /opt/v01/.venv/bin/python escenas.py <escena>[,<escena>...] [--alto 1350] [--spp 40]

Deja tmp/<escena>.png, sin texto: los rótulos los pone montar.py. tmp/ no se versiona."""
import sys, os, math, random, argparse, time
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(f'{AQUI}/../..'); sys.path.insert(0, f'{RAIZ}/marketing/video-01')
import bpy
from papel import *
from PIL import Image, ImageDraw, ImageFont, ImageOps
AQUI = os.path.dirname(os.path.abspath(__file__)); T = f'{AQUI}/tmp'; os.makedirs(T, exist_ok=True); FOTOS = f'{RAIZ}/banco/fotos/post'
TINTA, PAPEL, VERDE, NOCHE, MENTA_, CORAL, GRIS = '#14120F', '#FFFDF9', '#0F766E', '#083634', '#5EEAD4', '#E0644B', '#B9AF9F'
f = ImageFont.truetype

# ── papeles dibujados ────────────────────────────────────────────────────────────────────
def hoja(w=700, h=960, c=PAPEL): i = Image.new('RGB', (w, h), c); return i, ImageDraw.Draw(i)
def guarda(i, n): p = f'{T}/p-{n}.png'; i.save(p); return p
def garabato(d, x, y, w, r, c=GRIS, g=9): d.line([(x+k*w/16, y+r.uniform(-5, 5)) for k in range(17)], fill=c, width=g, joint='curve')
def lista(tit, sem, c=PAPEL, n=7, hechas=3):
    i, d = hoja(c=c); r = random.Random(sem); d.text((56, 40), tit, font=f(F_SERIF, 150), fill=TINTA)
    for j in range(n):
        y = 290+j*92; d.rounded_rectangle((60, y-26, 112, y+26), 10, outline=TINTA, width=7)
        if j < hechas: d.line((68, y, 84, y+16, 112, y-24), fill=CORAL, width=12)
        garabato(d, 146, y, r.randint(250, 470), r)
    return guarda(i, f'lista{sem}')
def calendario(mes, primero, dias, marcados=(), n=''):
    """primero: en qué día de la semana cae el 1 (0 = lunes)."""
    i, d = hoja(840, 860); d.rectangle((0, 0, 840, 210), fill=CORAL); d.text((60, 22), mes, font=f(F_SERIF, 150), fill=PAPEL)
    for j in range(dias):
        c, l = (j+primero) % 7, (j+primero)//7; x, y = 96+c*108, 300+l*96
        if j+1 in marcados: d.ellipse((x-46, y-46, x+46, y+46), fill=MENTA_)
        d.text((x, y), str(j+1), font=f(F_SANS, 46), fill=TINTA, anchor='mm')
    return guarda(i, f'cal-{n or mes}')
def panel():
    i, d = hoja(1180, 640, '#14120F'); d.text((50, 26), 'Salidas', font=f(F_SERIF, 110), fill=PAPEL)
    for j, (h, c, p) in enumerate((('06:40', 'Londres', '7'), ('07:15', 'Roma', '12'), ('07:50', 'París', '3'), ('08:05', 'Lisboa', '9'))):
        y = 190+j*106; d.rounded_rectangle((44, y, 1136, y+88), 12, fill='#26231E')
        d.text((70, y+44), h, font=f(F_SANS_B, 58), fill='#EDB02F', anchor='lm'); d.text((330, y+44), c, font=f(F_SANS_B, 58), fill=PAPEL, anchor='lm'); d.text((1100, y+44), p, font=f(F_SANS_B, 58), fill=MENTA_, anchor='rm')
    return guarda(i, 'panel')
def plano():
    i, d = hoja(1000, 1000, '#EFE4CF'); r = random.Random(8)
    for j in range(70):
        x, y = r.randint(-90, 1000), r.randint(-90, 1000); d.rounded_rectangle((x, y, x+r.randint(70, 180), y+r.randint(60, 160)), 12, fill=r.choice((PAPEL, '#E3D4B4', '#CFE3D8')))
    d.line([(k*110-50, 720+90*math.sin(k*.8)) for k in range(12)], fill='#8CCFC4', width=120, joint='curve')
    d.line([(150, 880), (260, 610), (480, 540), (560, 330), (800, 170)], fill=VERDE, width=20, joint='curve')
    return guarda(i, 'plano')
def copia(n, w=520, h=430, borde=30, titulo=None):
    im = ImageOps.fit(Image.open(f'{FOTOS}/{n}.jpg').convert('RGB'), (w-2*borde, h-2*borde), Image.LANCZOS, centering=(.5, .45)); i, _ = hoja(w, h, '#FFFFFF'); i.paste(im, (borde, borde))
    if titulo: ImageDraw.Draw(i).text((borde+44, borde+20), titulo, font=f(F_SERIF, 230), fill=NOCHE)
    return guarda(i, f'copia-{n}-{w}')
def tarjeta(lineas, n, w=900, h=620, tam=112, pie=None):
    i, d = hoja(w, h); d.text((60, 40), lineas[0], font=f(F_SANS, 46), fill=VERDE)
    for j, l in enumerate(lineas[1:]): d.text((58, 112+j*tam*1.02), l, font=f(F_SERIF, tam), fill=TINTA)
    if pie: r = random.Random(2); d.text((58, h-190), pie, font=f(F_SANS_B, 92), fill=TINTA); x = 58+d.textlength(pie, font=f(F_SANS_B, 92))+22; [d.rounded_rectangle((x+k*66, h-160, x+44+k*66, h-104), 10, fill='#CFE3D8') for k in range(8)]
    return guarda(i, f'tarjeta-{n}')

# ── piezas ───────────────────────────────────────────────────────────────────────────────
def lamina(ruta, w, padre=None, loc=(0, 0, 0), giro=0, g=.03, h=None):
    """Papel de pie con una imagen por delante, w de ancho."""
    a, b = Image.open(ruta).size; h = h or w*b/a; x, y, z = w/2, g/2, h/2; me = bpy.data.meshes.new('lamina')
    me.from_pydata([(-x, -y, -z), (x, -y, -z), (x, -y, z), (-x, -y, z), (-x, y, -z), (x, y, -z), (x, y, z), (-x, y, z)], [], [(0, 1, 2, 3), (5, 4, 7, 6), (4, 0, 3, 7), (1, 5, 6, 2), (3, 2, 6, 7), (4, 5, 1, 0)])
    uv = me.uv_layers.new()
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
    me.materials.append(mat_foto(ruta)); me.materials.append(mat('papel'))
    for i, p in enumerate(me.polygons): p.material_index = 0 if i == 0 else 1
    o = bpy.data.objects.new('lamina', me); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler.y = math.radians(giro)
    m = o.modifiers.new('b', 'BEVEL'); m.width = .006; m.segments = 1
    if padre: o.parent = padre
    return o
def en_mano(m, i, o, giro=0, dx=0, dz=0, dy=-.14):
    """Cuelga una pieza de la mano i, derecha aunque el brazo esté girado."""
    h, k = m.brazos[i]; o.parent = k; t = h.rotation_euler.y+k.rotation_euler.y+m.cuerpo.rotation_euler.y; c, s = math.cos(-t), math.sin(-t)
    o.location = (dx*c+dz*s, dy, -.52-dx*s+dz*c); o.rotation_euler.y = -t+math.radians(giro)
def maleta(color='coral', esc=1, asoma=False):
    g = vacio('maleta'); losa(rect(1.15, 1.45, .16, 0, .95), color, .42, padre=g); losa(rect(1.15, .07, 0, 0, .95), 'tinta', .43, padre=g, bisel=0)
    for x in (-.34, .34): losa(rect(.07, 1.40, 0, x, .95), 'papel', .44, padre=g, bisel=0)
    for x in (-.4, .4): losa(disco(.11, 18, cx=x, cz=.12), 'tinta', .3, padre=g)
    for x in (-.2, .2): losa(rect(.05, .75, 0, x, 2.0), 'tinta', .05, padre=g)
    losa(rect(.5, .1, .04, 0, 2.38), 'tinta', .09, padre=g)
    if asoma:
        losa([(.5, 1.5), (1.05, 1.62), (1.15, 1.22), (.92, 1.18), (.85, 1.36), (.5, 1.28)], 'mostaza', .05, padre=g, y=-.03); losa([(-.55, .62), (-1.02, .46), (-.95, .22), (-.55, .34)], 'menta', .05, padre=g, y=.03)
    g.scale = (esc,)*3; return g
def movil(ancho=.42):
    g = vacio('movil'); losa(rect(ancho, ancho*1.95, ancho*.16), 'tinta', .06, padre=g); losa(rect(ancho*.86, ancho*1.76, ancho*.1), 'menta', .02, padre=g, y=-.035); losa(disco(ancho*.17, 24), 'tinta', .02, padre=g, y=-.05, bisel=0); losa(disco(ancho*.09, 20), 'papel', .02, padre=g, y=-.06, bisel=0); return g
def sobre(txt, w=2.7, h=1.8, color='kraft', abierto=False, sello='coral', padre=None, tinta='tinta'):
    """Sobre visto por delante: el origen está en el centro de abajo. Abierto enseña la solapa subida y deja sitio detrás de la cara."""
    g = vacio('sobre', padre); losa(rect(w, h, .04, 0, h/2), color, .05, padre=g, y=.10)
    losa(rect(w, h, .04, 0, h/2), color, .05, padre=g, y=-.10)
    if abierto: losa([(-w/2+.03, h-.02), (w/2-.03, h-.02), (w*.08, h+h*.52), (-w*.08, h+h*.52)], '#B5854A', .04, padre=g, y=.13)
    else:
        losa([(-w/2+.02, h-.01), (w/2-.02, h-.01), (w*.06, h*.46), (-w*.06, h*.46)], '#D3AC72', .035, padre=g, y=-.145); losa([(.21*math.cos(a)*(1+.07*math.sin(5*a)), h*.47+.21*math.sin(a)*(1+.07*math.cos(4*a))) for a in [2*math.pi*k/36 for k in range(36)]], sello, .05, sello, padre=g, y=-.18)
    if txt: letras(txt, .52, tinta, F_SERIF, g, (0, -.135 if abierto else -.14, h*(.42 if abierto else .20)))
    return g
def corona(color, joya, w=1.5, h=1.05):
    g = vacio('corona'); losa([(-w/2, 0), (w/2, 0), (w*.56, h), (w*.27, h*.55), (0, h*1.12), (-w*.27, h*.55), (-w*.56, h)], color, .09, padre=g); losa(rect(w*1.02, .2, .03, 0, .12), joya, .12, padre=g)
    for x, z in ((-w*.56, h), (0, h*1.12), (w*.56, h)): losa(disco(.12, 22, cx=x, cz=z+.05), joya, .12, padre=g, y=-.02)
    return g
def avion(padre=None):
    g = vacio('avion', padre); losa([(-.9, .05), (.95, .38), (-.35, -.12)], 'papel', .025, padre=g); losa([(-.35, -.12), (.95, .38), (-.2, -.5)], '#DDEFEA', .025, padre=g, y=-.03); return g
def chincheta(x, z, y, color='coral', r=.13): losa(disco(r, 24, cx=x, cz=z), color, .1, y=y)

# ── plató ────────────────────────────────────────────────────────────────────────────────
def plato(color, mira=2.75, dist=9.6, alto=None):
    limpia(); mundo('#CFC8BC', .55); fondo(color, prof=4.2, radio=7)
    area((-6.5, -9, 12), (0, 0, 2), 2300, 5, (1, .95, .87)); area((8, -7, 5), (0, 0, 2), 620, 7, (.92, 1, .97)); area((3, 7, 11), (0, 0, 3), 800, 4, (1, .9, .72))
    c = camara(50, 0); c.location = (0, -dist, (alto or mira)+.25); apunta(c, (0, 0, mira)); return c
def org(**k): return Muneco(gafas=True, **k)
def igual(**k): return Muneco('noche', 'pielA', '#5A3825', 'mostaza', 'corto', 'plomo', barba=True, **k)
def aero(**k): return Muneco('coral', 'pielB', 'tinta', 'mostaza', 'gorro', 'noche', **k)
def tarde(**k): return Muneco('menta', 'pielC', '#3B2417', 'coral', 'melena', 'noche', **k)
def luego(**k): return Muneco('#6F8FB8', 'pielD', '#B4502B', 'papel', 'rizo', 'noche', **k)
def fotos(**k): return Muneco('papel', 'pielB', 'tinta', 'coral', 'corto', 'verde', cascos=True, **k)

def q1():
    plato('#0F5F58', 2.55, 10.2)
    losa(rect(5.0, .95, .05, 0, .475), 'crema', 1.0, padre=None, y=1.35)
    G = [(aero, -1.55, 1.2, .95), (igual, 0, 1.2, .95), (luego, 1.55, 1.2, .95), (tarde, -1.65, -.5, 0), (org, 0, -.6, 0), (fotos, 1.58, -.5, 0)]
    for k, (h, x, y, z) in enumerate(G):
        m = h(esc=.80); m.r.location = (x, y, z); m.cuerpo.rotation_euler.y = math.radians((3, -2, 2, -5, 1, 3)[k]); m.cabeza.rotation_euler.y = math.radians((-4, 3, -5, 6, -2, 4)[k])
        if h is org: m.brazo(0, 28, 100); m.brazo(1, -28, -100); m.cara('abiertos', 'sonrisa'); en_mano(m, 0, lamina(lista('Plan A', 1), .72), 7, .1, .28); en_mano(m, 1, lamina(lista('Plan B', 2, '#FBEFC9', hechas=1), .72), -7, -.1, .28)
        elif h is igual: m.brazo(0, 30, 98); m.brazo(1, -30, -98); m.cara('cerrados', 'recta')
        elif h is aero: m.brazo(0, 150, 20); m.brazo(1, -12, 16); m.cara('arriba', 'o')
        elif h is luego: m.brazo(0, 10, -30); m.brazo(1, -60, -80); m.cara('arriba', 'sonrisa')
        elif h is tarde: m.brazo(0, 20, 60); m.brazo(1, -14, 10); m.piernas[0].rotation_euler.y = math.radians(18); m.cara('abiertos', 'o')
        else: m.brazo(0, 12, -14); m.brazo(1, -26, -118); m.cara('abiertos', 'risa'); en_mano(m, 1, movil(.4), 6, 0, .14)
def q2():
    plato('#0F766E'); m = org(); m.r.location = (0, 0, 0); m.cuerpo.rotation_euler.y = math.radians(-2); m.cabeza.rotation_euler.y = math.radians(4)
    m.brazo(0, 52, 82); m.brazo(1, -52, -82); m.cara('abiertos', 'sonrisa'); en_mano(m, 0, lamina(lista('Plan A', 1), 1.35), -7, -.25, .55); en_mano(m, 1, lamina(lista('Plan B', 2, '#FBEFC9', hechas=1), 1.35), 8, .25, .55)
    x = maleta('menta', .82); x.location = (-1.75, .7, 0); x.rotation_euler.y = math.radians(-3); lamina(plano(), 1.1, None, (1.95, .55, .57), 6)
def q3():
    plato('#C4503A'); m = igual(esc=.9); m.r.location = (-.2, 0, 0); m.cabeza.rotation_euler.y = math.radians(-9); m.brazo(0, 34, 96); m.brazo(1, -34, -96); m.cara('cerrados', 'recta')
    b = bocadillo('Donde queráis.', .48, 'papel', 'tinta', 1); b.location = (.42, -.5, 2.56); b.rotation_euler.y = math.radians(3)
    p = maleta('mostaza', .8); p.location = (1.85, .8, 0); p.rotation_euler.y = math.radians(4)
def q4():
    plato('#3E8E9B'); lamina(panel(), 3.5, None, (.98, 1.6, 2.72), 0, .12)
    for x in (-.3, 2.3): losa(rect(.09, 1.9, 0, x, .95), 'tinta', .09, y=1.65)
    m = aero(); m.r.location = (-1.62, -.4, 0); m.r.scale = (.92,)*3; m.cabeza.rotation_euler.y = math.radians(12); m.brazo(0, 8, 6); m.brazo(1, -98, -14); m.cara('arriba', 'o')
    p = maleta('mostaza', .78); p.location = (.35, -.35, 0); p.rotation_euler.y = math.radians(-2)
def q5():
    plato('#CF9526'); m = tarde(); m.r.location = (.55, -.2, .16); m.cuerpo.rotation_euler.y = math.radians(13); m.cabeza.rotation_euler.y = math.radians(-6); m.piernas[0].rotation_euler.y = math.radians(50); m.piernas[1].rotation_euler.y = math.radians(-46)
    m.brazo(0, 62, -6); m.brazo(1, -40, -92); m.cara('abiertos', 'o'); p = maleta('verde', .82, True); p.location = (-1.62, -.1, .22); p.rotation_euler.y = math.radians(17)
    for k, (x, z, w) in enumerate(((-.55, 1.95, .8), (-.75, 1.62, .55), (-.5, 1.29, .7))): losa(rect(w, .07, .03, x, z), 'papel', .03, y=.4)
    r = vacio('reloj', None, (-1.35, 1.4, 3.25)); losa(disco(.62, 48), 'papel', .12, 'tinta', padre=r); losa(disco(.66, 48), 'tinta', .1, 'tinta', padre=r, y=.03)
    for a in range(12): losa(rect(.04, .1, 0, .5*math.sin(a*math.pi/6), .5*math.cos(a*math.pi/6)), 'tinta', .02, padre=r, y=-.07, bisel=0)
    for a, l, g in ((205, .34, .07), (54, .47, .05)): o = losa(rect(g, l, 0, 0, l/2), 'coral' if g < .06 else 'tinta', .02, padre=r, y=-.09, bisel=0); o.rotation_euler.y = math.radians(a)
def q6():
    plato('#8E3630'); m = luego(esc=.9); m.r.location = (-1.0, -.3, 0); m.cuerpo.rotation_euler.y = math.radians(-3); m.cabeza.rotation_euler.y = math.radians(-8); m.brazo(0, 22, -52); m.brazo(1, -30, -110); m.cara('arriba', 'o'); en_mano(m, 1, movil(.42), 6, .02, .16)
    for k, (me, p, d) in enumerate((('Agosto', 5, 31), ('Septiembre', 1, 30), ('Octubre', 3, 31), ('Noviembre', 6, 30), ('Diciembre', 1, 31))): lamina(calendario(me, p, d), 1.34, None, (1.52+.13*k-.10*(k % 2), 1.4-.34*k, 2.98-.53*k), (-7, 5, -3, 6, -4)[k])
    b = bocadillo('Mañana sin falta.', .36, 'papel', 'tinta', 1); b.location = (-.86, -.8, 2.72); b.rotation_euler.y = math.radians(-2)
def q7():
    plato('#0B4A46'); m = fotos(); m.r.location = (0, -.3, 0); m.cabeza.rotation_euler.y = math.radians(-5); m.brazo(0, 44, 92); m.brazo(1, -44, -92); m.cara('abiertos', 'risa')
    p = movil(.52); en_mano(m, 1, p, 8, .02, .22)
    F = ['f-roma-plaza', 'f-lisboa-terraza', 'f-lisboa-nata', 'f-carmel-gente', 'f-roma-comida', 'f-porto', 'f-roma-noche', 'f-madrid', 'f-bcn-festa', 'f-roma-desayuno', 'f-alhambra', 'f-lisboa-comercio', 'f-debod-reflejo', 'f-oia', 'f-milan', 'f-roma-calle']
    P = [(-2.0, 2.95), (-1.0, 3.42), (.2, 3.55), (1.35, 3.40), (2.2, 2.85), (-2.25, 1.95), (2.3, 1.85), (-1.75, 1.05), (1.85, .98), (-2.3, .35), (2.35, .28), (-1.15, .28), (1.15, .30), (-1.45, 2.42), (1.5, 2.40), (0, .02)]
    r = random.Random(5)
    for k, (n, (x, z)) in enumerate(zip(F, P)):
        if k < 15: lamina(copia(n), 1.02, None, (x, 1.1-.09*k+(.5 if k in (13, 14) else 0), z+.1), r.uniform(-15, 15), .02)
def q8():
    plato('#0F766E', 2.2, 10.6)
    m = org(); m.r.location = (0, -.5, .62); m.cabeza.rotation_euler.y = math.radians(-3); m.brazo(0, 146, 14); m.brazo(1, -146, -14); m.cara('cerrados', 'risa')
    losa(rect(1.7, .62, .04, 0, .31), 'mostaza', 1.1, y=-.3); letras('1', .62, 'noche', F_SERIF, None, (0, -.87, .32))
    for h, x, a in ((tarde, -1.85, 1), (luego, 1.85, -1), (aero, -1.35, 1), (fotos, 1.35, -1)):
        q = h(esc=.66); at = abs(x) < 1.6; q.r.location = (x*1.02, .9 if at else -.3, .55 if at else 0); q.cabeza.rotation_euler.y = math.radians(8*a); q.cara('abiertos', 'sonrisa')
        q.brazo(0, 60 if a > 0 else 20, 75 if a > 0 else -60); q.brazo(1, -20 if a > 0 else -60, 60 if a > 0 else -75)
    r = random.Random(3)
    for k in range(46): x, z = r.uniform(-2.7, 2.7), r.uniform(2.3, 4.2); o = losa(rect(.13, .08), r.choice(('menta', 'mostaza', 'coral', 'papel')), .015, y=r.uniform(-1.4, 1.2), bisel=0); o.location.x = x; o.location.z = z; o.rotation_euler = (r.uniform(-1, 1), r.uniform(-3, 3), r.uniform(-1, 1))

def r1():
    plato('#A8392A', 2.45, 9.8); L = 3.3; al = 1.3
    for y in (-.8, .8): losa(rect(L, al, .04, .25, al/2), 'kraft', .06, y=y)
    for x in (.25-L/2, .25+L/2): o = losa(rect(1.6, al, .02, 0, al/2), 'kraft', .06); o.rotation_euler.z = math.pi/2; o.location = (x, 0, 0)
    losa(rect(.42, al+.02, 0, .25, al/2), 'menta', .02, y=-.85, bisel=0)
    for k, (tx, x, z, g, y) in enumerate((('Día 1', -.82, 1.30, -9, .45), ('Día 3', 1.34, 1.32, 9, .15), ('Día 2', .26, 1.22, 1, -.3))):
        s = sobre(tx, 1.9, 1.5, ('#EFE4CF', 'kraft', 'papel')[k], sello=('coral', 'verde', 'mostaza')[k]); s.location = (x, y, z); s.rotation_euler.y = math.radians(g)
        for o in s.children:
            if o.type == 'FONT': o.location.z = .28; o.location.x = (-.42, .42, 0)[k]; o.scale = (.76,)*3
    a = avion(); a.location = (1.85, -.6, 3.55); a.rotation_euler.y = math.radians(-14); a.scale = (.72,)*3
    t = vacio('tapa', None, (-1.72, -1.35, .02)); t.rotation_euler.y = math.radians(-11); t.scale = (.74,)*3; losa(rect(1.75, 1.75, .04, 0, .9), '#D3AC72', .18, padre=t); losa(rect(.3, 1.76, 0, 0, .9), 'menta', .19, padre=t, bisel=0); losa(rect(1.76, .3, 0, 0, .9), 'menta', .195, padre=t, bisel=0)
    for q in (-1, 1): losa([(.34*math.cos(a)+q*.33, .9+.21*math.sin(a)) for a in [2*math.pi*k/30 for k in range(30)]], '#38C9B3', .05, padre=t, y=-.13)
    losa(disco(.13, 22, cz=.9), 'menta', .08, padre=t, y=-.17)
def r2():
    plato('#0F766E', 2.75, 9.6); lamina(plano(), 2.6, None, (.98, .7, 1.62), 7)
    o = vacio('p', None, (1.42, .45, 1.98)); losa(disco(.30, 34, cz=.42), 'coral', .12, padre=o); losa([(-.27, .30), (.27, .30), (0, -.12)], 'coral', .118, padre=o, bisel=0); losa(disco(.12, 24, cz=.42), 'papel', .05, padre=o, y=-.06)
    lamina(calendario('Febrero', 0, 28, (5, 6, 7)), 2.75, None, (-.92, -.35, 1.60), -5)
def r3(): plato('#0B4A46', 2.75, 9.6)
def r4():
    plato('#CF9526', 2.6, 9.6); s = sobre('Día 1', 3.3, 1.9, 'kraft', True); s.location = (0, -.2, .15); lamina(tarjeta(['Tu primera pista', 'Zapato cómodo.', 'Empiezas al lado', 'de un río.'], 'pista', 900, 720, 134), 2.85, s, (.02, 0, 2.42), 2)
    for tx, x, y, g, c, se in (('Día 2', -1.34, -1.5, -6, 'papel', 'coral'), ('Día 3', 1.34, -1.55, 6, '#EFE4CF', 'verde')):
        q = sobre(tx, 1.6, 1.1, c, sello=se); q.location = (x, y, .06); q.rotation_euler.y = math.radians(g)
        for o in q.children:
            if o.type == 'FONT': o.location.z = .16; o.scale = (.58,)*3
def r5():
    plato('#0F5F58', 2.6, 9.6); s = sobre('El último', 3.5, 1.7, 'kraft', True); s.location = (0, -.6, .02); lamina(copia('f-paris-eiffel', 900, 1010, 46, 'París'), 2.35, s, (.0, 0, 2.36), -3)
    a = avion(); a.location = (-1.95, -.8, 3.0); a.rotation_euler.y = math.radians(-20); a.scale = (.62,)*3
def r6():
    plato('#A8392A', 2.6, 9.6); lamina(tarjeta(['Código del viaje', 'París', '3 días'], 'codigo', 900, 640, 150, 'PAR-'), 2.9, None, (-.86, .1, 1.95), -5)
    g = vacio('m', None, (1.36, -.7, 1.72)); g.rotation_euler.y = math.radians(6); losa(rect(1.55, 3.1, .24), 'tinta', .13, padre=g); losa(rect(1.40, 2.92, .18), 'crema', .03, padre=g, y=-.07); losa(rect(.42, .1, .05, 0, 1.32), 'tinta', .02, padre=g, y=-.09, bisel=0)
    for z, t in ((.88, 'Entra con'), (.56, 'el código')): letras(t, .34, 'tinta', F_SERIF, g, (0, -.10, z))
    losa(rect(1.16, .42, .1, 0, .02), 'papel', .03, padre=g, y=-.09); letras('PAR-', .23, 'tinta', F_SANS, g, (-.32, -.115, .03)); losa(rect(.03, .24, 0, -.02, .02), 'verde', .01, padre=g, y=-.115, bisel=0)
    losa(rect(1.16, .42, .2, 0, -.55), 'verde', .05, padre=g, y=-.10); letras('Unirse', .22, 'papel', F_SANS, g, (0, -.135, -.54))
def r7():
    plato('#0F766E', 2.0, 10.0)
    losa(rect(6.6, .5, .03, 0, .25), 'crema', 1.7, y=.4)
    for k, (c, j, x, z, g) in enumerate((('mostaza', 'coral', -1.72, .50, -5), ('menta', 'mostaza', 0, .50, 0), ('coral', 'menta', 1.72, .50, 5))): o = corona(c, j); o.location = (x, .1-.25*(k == 1), z); o.rotation_euler.y = math.radians(g)

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('que'); p.add_argument('--alto', type=int, default=1350); p.add_argument('--spp', type=int, default=40); a = p.parse_args()
    for n in a.que.split(','):
        t0 = time.time(); globals()[n](); sc = bpy.context.scene; r = sc.render; r.resolution_y = a.alto; r.resolution_x = a.alto*4//5; r.resolution_percentage = 100; sc.cycles.samples = a.spp; sc.cycles.seed = 7
        r.image_settings.file_format = 'PNG'; r.filepath = f'{T}/{n}.png'; bpy.ops.render.render(write_still=True); print(n, round(time.time()-t0, 1), 's', flush=True)
