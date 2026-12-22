"""Escena 2: los papeles se pliegan en Londres. Una mañana, una tarde y una noche (9,3 a 25,2 s)."""
import bpy, math, random, numpy as np
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from papel import *
import monumentos as M
X0, X1, Y0, Y1, PX = -16, 16, -10, 74, 64
SOHO = 51.2; NOCHE = 20.5; SUBE = 24.0; FIN = 25.3
RUTA = [(0, -8, .05), (0, -2.5, .05), (-.6, 1.5, .05), (-.75, 5.5, .05), (-.6, 9.8, .05), (-.5, 13, .05), (-.5, 18.5, .05), (.3, 22, .05), (.8, 25.5, .05), (.4, 29, .05), (-.6, 32.5, .05), (-.8, 36.5, .05), (0, 40.5, .05), (.8, 44, .05), (.7, 47.5, .05), (0, 50.5, .05), (0, 54, .05), (0, 60, .05), (0, 68, .05)]
# dónde va la muñeca (la y de la ruta) en cada instante
PASO = [(9.3, -2.2), (10.1, .6), (11.0, 4.4), (12.0, 9.6), (13.0, 15.6), (13.8, 20.2), (15.0, 26.6), (16.2, 32.6), (17.4, 39.4), (18.5, 44.8), (19.4, 49.8), (20.6, 54.4)]
# cámara: instante, posición, punto al que mira
CAM = [(9.3, (0, -1.6, 3.0), (0, -1.25, 0)), (9.8, (0, -6.4, 5.0), (.2, 1.5, .6)), (10.6, (-.4, -3.8, 3.4), (1.0, 6, 1.9)), (11.3, (-.5, .2, 2.7), (.7, 9, 2.3)), (12.1, (-.35, 5.2, 1.9), (0, 13, 2.4)), (12.8, (-.2, 10.8, 1.65), (0, 17.6, 2.1)), (13.4, (-.1, 15.2, 1.75), (-.5, 22, 1.8)),
       (14.1, (.5, 17.6, 2.5), (-1.0, 25, 1.7)), (14.9, (.9, 21.0, 3.1), (-.2, 30, 2.1)), (15.7, (.7, 25.6, 3.5), (1.1, 35, 2.8)), (16.6, (.1, 28.4, 3.3), (1.3, 36, 2.9)), (17.4, (-.1, 34.4, 3.3), (-.9, 44.5, 3.0)), (18.3, (.5, 37.8, 3.0), (-.9, 46.5, 3.0)), (19.2, (.5, 44.8, 2.3), (0, 54, 1.9)), (20.6, (0, 49.9, 1.8), (0, 57.3, 1.75))]
CIELO = [(9.3, '#FBE3C0', '#A9DDD5', '#FFDDB0', 2.4, 34, -48, .60), (12.0, '#E6F2E6', '#8FD3CB', '#FFF3DE', 2.45, 52, -40, .62), (15.5, '#F7EED2', '#86CFC8', '#FFF0D2', 2.45, 48, -28, .62), (17.4, '#FFD79C', '#8CC6BE', '#FFCF8C', 2.5, 30, 38, .52), (18.8, '#F79A66', '#4B918B', '#FF9B58', 2.1, 17, 52, .38), (19.8, '#C9655C', '#124F4E', '#E98A6A', .7, 14, 55, .32), (20.5, '#176C64', '#062B2A', '#9FD8E8', .45, 40, -35, .24), (40, '#176C64', '#062B2A', '#9FD8E8', .45, 40, -35, .24)]

