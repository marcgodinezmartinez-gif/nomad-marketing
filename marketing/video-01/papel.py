"""Biblioteca de papel recortado: materiales, piezas, muñecos y edificios que se pliegan.

Todo se construye por código con Blender (paquete `bpy`). Las piezas planas viven en el plano XZ
(de pie, mirando a la cámara, que está hacia -Y) y su grosor va en Y.
Nada se anima con fotogramas clave: cada escena tiene una función pose(t) que coloca todo para un
instante, así que cualquier fotograma se puede renderizar suelto y en cualquier orden.
"""
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix, Euler

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTES = os.environ.get('NOMAD_FUENTES', '/home/user/NOMAD/mobile/node_modules/@expo-google-fonts')
F_SERIF = f'{FUENTES}/instrument-serif/400Regular/InstrumentSerif_400Regular.ttf'
F_SERIF_I = f'{FUENTES}/instrument-serif/400Regular_Italic/InstrumentSerif_400Regular_Italic.ttf'
F_SANS = f'{FUENTES}/instrument-sans/600SemiBold/InstrumentSans_600SemiBold.ttf'
F_SANS_B = f'{FUENTES}/instrument-sans/700Bold/InstrumentSans_700Bold.ttf'

# Los colores de la app (mobile/src/theme/tokens.ts) y los que añade la maqueta
C = dict(papel='#FFFDF9', crema='#F5F0E8', tinta='#14120F', verde='#0F766E', noche='#083634', menta='#5EEAD4',
         oro='#B5852C', teja='#A6403A', gris='#6E675C',
         mostaza='#EDB02F', coral='#E0644B', arena='#E9D9BC', kraft='#C99A62', cielo='#BFE6DF', ladrillo='#9C4A36',
         piedra='#EFE4CF', plomo='#7FA5A0', pielA='#F0C39B', pielB='#8A5A3C', pielC='#E3A87C', pielD='#F4D2B2')

def lin(h):
    h = h.lstrip('#'); v = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in v)

_mats = {}
def mat(color, emite=0, brillo=.9, grano=.10):
    """Papel de un color: fibra fina en el relieve y un tono que no es del todo liso."""
    k = (color, emite, brillo)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(f'{color}-{emite}'); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']; rgb = lin(C.get(color, color))
    tc = nt.nodes.new('ShaderNodeTexCoord')
    n1 = nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 28; n1.inputs['Detail'].default_value = 4
    n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 1.7; n2.inputs['Detail'].default_value = 2
    for n in (n1, n2): nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
    bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = grano; bu.inputs['Distance'].default_value = .05
    nt.links.new(n1.outputs[0], bu.inputs['Height']); nt.links.new(bu.outputs[0], b.inputs['Normal'])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value = .90; mr.inputs[4].default_value = 1.06
    nt.links.new(n2.outputs[0], mr.inputs[0])
    mx = nt.nodes.new('ShaderNodeVectorMath'); mx.operation = 'SCALE'; mx.inputs[0].default_value = rgb
    nt.links.new(mr.outputs[0], mx.inputs['Scale']); nt.links.new(mx.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = brillo; b.inputs['Specular IOR Level'].default_value = .25
    if emite:
        b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = emite
    _mats[k] = m; return m

def mat_luz(nombre, color, apagado='#3C5A57'):
    """Ventana: papel oscuro de día, encendida de noche. Se regula con encender(valor)."""
    if nombre in _mats: return _mats[nombre]
    m = bpy.data.materials.new(nombre); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*lin(apagado), 1); b.inputs['Roughness'].default_value = .8
    b.inputs['Emission Color'].default_value = (*lin(color), 1); b.inputs['Emission Strength'].default_value = 0
    _mats[nombre] = m; return m

def encender(nombre, v):
    if nombre in _mats: _mats[nombre].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = v

