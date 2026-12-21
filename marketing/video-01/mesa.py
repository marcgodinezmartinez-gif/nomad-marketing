"""Escena 1: la torre que se cae, los bocadillos y la cinta que sale del montón (0 a 9,3 s)."""
import bpy, math, random, numpy as np
from mathutils import Quaternion, Vector
from papel import *
import fisica

FIN = 9.4
# (instante en que cae, texto, x, y, z de la punta, inclinación, color, tamaño, cola)
GLOBOS = [(2.20, '¿A qué hora?', -.95, -1.0, 1.95, 5, 'papel', .62, 1), (2.62, '¿Dónde comemos?', .72, -.75, 3.0, -4, 'menta', .62, -1),
          (3.04, '¿Y si llueve?', -.85, -.5, 4.12, -5, 'mostaza', .62, 1), (3.44, '¿Qué toca hoy?', .8, -.25, 5.2, 6, 'papel', .62, -1),
          (4.45, 'Yo me adapto.', .04, -2.5, 2.35, -3, 'coral', .75, -1)]

def hoja3d(a, l, g, q):
    """Papel de la torre: caja fina con la textura por las dos caras."""
    me = bpy.data.meshes.new('hoja'); x, y, z = a/2, l/2, g/2
    me.from_pydata([(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)], [],
                   [(4, 5, 6, 7), (3, 2, 1, 0), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    uv = me.uv_layers.new(); c = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0), (1, 0), (1, 1), (0, 1)]
    for i in range(8): uv.data[i].uv = c[i]
    me.materials.append(mat_foto(f'{AQUI}/tmp/hojas/{q}.png')); me.materials.append(mat('papel' if not q.startswith('libro') else 'crema'))
    for i, p in enumerate(me.polygons): p.material_index = 0 if i < 2 else 1
    o = bpy.data.objects.new('hoja', me); bpy.context.collection.objects.link(o)
    m = o.modifiers.new('b', 'BEVEL'); m.width = .006; m.segments = 1; o.rotation_mode = 'QUATERNION'; return o