def curva(P, t):
    """Interpola una lista (t, v1, v2...) con pendientes suaves, sin pasarse de largo."""
    T = [p[0] for p in P]; V = np.array([np.hstack(p[1:]) for p in P], float); t = corta(t, T[0], T[-1]); i = max(0, min(len(T)-2, int(np.searchsorted(T, t, 'right'))-1))
    D = [(V[k+1]-V[k])/(T[k+1]-T[k]) for k in range(len(T)-1)]
    def m(k):
        if k == 0: return D[0]
        if k == len(T)-1: return D[-1]
        a, b = D[k-1], D[k]; h0, h1 = T[k]-T[k-1], T[k+1]-T[k]; r = (a*h1+b*h0)/(h0+h1); return np.where(a*b <= 0, 0, np.sign(r)*np.minimum(np.abs(r), 3*np.minimum(np.abs(a), np.abs(b))))
    h = T[i+1]-T[i]; u = (t-T[i])/h; a, b = V[i], V[i+1]
    return (2*u**3-3*u*u+1)*a+(u**3-2*u*u+u)*h*m(i)+(-2*u**3+3*u*u)*b+(u**3-u*u)*h*m(i+1)
def color_t(P, t, c):
    i = max(0, min(len(P)-2, sum(p[0] <= t for p in P)-1)); u = corta((t-P[i][0])/(P[i+1][0]-P[i][0])); a, b = P[i][c], P[i+1][c]
    if isinstance(a, str): return tuple(mezcla(x, y, u) for x, y in zip(lin(a), lin(b)))
    return mezcla(a, b, u)

def plano():
    """El plano de Londres que hace de suelo, con sus dobleces."""
    ruta = f'{AQUI}/tmp/hojas/suelo.png'; w, h = (X1-X0)*PX, (Y1-Y0)*PX; r = random.Random(8); P = lambda x, y: ((x-X0)*PX, (Y1-y)*PX)
    i = Image.new('RGB', (w, h), '#F6EDDB'); d = ImageDraw.Draw(i); y = Y0
    while y < Y1:
        a = r.uniform(1.7, 2.7); x = X0
        while x < X1:
            b = r.uniform(1.5, 3.2); q = [P(x+.14, y+a-.14), P(x+b-.14, y+.14)]
            if q[1][0]-q[0][0] > 6: d.rounded_rectangle((*q[0], *q[1]), 17, fill=r.choice(('#E6D3AE', '#EBDDBE', '#DFC9A0', '#E8D6B4', '#EBC9B4', '#B5D8C6', '#A5D0BE' if r.random() < .6 else '#E6D3AE')))
            x += b
        y += a
    N = 60; ori = [P(X0+(X1-X0)*k/N, 11.7+.5*math.sin(k*.23)+(abs(k-N/2)/N)**2*7) for k in range(N+1)]; ori2 = [P(X0+(X1-X0)*k/N, 18.9+.5*math.sin(k*.2+1)+(abs(k-N/2)/N)**2*7) for k in range(N+1)]
    d.polygon(ori+ori2[::-1], fill='#8FD0C8'); d.line(ori, fill='#FFFBF2', width=17); d.line(ori2, fill='#FFFBF2', width=17)
    for k in range(70): x, y = r.uniform(X0, X1), r.uniform(12.6, 18); X, Y = P(x, y); d.arc((X-24, Y-11, X+24, Y+15), 200, 340, fill='#BFE8E1', width=5)
    c = Cinta.__new__(Cinta); pts = [P(p[0], p[1]) for p in RUTA]; d.line(pts, fill='#FFFBF2', width=int(2.0*PX), joint='curve')
    for x, y in pts: d.ellipse((x-PX, y-PX, x+PX, y+PX), fill='#FFFBF2')
    i = i.filter(ImageFilter.GaussianBlur(1.1))   # PIL dibuja sin suavizar: así no se ven los dientes
    a = np.asarray(i).astype(np.float32)   # dobleces: una luz y una sombra a cada lado
    for k in range(0, h, 6*PX): g = np.exp(-np.abs(np.arange(h)-k)/13.)[:, None, None]; s = np.sign(np.arange(h)-k)[:, None, None]; a *= 1-.07*g*(s > 0)+.03*g*(s < 0)
    for k in range(0, w, 8*PX): g = np.exp(-np.abs(np.arange(w)-k)/13.)[None, :, None]; s = np.sign(np.arange(w)-k)[None, :, None]; a *= 1-.07*g*(s > 0)+.03*g*(s < 0)
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(ruta); return ruta