def mat_foto(ruta):
    if ruta in _mats: return _mats[ruta]
    m = bpy.data.materials.new(os.path.basename(ruta)); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(ruta); nt.links.new(t.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .85; b.inputs['Specular IOR Level'].default_value = .2; _mats[ruta] = m; return m

# ── figuras planas: listas de puntos (x, z) ──────────────────────────────────────────────
def disco(r, n=40, rx=None, cx=0, cz=0):
    rx = rx or r; return [(cx+rx*math.cos(2*math.pi*i/n), cz+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def rect(w, h, r=0, cx=0, cz=0, n=6):
    if r <= 0: return [(cx-w/2, cz-h/2), (cx+w/2, cz-h/2), (cx+w/2, cz+h/2), (cx-w/2, cz+h/2)]
    p = []
    for sx, sz, a0 in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)):
        for i in range(n+1):
            a = math.radians(a0+90*i/n); p.append((cx+sx*(w/2-r)+r*math.cos(a), cz+sz*(h/2-r)+r*math.sin(a)))
    return p
def capsula(l, w):
    """Tira redondeada que cuelga desde (0,0) hacia abajo."""
    return rect(w, l+w, w/2*.98, 0, -l/2, 8)
def arco(w, h, n=14):
    """Ventana o puerta con arco de medio punto; base en z=0."""
    r = w/2; p = [(-r, 0), (r, 0)]
    return p+[(r*math.cos(math.pi*i/n), h-r+r*math.sin(math.pi*i/n)) for i in range(n+1)]

def losa(pts, color, grosor=.05, canto='papel', y=0, bisel=.008, nombre='losa', padre=None):
    """Cartulina recortada con el canto claro, como el alma del papel."""
    me = bpy.data.meshes.new(nombre); bm = bmesh.new()
    a = sum(pts[i][0]*pts[(i+1) % len(pts)][1]-pts[(i+1) % len(pts)][0]*pts[i][1] for i in range(len(pts)))
    if a < 0: pts = pts[::-1]
    vs = [bm.verts.new((x, -grosor/2, z)) for x, z in pts]; f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)], vec=(0, grosor, 0))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for fa in bm.faces: fa.material_index = 0 if abs(fa.normal.y) > .7 else 1
    bm.to_mesh(me); bm.free()
    me.materials.append(color if not isinstance(color, str) else mat(color)); me.materials.append(mat(canto))
    o = bpy.data.objects.new(nombre, me); bpy.context.collection.objects.link(o); o.location.y = y
    if bisel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bisel; b.segments = 1; b.limit_method = 'ANGLE'
    if padre: o.parent = padre
    return o