class Mesa:
    def __init__(s):
        limpia(); mundo('#2B8C82', .55)
        fondo('#0F5F58', prof=5, radio=7)
        s.luz = area((-6.5, -9, 12), (0, 0, 2), 2300, 5, (1, .95, .86)); area((8, -7, 5), (0, 0, 2), 520, 7, (.75, 1, .96)); area((3, 7, 11), (0, 0, 3), 900, 4, (1, .86, .62))
        s.org = Muneco(gafas=True); s.fis = np.load(f'{AQUI}/tmp/fisica.npz')['M']; Pz = fisica.piezas(); s.hojas = [hoja3d(*p) for p in Pz]; s.plano = min((k for k, p in enumerate(Pz) if p[3].startswith('plano')), key=lambda k: np.hypot(s.fis[-1, k, 0], s.fis[-1, k, 1]+2.5))
        # la mano que asoma del montón, con el lápiz
        m = s.mano = vacio('mano'); losa(capsula(1.5, .24), 'mostaza', .06, padre=m); losa(disco(.16, 22, cz=.14), 'pielA', .07, padre=m)
        for k in range(3): losa(capsula(.17, .075), 'pielA', .06, padre=m).location = (-.09+.09*k, -.01, .36)
        l = vacio('lapiz', m, (.02, -.09, .22)); l.rotation_euler.y = math.radians(-62); losa(rect(.11, .95), 'coral', .08, padre=l); losa([(-.055, .475), (.055, .475), (0, .66)], 'kraft', .08, padre=l); losa(rect(.11, .12, cz=-.53), 'menta', .085, padre=l)
        s.glob = []
        for t0, tx, x, y, z, inc, col, tam, cola in GLOBOS:
            g = bocadillo(tx, tam, col, 'papel' if col == 'coral' else 'tinta', cola); g.location = (x, y, z); s.glob.append(g)
        # la cinta y la ficha de la app
        s.cinta = Cinta([(-1.0, .2, .3), (-1.7, -.8, 1.5), (-2.45, -1.3, 3.2), (-2.1, -1.1, 5.6), (-.2, -1.0, 6.75), (1.95, -1.3, 6.0), (2.4, -2.0, 4.4), (1.95, -2.7, 3.2), (1.15, -2.75, 3.3), (.8, -2.72, 3.66)], .52, '#49D2BD', 220)
        f = s.ficha = vacio('ficha'); losa(rect(3.5, 2.7, .34, 0, 0), 'papel', .09, padre=f)
        for z, tx in ((.80, 'Londres'), (.02, '15 – 17 ene')):
            losa(rect(3.0, .62, .18, 0, z), 'crema', .04, padre=f, y=-.06); letras(tx, .46, 'tinta', F_SERIF, f, (-1.32, -.09, z+.01), alinea='LEFT')
        losa(rect(.92, .42, .20, .92, .02), 'menta', .03, padre=f, y=-.09); letras('3 días', .27, 'noche', F_SANS, f, (.92, -.115, .03))
        b = s.boton = vacio('boton', f, (0, -.07, -.84)); losa(rect(3.0, .66, .32), 'verde', .09, padre=b); letras('Generar viaje', .33, 'papel', F_SANS, b, (0, -.06, .01))
        s.cam = camara(50, .9); s.enc = vacio('enc'); s.foco = area((-2.5, -17, 7), (0, -12, 4.6), 0, 3, (1, .93, .82)); s.cam.data.dof.focus_object = s.enc
    def pose(s, t):
        td = math.floor(t*15+1e-6)/15; paso = int(td*15)   # los papeles y los muñecos van a 15 poses por segundo
        # hojas: la simulación, y al final salen volando hacia la cámara
        f = min(len(s.fis)-1, int(round(td*30))); vuela = tramo(td, 8.55, 9.3)
        for k, o in enumerate(s.hojas):
            x, y, z, *q = s.fis[f, k]; r = random.Random(k)
            if vuela > 0:
                u = max(0, td-8.55-r.uniform(0, .18)); a = r.uniform(0, 6.28); d = 9*u*u
                x += math.cos(a)*d*.8+x*u*1.2; y -= d*1.1+u*1.5; z += u*(3+r.uniform(0, 5))+math.sin(a)*d*.35
                e = Quaternion((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1)), u*r.uniform(3, 9)); q = e @ Quaternion(q)
            o.location = (x, y, z); o.rotation_quaternion = q
            o.hide_render = bool(k >= fisica.TORRE and np.abs(s.fis[f, k, :3]-s.fis[0, k, :3]).max() < .02)
        # la muñeca aguanta la torre y desaparece debajo
        m = s.org; v = fisica.vaiven(td); c = tramo(td, .95, 1.5); sal = rebota(tramo(td, 6.35, 6.85), 1.6)
        m.r.location = (v*.12, 0, 0) if c < 1 else (0, -.35, 0)
        m.cuerpo.rotation_euler.y = math.radians(v*9)*(1-c)+tembleque(1, paso)
        if td < 1.7:
            q = c*c; m.r.scale = (1+.28*q, 1, 1-.74*q); m.cabeza.rotation_euler.y = math.radians(-v*14); m.brazo(0, 158+v*18, 22); m.brazo(1, -158+v*18, -22)
            m.piernas[0].rotation_euler.y = math.radians(8+v*16); m.piernas[1].rotation_euler.y = math.radians(-8+v*16)
            m.cara('abiertos' if td < .42 else 'arriba', 'recta' if td < .42 else 'o')
        else:
            m.r.scale = (1, 1, 1); m.r.location = (.05, -1.35, -3.4+3.05*sal); m.cuerpo.rotation_euler.y = math.radians(-4)*sal+tembleque(1, paso); m.cabeza.rotation_euler.y = math.radians(5 if td < 7.3 else -4)
            m.brazo(0, 60, 95); m.brazo(1, -60, -95); par = 7.02 < td < 7.12; m.cara('cerrados' if par else ('abiertos' if td < 6.9 else 'arriba'), 'o' if td < 7.6 else 'sonrisa')
        esc = m.r.children_recursive
        if 1.7 <= td < 6.35:
            for o in esc: o.hide_render = True
        elif td >= 6.35 or td < 1.7:
            oc = {q for d in (m.ojos, m.bocas) for g in d.values() for q in ([g]+list(g.children))}
            for o in esc:
                if o not in oc: o.hide_render = False
        # la mano que pide auxilio, y el último bocadillo que la hunde
        ha = 2.34 < td < 6.5; z = mezcla(-.4, 2.3, rebota(tramo(td, 2.36, 2.72))); z -= .95*rebota(tramo(td, 4.60, 4.85), 1.2); z -= 2.6*tramo(td, 6.2, 6.4)
        s.mano.location = (.8, -2.05, z); s.mano.rotation_euler.y = math.radians(8*math.sin(td*8)*(1 if td < 4.6 else .15)-4)+tembleque(2, paso)
        for o in s.mano.children_recursive: o.hide_render = not ha
        # bocadillos: caen, se clavan y vibran
        for i, (g, (t0, tx, x, y, zz, inc, *_)) in enumerate(zip(s.glob, GLOBOS)):
            u = td-t0; vis = u > -.27
            for o in g.children_recursive: o.hide_render = not vis
            if not vis: continue
            cae = max(0, -u); g.location = (x, y, zz+cae*cae*90); am = math.exp(-max(0, u)*6)*math.cos(max(0, u)*26)
            g.rotation_euler.y = math.radians(inc+(9*am if u > 0 else 0)+(1.2*math.exp(-max(0, td-4.45)*5)*math.sin(td*40) if td > 4.45 and i < 4 else 0))+tembleque(10+i, paso, .25)
            sx = 1+(.10*am if u > 0 else -.06); g.scale = (sx, 1, 2-sx)
            if td > 6.15: w = max(0, td-6.15-.05*i); g.location.z += w*w*70; g.rotation_euler.y += w*(1 if i % 2 else -1)*1.4   # se los lleva el aire
        # cinta y ficha
        d1 = s.cinta.L*suave(tramo(t, 6.55, 7.75)); toca = tramo(t, 8.12, 8.22)-tramo(t, 8.26, 8.42); s.cinta.dibuja(0, d1-.22+.22*toca, onda=.04, fase=-t*5, frente=(.25, 1, .15), afila=(2.5, 1.6))
        e = rebota(tramo(td, 6.85, 7.3), 1.5); s.ficha.location = (0, -2.0, mezcla(10.5, 4.55, e)); s.ficha.scale = (.92,)*3; s.ficha.rotation_euler = (math.radians(-4), math.radians(-2.5)+tembleque(20, paso, .2), 0)
        for o in s.ficha.children_recursive: o.hide_render = td < 6.85
        s.boton.location.y = -.07+.06*toca; q = 1-.05*toca; s.boton.scale = (q, 1, q)
        if vuela > 0: s.ficha.location.y -= 14*max(0, td-8.65)**2; s.ficha.rotation_euler.x += 2.5*max(0, td-8.65)
        # cámara: quieta mientras todo se cae; después se acerca despacio
        k = suave(tramo(t, 5.6, 8.2)); g = suave(tramo(t, 1.05, 1.9)); sac = math.exp(-max(0, t-1.32)*7)*(t > 1.32)*.10+math.exp(-max(0, t-4.45)*9)*(t > 4.45)*.09
        s.cam.location = (sac*math.sin(t*63), -13.6-g*1.2+k*.4-tramo(t, 8.5, 9.4)**2*2, 4.7-.2*g+k*.2+sac*math.cos(t*71))
        apunta(s.cam, (0, 0, 4.55-.1*g-.25*k)); s.enc.location = (0, mezcla(-.4, -2.0, k), 2)
        if t > 8.6:   # un plano se separa del resto y tapa el objetivo: por ahí se entra en la ciudad
            bpy.context.view_layer.update(); o = s.hojas[s.plano]; u = tramo(t, 8.6, 9.3); w = u*u*(3-2*u); a = Vector(s.fis[-1, s.plano, :3]); q0 = Quaternion(s.fis[-1, s.plano, 3:]); cq = s.cam.matrix_world.to_quaternion()
            fin = s.cam.location+cq @ Vector((0, -.02, -1.75)); o.location = a.lerp(fin, w)+Vector((.6*math.sin(math.pi*w), 0, 1.3*math.sin(math.pi*w))); o.rotation_quaternion = q0.slerp(cq @ Quaternion((0, 0, 1), .25*(1-u)), suave(u)); s.enc.location = Vector((0, -2, 2)).lerp(o.location, suave(tramo(t, 8.85, 9.2)))
        c = s.cam.location; s.foco.location = c+Vector((-1.6, -.8, 1.9)); apunta(s.foco, c+Vector((0, 1.75, -.1))); s.foco.data.energy = 185*suave(tramo(t, 8.75, 9.15))
    def igual(s, k):
        """Con la cámara quieta, un fotograma de cada dos es repetido: no hace falta calcularlo."""
        t = k/30; return k % 2 == 1 and (t < 1.0 or 2.8 < t < 4.4 or 5.0 < t < 5.6)