def nube(k):
    r = random.Random(k); g = vacio('nube'); a = r.uniform(.8, 1.3); p = []
    for cx, cz, rr, a0, a1 in ((-.75, 0, .32, 270, 90), (-.38, .22, .42, 200, 60), (.25, .28, .46, 150, 30), (.75, .02, .34, 90, -90)):
        n = 10; q = [(cx+rr*math.cos(math.radians(a0+(a1-a0)*i/n)), cz+rr*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]; p += q
    pts = [(1.09*math.cos(b)*(1+.10*math.cos(6*b)), .1+(.42+.06*math.cos(5*b))*math.sin(b) if math.sin(b) > 0 else .1+.22*math.sin(b)) for b in [2*math.pi*i/60 for i in range(60)]]
    losa([(x*a, z*a) for x, z in pts], 'papel', .06, padre=g)
    for sx in (-.4, .4): losa(rect(.014, 9, cx=sx*a, cz=4.6), 'gris', .014, padre=g, bisel=0)
    return g

def funde_todo(grupos):
    """Aplica los modificadores de una vez y une las piezas de cada bisagra: de miles de objetos a unos cientos."""
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); todo = [o for g in grupos for o in g.children_recursive if o.type in ('MESH', 'FONT')]
    for o in todo: o.select_set(True)
    bpy.context.view_layer.objects.active = todo[0]; bpy.ops.object.convert(target='MESH'); fuera = []
    def cierra(h):
        hijos = list(h.children); ms = [c for c in hijos if c.type == 'MESH' and not c.children]
        if len(ms) > 1:
            V, F, I, mt, sm = [], [], [], [], []
            for m in ms:
                me = m.data; n = len(V); X = m.matrix_parent_inverse @ m.matrix_basis; V += [X @ v.co for v in me.vertices]; idx = []
                for q in me.materials:
                    if q not in mt: mt.append(q)
                    idx.append(mt.index(q))
                for p in me.polygons: F.append([n+i for i in p.vertices]); I.append(idx[p.material_index] if idx else 0); sm.append(p.use_smooth)
                fuera.append(m)
            me = bpy.data.meshes.new('junta'); me.from_pydata(V, [], F); me.polygons.foreach_set('material_index', I); me.polygons.foreach_set('use_smooth', sm)
            for q in mt: me.materials.append(q)
            o = bpy.data.objects.new('junta', me); bpy.context.collection.objects.link(o); o.parent = h
        for c in hijos:
            if c.children: cierra(c)
    for g in grupos: cierra(g)
    bpy.data.batch_remove(fuera)