def vacio(nombre='grupo', padre=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(nombre, None); bpy.context.collection.objects.link(o); o.location = loc
    if padre: o.parent = padre
    return o

_fuentes = {}
def letras(txt, tam, color='tinta', fuente=F_SERIF, padre=None, loc=(0, 0, 0), grosor=.012, alinea='CENTER'):
    if fuente not in _fuentes: _fuentes[fuente] = bpy.data.fonts.load(fuente)
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = txt; cu.font = _fuentes[fuente]; cu.size = tam; cu.extrude = grosor
    cu.align_x = alinea; cu.align_y = 'CENTER'; cu.materials.append(mat(color)); cu.resolution_u = 4
    o = bpy.data.objects.new('txt', cu); bpy.context.collection.objects.link(o); o.rotation_euler = (math.pi/2, 0, 0); o.location = loc
    if padre: o.parent = padre
    return o

def bola(r, color, padre=None, loc=(0, 0, 0), aplasta=1):
    me = bpy.data.meshes.new('bola'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=r); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.materials.append(mat(color, brillo=.35) if isinstance(color, str) else color); o = bpy.data.objects.new('bola', me); bpy.context.collection.objects.link(o)
    o.location = loc; o.scale = (1, aplasta, 1)
    if padre: o.parent = padre
    return o

def bocadillo(txt, tam=.62, color='papel', tinta='tinta', cola=-1, fuente=F_SERIF, padre=None, ancho=None):
    """Bocadillo de cartulina con el texto pegado. El origen está en la punta de la cola."""
    lin_ = txt.split('\n'); w = ancho or max(len(l) for l in lin_)*tam*.40+tam*1.1; h = tam*(1.05*len(lin_)+.75)
    g = vacio('bocadillo', padre); q = rect(w, h, min(h, w)*.32, 0, h/2+tam*.6, 8)
    losa(q, color, .07, padre=g)
    s = cola; losa([(s*w*.10, tam*.75), (s*w*.30, tam*.75), (0, 0)][::1], color, .069, padre=g, bisel=0)
    for i, l in enumerate(lin_):
        letras(l, tam, tinta, fuente, g, (0, -.05, h/2+tam*.6+(len(lin_)-1-2*i)*tam*.52+tam*.02))
    g['w'] = w; g['h'] = h+tam*.6; return g

# ── muñeco de papel articulado con encuadernadores dorados ──────────────────────────────
class Muneco:
    def __init__(s, abrigo='mostaza', piel='pielA', pelo='tinta', bufanda='menta', peinado='mono', pantalon='noche', gafas=False, espalda=False, cascos=False, esc=1, barba=False):
        s.r = vacio('muneco'); s.r.scale = (esc,)*3; r = s.cuerpo = vacio('cuerpo', s.r); s.esc = esc
        s.piernas = []
        for sx in (-1, 1):
            h = vacio('cadera', r, (sx*.2, .06, .92)); losa(capsula(.74, .23), pantalon, .05, padre=h)
            z = losa([(-.13, -.92), (.24*(1 if not espalda else .6), -.92), (.22*(1 if not espalda else .6), -.80), (.05, -.72), (-.13, -.70)], 'coral' if abrigo != 'coral' else 'papel', .09, padre=h, y=-.01); s.piernas.append(h)
        losa([(-.62, .62), (.62, .62), (.58, .9), (.40, 1.86), (.26, 2.02), (-.26, 2.02), (-.40, 1.86), (-.58, .9)], abrigo, .07, padre=r)
        if not espalda:
            losa(rect(.03, 1.2, 0, 0, 1.3), 'tinta', .012, padre=r, y=-.045, bisel=0)
            for z in (1.0, 1.3, 1.6): losa(disco(.05, 14, cx=.1, cz=z), 'papel', .02, padre=r, y=-.05, bisel=0)
            for sx in (-1, 1): losa(rect(.24, .05, 0, sx*.33, .98), 'tinta', .012, padre=r, y=-.045, bisel=0)
        else:
            losa(rect(.74, .86, .2, 0, 1.42), 'verde' if abrigo != 'verde' else 'coral', .16, padre=r, y=-.13); losa(rect(.5, .34, .08, 0, 1.24), 'menta', .04, padre=r, y=-.23)
            for sx in (-1, 1): losa(rect(.09, .3, 0, sx*.26, 1.9), 'tinta', .02, padre=r, y=-.06)
        losa(rect(.62, .24, .11, 0, 2.04), bufanda, .10, padre=r, y=-.05)
        if not espalda: losa([(.02, 2.0), (.24, 2.0), (.34, 1.48), (.10, 1.44)], bufanda, .05, padre=r, y=-.085)
        c = s.cabeza = vacio('cabeza', r, (0, -.04, 2.12))
        if peinado == 'mono':
            losa(disco(.22, 24, cx=.05, cz=1.02), pelo, .08, padre=c, y=.05); losa(disco(.56, 40, cz=.42, rx=.58), pelo, .06, padre=c, y=.07)
        elif peinado == 'rizo':
            p = []
            for i in range(44):
                a = 2*math.pi*i/44; q = .66+.055*math.cos(11*a); p.append((q*math.cos(a), .48+q*math.sin(a)*.98))
            losa(p, pelo, .07, padre=c, y=.06)
        elif peinado == 'melena': losa([(-.55, -.42), (-.40, -.48), (.40, -.48), (.55, -.42), (.6, .45), (.42, .86), (0, 1.0), (-.42, .86), (-.6, .45)], pelo, .06, padre=c, y=.07)
        else: losa(disco(.50, 36, cz=.46), pelo, .05, padre=c, y=.06)
        losa(disco(.48, 40, cz=.40, rx=.46), piel, .07, padre=c)
        s.bocas = {}; s.ojos = {}
        if espalda: losa(disco(.50, 40, cz=.43, rx=.49), pelo, .05, padre=c, y=-.06)
        else:
            fl = [(.47*math.cos(math.radians(a)), .42+.49*math.sin(math.radians(a))) for a in range(8, 173, 8)]
            if peinado == 'gorro':
                losa([(-.5, .56), (.5, .56), (.46, .86), (.2, 1.04), (-.2, 1.04), (-.46, .86)], bufanda, .07, padre=c, y=-.05); losa(rect(1.08, .2, .08, 0, .58), 'papel', .05, padre=c, y=-.09); losa(disco(.13, 20, cz=1.1), 'papel', .1, padre=c, y=-.05)
            else: losa(fl+[(-.2, .62), (.05, .72), (.30, .60)], pelo, .05, padre=c, y=-.05)
            if barba: losa([(-.44, .32), (-.3, .18), (.3, .18), (.44, .32), (.36, .02), (.14, -.12), (-.14, -.12), (-.36, .02)], pelo, .03, padre=c, y=-.04)
            for sx in (-1, 1): losa(disco(.075, 18, cx=sx*.28, cz=.25), 'coral', .012, padre=c, y=-.05, bisel=0)
            for n in ('abiertos', 'cerrados', 'arriba'):
                g = vacio(n, c); s.ojos[n] = g
                for sx in (-1, 1):
                    if n == 'cerrados': losa([(sx*.17+.09*math.cos(math.radians(a)), .36+.06*math.sin(math.radians(a))) for a in range(180, 361, 20)]+[(sx*.17+.06*math.cos(math.radians(a)), .375+.03*math.sin(math.radians(a))) for a in range(360, 179, -20)], 'tinta', .015, padre=g, y=-.055, bisel=0)
                    else: losa(disco(.058, 18, cx=sx*.17, cz=.38+(.05 if n == 'arriba' else 0)), 'tinta', .02, padre=g, y=-.055, bisel=0)
            if gafas:
                for sx in (-1, 1):
                    e = disco(.15, 28, cx=sx*.18, cz=.38); i = disco(.118, 28, cx=sx*.18, cz=.38)
                    for k in range(28):
                        q = (k+1) % 28; losa([e[k], e[q], i[q], i[k]], 'tinta', .015, 'tinta', padre=c, y=-.075, bisel=0)
                losa(rect(.1, .025, 0, 0, .40), 'tinta', .015, padre=c, y=-.075, bisel=0)
            def b(n, p): s.bocas[n] = losa(p, 'tinta' if n != 'risa' else 'teja', .015, 'tinta', padre=c, y=-.055, bisel=0)
            sm = lambda w, h, z: [(w*math.cos(math.radians(a)), z+h*math.sin(math.radians(a))) for a in range(180, 361, 15)]
            b('sonrisa', sm(.13, .10, .19)+[(x*.75, z*.6+.076+.012) for x, z in sm(.13, .10, .19)[::-1]]); b('o', disco(.07, 18, cz=.13)); b('recta', rect(.18, .03, .01, 0, .14)); b('risa', sm(.15, .15, .20)); b('triste', [(x, .30-z) for x, z in sm(.12, .09, .19)]+[(x*.72, .30-(z*.6+.09)) for x, z in sm(.12, .09, .19)[::-1]])
        if cascos:
            for sx in (-1, 1): losa(rect(.17, .34, .08, sx*.50, .38), 'coral', .2, padre=c, y=-.02)
            e = [(.56*math.cos(math.radians(a)), .42+.62*math.sin(math.radians(a))) for a in range(0, 181, 9)]; i = [(.49*math.cos(math.radians(a)), .42+.55*math.sin(math.radians(a))) for a in range(180, -1, -9)]
            losa(e+i, 'papel', .1, padre=c, y=-.02)
        s.brazos = []
        for sx in (-1, 1):
            h = vacio('hombro', r, (sx*.42, -.09, 1.80)); losa(capsula(.52, .21), abrigo, .05, padre=h); k = vacio('codo', h, (0, -.02, -.52)); losa(capsula(.42, .19), abrigo, .05, padre=k, y=-.02)
            losa(disco(.125, 20, cz=-.52), piel, .055, padre=k, y=-.03); bola(.045, 'oro', h, (0, -.05, 0), .5); bola(.035, 'oro', k, (0, -.06, 0), .5); s.brazos.append((h, k))
        s.cara('abiertos', 'recta')
    def cara(s, ojos=None, boca=None):
        for d, v in ((s.ojos, ojos), (s.bocas, boca)):
            if v and d:
                for k, o in d.items():
                    for q in ([o]+list(o.children)): q.hide_render = k != v
    def brazo(s, i, hombro, codo=0):
        h, k = s.brazos[i]; h.rotation_euler.y = math.radians(hombro); k.rotation_euler.y = math.radians(codo)
    def anda(s, t, ritmo=2.0, amp=26, brazos=True):
        """Ciclo de andar: ritmo en pasos por segundo."""
        f = math.sin(math.pi*ritmo*t); s.piernas[0].rotation_euler.y = math.radians(amp*f); s.piernas[1].rotation_euler.y = math.radians(-amp*f)
        s.cuerpo.location.z = .07*abs(math.cos(math.pi*ritmo*t)); s.cuerpo.rotation_euler.y = math.radians(2.5*f); s.cabeza.rotation_euler.y = math.radians(-3*f)
        if brazos: s.brazo(0, 10-18*f, -14); s.brazo(1, -10-18*f, 14)

# ── curvas de tiempo ─────────────────────────────────────────────────────────────────────
def corta(x, a=0., b=1.): return max(a, min(b, x))
def tramo(t, a, b): return corta((t-a)/(b-a)) if b > a else float(t >= a)
def suave(x): x = corta(x); return x*x*(3-2*x)
def sale(x): x = corta(x); return 1-(1-x)**3
def rebota(x, s=1.9): x = corta(x); return 1+(s+1)*(x-1)**3+s*(x-1)**2
def mezcla(a, b, x): return a+(b-a)*x
def tembleque(i, paso, g=.35): r = random.Random(i*7919+paso); return math.radians(r.uniform(-g, g))

# ── cinta: la ruta del viaje ─────────────────────────────────────────────────────────────
class Cinta:
    """Tira de papel que se desenrolla por una lista de puntos 3D (Catmull-Rom)."""
    def __init__(s, pts, ancho=.5, color='menta', n=260, emite=0):
        P = [Vector(p) for p in pts]; P = [2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; q = []
        for i in range(1, len(P)-2):
            for k in range(40):
                u = k/40; a, b, c, d = P[i-1:i+3]; q.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
        q.append(P[-2]); L = [0]
        for i in range(1, len(q)): L.append(L[-1]+(q[i]-q[i-1]).length)
        s.L = L[-1]; s.q = q; s.l = L; s.ancho = ancho; s.n = n
        me = bpy.data.meshes.new('cinta'); vs = []; fs = []
        for i in range(n+1): vs += [(0, 0, 0)]*2
        for i in range(n): fs.append((2*i, 2*i+1, 2*i+3, 2*i+2))
        me.from_pydata(vs, [], fs); me.materials.append(mat(color, emite)); s.o = bpy.data.objects.new('cinta', me); bpy.context.collection.objects.link(s.o)
        m = s.o.modifiers.new('g', 'SOLIDIFY'); m.thickness = .035; m.offset = 0
    def en(s, d):
        d = corta(d, 0, s.L-1e-4); a, b = 0, len(s.l)-1
        while b-a > 1:
            m = (a+b)//2
            if s.l[m] <= d: a = m
            else: b = m
        u = (d-s.l[a])/max(1e-9, s.l[b]-s.l[a]); p = s.q[a].lerp(s.q[b], u); return p, (s.q[b]-s.q[a]).normalized()
    def dibuja(s, d0, d1, lado=None, onda=0, fase=0, frente=None, afila=(0, 0)):
        """Pinta la cinta entre d0 y d1. frente: hacia dónde mira la cara; afila: largo de las puntas."""
        me = s.o.data; s.o.hide_render = d1-d0 < .02
        if s.o.hide_render: return
        for i in range(s.n+1):
            d = d0+(d1-d0)*i/s.n; p, tg = s.en(d); sd = lado(d) if lado else tg.cross(Vector(frente) if frente else Vector((0, 0, 1)))
            if sd.length < 1e-3: sd = Vector((1, 0, 0))
            an = 1.
            if afila[0]: an *= math.sin(math.pi/2*corta((d-d0)/afila[0]))**.7
            if afila[1]: an *= math.sin(math.pi/2*corta((d1-d)/afila[1]))**.7
            sd = sd.normalized()*s.ancho/2*max(.02, an); p = p+Vector((0, 0, onda*math.sin(d*2.2+fase)))
            me.vertices[2*i].co = p-sd; me.vertices[2*i+1].co = p+sd
        me.update()

# ── edificios que se pliegan: paneles con bisagra en la base ─────────────────────────────
class Pliegue:
    """Un conjunto de paneles con bisagra. abre(x): 0 = tumbados en el suelo, 1 = de pie."""
    def __init__(s, padre): s.g = padre; s.p = []; s.sube = []
    def panel(s, o, eje, cerrado, ini=0, dur=.5, escala=False): s.p.append((o, eje, cerrado, ini, dur, escala)); return o
    def abre(s, x):
        for o, eje, cer, ini, dur, esc in s.p:
            k = rebota(tramo(x, ini, ini+dur), 1.5) if x < 1 else 1; a = math.radians(cer)*(1-k)
            o.rotation_euler = o['base']; o.rotation_euler.rotate_axis(eje, a); o.hide_render = x <= ini+1e-4 and ini > 0
            for h in o.children_recursive: h.hide_render = o.hide_render
            if esc: o.scale = (1, 1, max(.001, k))

def corona(pl, n, r, alto, color, z0=0, ini=0, dur=.45, perfil='muro', ventanas=None, giro=0, padre=None, segs=9, inclina=0):
    """n paneles en anillo que se levantan como pétalos: muro, cono o cúpula."""
    pad = padre or pl.g; w = 2*r*math.tan(math.pi/n); piezas = []
    for i in range(n):
        a = giro+2*math.pi*i/n; h = vacio('bis', pad, (r*math.sin(a), -r*math.cos(a), z0)); h.rotation_euler = (0, 0, a); h['base'] = (0, 0, a)
        if perfil == 'muro':
            losa([(-w/2, 0), (w/2, 0), (w/2, alto), (-w/2, alto)], color, .05, padre=h)
            for v in (ventanas or []): losa([(x+v[0], z+v[1]) for x, z in v[2]], v[3], .03, 'tinta', padre=h, y=-.03, bisel=0)
        elif perfil == 'cono':
            l = math.hypot(r, alto); o = losa([(-w/2, 0), (w/2, 0), (0, l)], color, .035, padre=h); o.rotation_euler.x = -math.atan2(r, alto)
        else:
            me = bpy.data.meshes.new('gajo'); vs = []; fs = []
            for k in range(segs+1):
                b = math.pi/2*k/segs; rr = r*math.cos(b); zz = alto*math.sin(b); ww = rr*math.tan(math.pi/n); vs += [(-ww, r-rr, zz), (ww, r-rr, zz)]
            for k in range(segs): fs.append((2*k, 2*k+1, 2*k+3, 2*k+2))
            me.from_pydata(vs, [], fs); me.materials.append(mat(color)); o = bpy.data.objects.new('gajo', me); bpy.context.collection.objects.link(o); o.parent = h
            m = o.modifiers.new('g', 'SOLIDIFY'); m.thickness = .04
        pl.panel(h, 'X', 90 if perfil == 'muro' else 105, ini+.03*(i % 3), dur); piezas.append(h)
    return piezas

def caja(pl, w, d, alto, color, z0=0, ini=0, dur=.45, frente=None, lados=None, tapa=None, padre=None, loc=(0, 0)):
    """Cuatro paredes que se levantan desde su desarrollo y una tapa que se cierra."""
    pad = padre or pl.g; r = []
    for i, (ww, dx, dy, a) in enumerate(((w, 0, -d/2, 0), (d, w/2, 0, math.pi/2), (w, 0, d/2, math.pi), (d, -w/2, 0, -math.pi/2))):
        h = vacio('bis', pad, (loc[0]+dx, loc[1]+dy, z0)); h['base'] = (0, 0, a); h.rotation_euler = (0, 0, a)
        losa([(-ww/2, 0), (ww/2, 0), (ww/2, alto), (-ww/2, alto)], color, .05, padre=h)
        for v in ((frente if i in (0, 2) else lados) or []): losa([(x+v[0], z+v[1]) for x, z in v[2]], v[3], .03, 'tinta', padre=h, y=-.03, bisel=0)
        pl.panel(h, 'X', 90, ini+.05*i, dur); r.append(h)
    if tapa:
        h = vacio('tapa', pad, (loc[0], loc[1]+d/2, z0+alto)); h['base'] = (0, 0, 0); o = losa(rect(w+.06, d+.06), tapa, .05, padre=h); o.rotation_euler.x = math.pi/2; o.location = (0, -d/2, 0)
        pl.panel(h, 'X', -100, ini+dur*.7, dur*.7); r.append(h)
    return r

# ── escenario ────────────────────────────────────────────────────────────────────────────
def limpia():
    bpy.ops.wm.read_factory_settings(use_empty=True); _mats.clear(); _fuentes.clear()
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.use_adaptive_sampling = False
    c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 1; c.transmission_bounces = 0; c.transparent_max_bounces = 2
    c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3
    sc.render.use_persistent_data = True; sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    return sc
def mundo(color, fuerza):
    b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = (*(color if not isinstance(color, str) else lin(C.get(color, color))), 1); b.inputs[1].default_value = fuerza
def area(loc, mira, energia, tam, color=(1, 1, 1)):
    l = bpy.data.lights.new('area', 'AREA'); l.energy = energia; l.size = tam; l.color = color; o = bpy.data.objects.new('area', l); bpy.context.collection.objects.link(o); o.location = loc; apunta(o, mira); return o
def apunta(o, p): o.rotation_euler = (Vector(p)-Vector(o.location)).to_track_quat('-Z', 'Y').to_euler()
def camara(lente=50, f=.6):
    c = bpy.data.cameras.new('cam'); c.lens = lente; c.dof.use_dof = f > 0; c.dof.aperture_fstop = f or 1; c.clip_end = 400
    o = bpy.data.objects.new('cam', c); bpy.context.collection.objects.link(o); bpy.context.scene.camera = o; return o
def fondo(color, prof=14, alto=40, ancho=90, radio=6):
    """Ciclorama: el suelo sube en curva y no hay horizonte."""
    me = bpy.data.meshes.new('fondo'); pr = [(-60, 0), (prof, 0)]+[(prof+radio*math.sin(math.radians(a)), radio-radio*math.cos(math.radians(a))) for a in range(6, 91, 6)]+[(prof+radio, alto)]
    vs = []; fs = []
    for y, z in pr: vs += [(-ancho/2, y, z), (ancho/2, y, z)]
    for i in range(len(pr)-1): fs.append((2*i, 2*i+1, 2*i+3, 2*i+2))
    me.from_pydata(vs, [], fs); me.materials.append(mat(color, grano=.05))
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new('fondo', me); bpy.context.collection.objects.link(o); return o

# ── la marca: los tres recortes del logotipo ─────────────────────────────────────────────
def marca(alto=1, svg='/home/user/NOMAD/mobile/assets/nomad_soft_swoosh_logo.svg', paso=6):
    """Los tres trazos del SVG de la app como listas de puntos (x, z), centrados y con la altura pedida."""
    import re
    fig = []
    for d in re.findall(r'<path d="([^"]+)"', open(svg).read()):
        tk = re.findall(r'[MmCcLlZz]|-?\d+', d); i = 0; x = y = 0; p = []; c = ''
        while i < len(tk):
            if tk[i].isalpha(): c = tk[i]; i += 1
            if c in 'zZ': continue
            if c == 'M': x, y = int(tk[i]), int(tk[i+1]); i += 2; p.append((x, y)); c = 'l'
            elif c == 'l': x += int(tk[i]); y += int(tk[i+1]); i += 2; p.append((x, y))
            elif c == 'c':
                a = [int(v) for v in tk[i:i+6]]; i += 6
                for k in range(1, paso+1):
                    u = k/paso; w = 1-u; p.append((x+3*w*w*u*a[0]+3*w*u*u*a[2]+u**3*a[4], y+3*w*w*u*a[1]+3*w*u*u*a[3]+u**3*a[5]))
                x += a[4]; y += a[5]
        q = [p[0]]
        for v in p[1:]:
            if math.dist(v, q[-1]) > 12: q.append(v)
        fig.append(q[:-1] if math.dist(q[0], q[-1]) < 12 else q)
    X = [v[0] for f in fig for v in f]; Y = [v[1] for f in fig for v in f]; cx, cy, h = (max(X)+min(X))/2, (max(Y)+min(Y))/2, max(Y)-min(Y)
    return [[((x-cx)/h*alto, (y-cy)/h*alto) for x, y in f] for f in fig]