class Ciudad:
    def __init__(s):
        limpia(); sc = bpy.context.scene; nt = sc.world.node_tree; bg = nt.nodes['Background']; out = nt.nodes['World Output']
        # cielo: degradado para la cámara y una luz más pareja para todo lo demás
        tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); s.ramp = nt.nodes.new('ShaderNodeValToRGB'); s.cie = nt.nodes.new('ShaderNodeBackground'); lp = nt.nodes.new('ShaderNodeLightPath'); mx = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], s.ramp.inputs[0]); nt.links.new(s.ramp.outputs[0], s.cie.inputs[0]); nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); nt.links.new(bg.outputs[0], mx.inputs[1]); nt.links.new(s.cie.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0]); s.bg = bg; s.ramp.color_ramp.elements[1].position = .42
        me = bpy.data.meshes.new('suelo'); me.from_pydata([(X0, Y0, 0), (X1, Y0, 0), (X1, Y1, 0), (X0, Y1, 0)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
        for k, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[k].uv = c
        me.materials.append(mat_foto(plano())); o = bpy.data.objects.new('suelo', me); bpy.context.collection.objects.link(o)
        sun = bpy.data.lights.new('sol', 'SUN'); sun.angle = .05; s.sol = bpy.data.objects.new('sol', sun); bpy.context.collection.objects.link(s.sol)
        # monumentos: (grupo, pliegue, sitio, instante en que se levanta, cuánto tarda)
        s.mon = [(*M.torre_londres(), (2.85, 7.6, 0), 9.95, 1.15), (*M.puente(), (0, 12.6, 0), 10.75, 1.1), (*M.mercado(), (-2.0, 25.6, 0), 13.05, 1.0), (*M.san_pablo(), (2.45, 36.2, 0), 14.75, 1.2), (*M.tate(), (-2.3, 46.4, 0), 16.7, 1.1)]
        s.cas = []; r = random.Random(21); veto = [(-.2, 5.2, 4.2, 9.8), (-9, 9, 10.6, 20), (-5.4, 1.2, 21.6, 28.2), (-.2, 5.6, 32, 39), (.4, 3.9, 27.6, 33.5), (-6, 1.2, 43, 48.6)]; yy = 1.6
        while yy < 49.6:
            for lado in (-1, 1):
                for fila in range(3):
                    x = lado*(2.9+fila*1.95+r.uniform(-.25, .35)); y = yy+fila*.7+r.uniform(-.2, .2)
                    if any(a-.75 < x < b+.75 and c-.7 < y < d+.7 for a, b, c, d in veto): continue
                    if min(math.dist((x, y), p[:2]) for p in RUTA) < 1.9: continue
                    s.cas.append((x, y, r.uniform(1.15, 1.45), r.uniform(1.2, 2.1)+fila*.45, False))
            yy += 1.75
        for k in range(5):   # la calle del Soho
            for lado in (-1, 1): s.cas.append((lado*(1.95+.12*r.random()), SOHO+k*1.42+(.3 if lado > 0 else 0), 1.34, r.uniform(1.75, 2.25), True))
            if k < 4:
                for lado in (-1, 1): s.cas.append((lado*(3.75+.3*r.random()), SOHO+.5+k*1.7, 1.45, r.uniform(2.4, 3.0), False))
        casas = []
        for k, (x, y, w, h, ti) in enumerate(s.cas):
            g, p = M.casa(100+k, w, 1.25, h, ti); g.location = (x, y, 0); g.rotation_euler.z = 0 if not ti else math.radians(90 if x > 0 else -90)*(-1)
            t0 = np.interp(y-13.5, [q[1][1] for q in CAM[1:]], [q[0] for q in CAM[1:]])+r.uniform(0, .35)
            if ti: t0 = 18.0+(y-SOHO)*.11+(.1 if x > 0 else 0)
            casas.append((g, p, (x, y, 0), float(t0), .75))
        for k in range(26):
            x = r.choice((-1, 1))*r.uniform(1.9, 2.5); y = r.uniform(0, 49)
            if any(a-.4 < x < b+.4 and c-.4 < y < d+.4 for a, b, c, d in veto) or min(math.dist((x, y), p[:2]) for p in RUTA) < 1.2: continue
            g, p = M.arbol(k); g.scale = (r.uniform(.8, 1.15),)*3; casas.append((g, p, (x, y, 0), float(np.interp(y-8, [q[1][1] for q in CAM[1:]], [q[0] for q in CAM[1:]])), .5))
        g, p = M.cabina(); casas.append((g, p, (1.02, SOHO+1.2, 0), 18.6, .5)); s.todo = s.mon+casas
        for g, p, l, *_ in s.todo: g.location = l
        s.bus = M.autobus(); s.bus.scale = (.92,)*3
        funde_todo([q[0] for q in s.todo]+[s.bus])
        s.cinta = Cinta(RUTA, .62, 'menta', 300); s.Yd = [(s.cinta.en(d)[0].y, d) for d in np.linspace(0, s.cinta.L, 400)]
        # la organizadora y sus amigos, de espaldas y de frente
        A = dict(abrigo='mostaza', bufanda='menta'); B = [dict(abrigo='coral', piel='pielB', pelo='#2B1A12', bufanda='papel', peinado='rizo', pantalon='tinta'), dict(abrigo='verde', piel='pielC', pelo='#7A3E1D', bufanda='mostaza', peinado='corto', barba=True, pantalon='#3B3A55'), dict(abrigo='#8E6BA8', piel='pielD', pelo='#C9822F', bufanda='coral', peinado='melena')]
        s.esp = [Muneco(espalda=True, cascos=True, **A)]+[Muneco(espalda=True, **{k: v for k, v in b.items() if k != 'barba'}) for b in B]
        s.fre = [Muneco(cascos=True, gafas=True, **A)]+[Muneco(**b) for b in B]
        for m in s.esp+s.fre: m.r.scale = (.44,)*3
        s.preg = bocadillo('¿Y ahora qué?', .42, 'papel', 'tinta', -1); s.preg.rotation_euler.z = math.pi
        s.far = []
        for k in range(5):
            y = SOHO+k*1.45; n = 6; w = vacio('hilo'); pts = [(-1.5+3.0*i/12, 2.55-.42*(1-((i-6)/6)**2)) for i in range(13)]; losa(pts+[(x, z+.02) for x, z in pts[::-1]], 'tinta', .02, 'tinta', padre=w, bisel=0); w.location.y = y
            for i in range(4): x = -1.1+.73*i; f = M.farol(('coral', 'mostaza')[(i+k) % 2], .17); f.parent = w; f.location = (x, 0, 2.55-.42*(1-(x/1.5)**2)-.27)
            s.far.append(w)
        s.lam = [area((0, SOHO+.7+2.6*k, 2.35), (0, SOHO+.7+2.6*k, 0), 0, 1.4, (1, .62, .34)) for k in range(3)]; s.cara = area((1.6, SOHO+11.1, 3.2), (0, SOHO+5.1, 1), 0, 2.2, (1, .80, .60)); s.contra = area((-2, SOHO-.9, 5), (0, SOHO+5.1, 1), 0, 2, (.45, .95, .9))
        s.solp = vacio('solp'); q = [(1.0*(1 if i % 2 == 0 else .80)*math.cos(math.pi*i/18), 1.0*(1 if i % 2 == 0 else .80)*math.sin(math.pi*i/18)) for i in range(36)]; losa(q, 'mostaza', .06, padre=s.solp); losa(disco(.62, 40), '#FFD766', .06, padre=s.solp, y=-.09); losa(rect(.02, 12, cz=6.9), 'gris', .02, padre=s.solp, bisel=0)
        s.luna = vacio('luna'); a = [(math.cos(math.radians(x)), math.sin(math.radians(x))) for x in range(50, 311, 10)]; b = [(.42+.80*math.cos(math.radians(x)), .80*math.sin(math.radians(x))) for x in range(287, 72, -10)]; losa(a+b, mat_luz('luna', '#FFF3CF', '#FFF6DE'), .08, padre=s.luna); losa(rect(.02, 12, cz=7), 'gris', .02, padre=s.luna, bisel=0)
        s.est = []; r = random.Random(3)
        for k in range(16): g = vacio('estrella'); losa([((.13 if i % 2 == 0 else .055)*math.sin(math.pi*i/5), (.13 if i % 2 == 0 else .055)*math.cos(math.pi*i/5)) for i in range(10)], mat_luz('luna', '#FFF3CF', '#FFF6DE'), .03, padre=g); losa(rect(.01, 9, cz=4.6), 'gris', .01, padre=g, bisel=0); g['p'] = (r.uniform(-5.5, 5.5), r.uniform(-3, 3), r.uniform(6.5, 10.5)); s.est.append(g)
        s.nub = [(nube(k), x, y, z) for k, (x, y, z) in enumerate(((-3.4, 15, 6.4), (3.6, 17, 7.6), (-1.6, 22, 8.6), (4.6, 24, 6.2), (-5.4, 25, 7.4)))]
        for g in [s.solp, s.luna]+s.est+[q[0] for q in s.nub]:   # cuelgan de hilos: que no manchen el horizonte con su sombra
            for o in g.children_recursive: o.visible_shadow = False
        s.sky = []   # recortes lejanos
        for k, (dy, hh, c) in enumerate(((27, 3.1, '#BFD9CF'), (33, 4.6, '#CFE3DA'))):
            r = random.Random(40+k); x = -16; q = [(-16, 0)]
            while x < 16: w = r.uniform(.8, 2.0); h = hh*r.uniform(.55, 1); q += [(x, h), (x+w*.5, h+(.7 if r.random() < .4 else 0)), (x+w, h)]; x += w
            m = bpy.data.materials.new(f'sky{k}'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 1; o = losa(q+[(x, 0)], m, .05, m if False else 'papel', nombre='sky', bisel=0); s.sky.append((o, dy, m))
        s.cam = camara(28, 1.6); s.enc = vacio('enc'); s.cam.data.dof.focus_object = s.enc
    def dis(s, y): return float(np.interp(y, [a for a, _ in s.Yd], [b for _, b in s.Yd]))
    def pose(s, t):
        td = math.floor(t*15+1e-6)/15; paso = int(td*15); noche = t >= NOCHE; sube = tramo(t, SUBE, FIN)
        # luz y cielo
        ho, ce = color_t(CIELO, t, 1), color_t(CIELO, t, 2); e = s.ramp.color_ramp.elements; e[0].color = (*ho, 1); e[1].color = (*ce, 1); f = color_t(CIELO, t, 7); s.bg.inputs[0].default_value = (*[mezcla(a, b, .55)*.6+.4*max(ho) for a, b in zip(ho, ce)], 1) if t < 19 else (*[mezcla(a, b, .3) for a, b in zip(ho, ce)], 1); s.bg.inputs[1].default_value = (1+.8*suave(sube))*f if t < 19 else (1+.7*suave(sube))*f*mezcla(1, 3.2, tramo(t, 19, 20.4))
        s.sol.data.color = color_t(CIELO, t, 3); s.sol.data.energy = color_t(CIELO, t, 4)+1.0*suave(sube); el, az = color_t(CIELO, t, 5), color_t(CIELO, t, 6)
        if noche: az += 180
        s.sol.rotation_euler = (math.radians(90-el), 0, math.radians(az))
        luz = suave(tramo(t, 18.5, 20.1))*(1-.85*suave(tramo(t, SUBE+.2, FIN)))
        for i in range(3): encender(f'ventana{i}', 1.25*tramo(luz, .22*i, .22*i+.45))
        encender('lucernario', .9*luz); encender('faro', 1.2*luz); encender('luna', .9*luz)
        for c in ('coral', 'mostaza'): encender(f'farol-{c}', 1.15*suave(tramo(t, 18.9, 19.6))*(1-sube))
        for k, l in enumerate(s.lam): l.data.energy = (30 if noche else 40)*suave(tramo(t, 18.9+.15*k, 19.8+.15*k))*(1-sube)
        s.cara.data.energy = 115*noche*(1-.6*sube); s.contra.data.energy = 200*noche*(1-sube)
        # cámara
        if not noche:
            v = curva(CAM, t); cp, tg = Vector(v[:3]), Vector(v[3:]); s.cam.data.lens = 24; s.enc.location = tg if t > 9.8 else (0, 0, 0)
        else:
            u = suave(tramo(t, NOCHE, SUBE)); cp = Vector((mezcla(.55, .1, u), SOHO+mezcla(7.7, 11.2, u), mezcla(1.2, 1.5, u))); tg = Vector((0, SOHO+4.6, mezcla(1.42, 1.95, u))); q = suave(sube); cp = cp.lerp(Vector((0, SOHO+12.6, 17)), q*q*.5+q*.5); tg = tg.lerp(Vector((0, SOHO+2.6, 0)), q); s.cam.data.lens = 32; s.enc.location = (0, SOHO+5.5, 1)
        s.cam.location = cp; apunta(s.cam, tg)
        # edificios: se levantan a su hora; al final se vuelven a tumbar
        for n, (g, p, l, t0, dur) in enumerate(s.todo):
            y = l[1]; ver = (cp.y-(11 if n == 1 else 4.5) < y < cp.y+27) if not noche else (y > SOHO-1.9 or n < 5)
            if n < 5:
                loc, gi, es = l, (-12, 0, 12, -14, 12)[n], 1
                if noche: loc, gi, es = [((0, 0, -50), 0, 1), ((3.4, SOHO-11.4, 1.0), 90, 1.25), ((0, 0, -50), 0, 1), ((1.35, SOHO-5.3, .55), 180, 1.12), ((-2.6, SOHO-6.7, .3), 180, 1.0)][n]; ver = loc[2] > -40
                g.location = loc; g.rotation_euler.z = math.radians(gi); g.scale = (es,)*3
            if g.get('v') is None or g['v'] != ver:
                g['v'] = ver
                for o in g.children_recursive: o.hide_render = not ver
            if not ver: continue
            if n >= 5 and sube > 0: g.location.z = .005*(n % 11)
            x = tramo(td, t0, t0+dur)
            if sube > 0: x = 1-tramo(td, SUBE+.05+(.028*max(0, SOHO+7-y) if n >= 5 else (0, .30, 0, .22, .16)[n]), SUBE+.55+(.028*max(0, SOHO+7-y) if n >= 5 else (0, .30, 0, .22, .16)[n]))
            if g.get('x') != x or p.sube: p.abre(x); g['x'] = x
        for k, w in enumerate(s.far):
            vis = 18.6+.12*k < t < SUBE+.25
            for o in w.children_recursive: o.hide_render = not vis
            w.location.z = 1.6*(1-rebota(tramo(td, 18.6+.12*k, 19.0+.12*k)))+(1.15 if noche and k >= 3 else 0); w.rotation_euler.x = math.radians(4*math.sin(td*2.1+k))
        # la cinta va por delante y los lleva
        y = float(curva(PASO, t)[0]) if not noche else SOHO+mezcla(4.3, 5.45, tramo(t, NOCHE, SUBE)); d = s.dis(y); d1 = min(s.cinta.L-.1, d+mezcla(1.2, 4.2, tramo(t, 9.5, 10.6))); d0 = max(0, d-9)
        if noche: d0, d1 = s.dis(SOHO-1.9), s.dis(SOHO+9.7)
        s.cinta.dibuja(d0, d1, onda=.03, fase=-t*6, afila=(0, 1.2))
        if not noche:   # la punta se riza hacia arriba
            me = s.cinta.o.data
            for i in range(s.cinta.n+1):
                k = max(0, 1-(d1-(d0+(d1-d0)*i/s.cinta.n))/1.5)
                for j in (0, 1): me.vertices[2*i+j].co.z += .75*k*k
            me.update()
        # muñecos
        dt = td; yd = float(curva(PASO, td)[0])
        for k, m in enumerate(s.esp):
            vis = not noche
            if m.r.get('v') != vis:
                m.r['v'] = vis
                for o in m.r.children_recursive: o.hide_render = not vis
            if vis: dd = s.dis(yd)+(0, 1.15, 1.75, 2.45)[k]; q, tn = s.cinta.en(dd); lat = (0, -.42, .40, -.12)[k]; m.r.location = (q.x+lat*tn.y, q.y-lat*tn.x, .07); m.r.rotation_euler.z = math.atan2(-tn.x, tn.y); m.anda(dt+.13*k, (4, 4.3, 4.1, 4.4)[k], 28); m.r.rotation_euler.x = -math.radians(88)*(1-rebota(tramo(td, 9.62+.07*k, 9.98+.07*k), 1.4))
        for k, m in enumerate(s.fre):
            if m.r.get('v') != noche:
                m.r['v'] = noche
                for o in m.r.children_recursive: o.hide_render = not noche
                if noche: m.cara('cerrados', 'sonrisa') if k == 0 else m.cara('abiertos', 'recta')
            if not noche: continue
            yy = SOHO+(mezcla(4.3, 5.7, tramo(td, NOCHE, SUBE)) if k == 0 else mezcla(3.1, 3.45, tramo(td, NOCHE, NOCHE+.9))); m.r.location = ((0, -.95, .66, -.40)[k], yy-(.0, 0, .12, .75)[k], .07); m.r.rotation_euler = (0, 0, math.pi)
            if k == 0: m.anda(td, 2.0, 24); m.cabeza.rotation_euler.y = math.radians(5*math.sin(td*math.pi*2)); m.cara('cerrados', 'sonrisa' if td < 22.6 else 'risa')
            elif td < NOCHE+.9: m.anda(td+.2*k, 2.4, 22)
            else:   # se paran y se encogen de hombros
                e = rebota(tramo(td, 21.15+.12*k, 21.5+.12*k)); z = math.sin(td*3+k); m.anda(0, 0, 0, False); m.cuerpo.location.z = .05*e*abs(z); m.brazo(0, 34*e+3*z, 74*e); m.brazo(1, -34*e+3*z, -74*e); m.cabeza.rotation_euler.y = math.radians(8*e*(1 if k % 2 else -1)); m.cara('abiertos' if (paso+k*7) % 41 > 1 else 'cerrados', 'recta' if td < 21.3 else 'o' if td < 22.9 else 'sonrisa')
            if sube > 0: c = rebota(tramo(td, SUBE+.15+.07*k, SUBE+.55+.07*k), 1); m.r.rotation_euler = (math.radians(88)*c, 0, math.pi); m.r.location.z = .07+.03*k
        b = rebota(tramo(td, 21.2, 21.55), 2.2)*(1-tramo(td, 23.8, 24.0)); s.preg.location = (.42, SOHO+3.35, 1.52); s.preg.scale = (max(.001, b),)*3; s.preg.rotation_euler.y = math.radians(3)+tembleque(5, paso)
        for o in s.preg.children_recursive: o.hide_render = b < .01
        # autobús, sol, luna y nubes colgados de sus hilos
        yb = mezcla(21.5, 7.5, tramo(t, 11.5, 13.7)); vb = 11.3 < t < 13.75; s.bus.location = (.62, yb, .02+.02*(paso % 2)); s.bus.hide_render = not vb
        for o in s.bus.children_recursive: o.hide_render = not vb
        dy = 1 if not noche else -1; u = tramo(t, 9.4, 19.2); sx = mezcla(-4.2, 4.0, u); sz = mezcla(4.2, 8.2, math.sin(math.pi*min(1, u*1.02))); dia = t < 19.6
        s.solp.location = (cp.x+sx+(tg.x-cp.x)*1.8, cp.y+22, sz+.8); s.solp.rotation_euler.y = math.radians(4*math.sin(td*1.7)); s.solp.scale = (1.25,)*3
        for o in s.solp.children_recursive: o.hide_render = not dia
        L = rebota(tramo(td, 19.3, 20.0), 1.2) if not noche else 1; s.luna.location = (cp.x+(2.2 if not noche else 2.3), cp.y+20*dy, mezcla(14, 8.2, L)); s.luna.rotation_euler = (0, math.radians(5*math.sin(td*1.4)), 0 if not noche else math.pi)
        for o in s.luna.children_recursive: o.hide_render = t < 19.2
        for g in s.est:
            p = g['p']; g.location = (cp.x+p[0], cp.y+(18+p[1])*dy, p[2]+(6*(1-rebota(tramo(td, 19.5+abs(p[0])*.1, 20.2+abs(p[0])*.1), 1)) if not noche else 0)); g.rotation_euler.y = math.radians(8*math.sin(td*2+p[0]))
            for o in g.children: o.hide_render = t < 19.4 or sube > .3
        for k, (g, x, y, z) in enumerate(s.nub):
            g.location = (cp.x+x+.25*(t-14)*(1 if k % 2 else -1), cp.y+y*dy, z); g.rotation_euler.y = math.radians(2.5*math.sin(td*1.3+k))
            for o in g.children: o.hide_render = noche or t > 20
        for o, dy2, m in s.sky:
            o.location = (0, cp.y+dy2 if not noche else SOHO-17-(dy2-27)*.6, -.05 if not noche else .8); c = [mezcla(a, b, .42 if dy2 < 30 else .2)*(.86 if dy2 < 30 else .95) for a, b in zip(ho, ce)]; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = .55; o.hide_render = sube > .3
