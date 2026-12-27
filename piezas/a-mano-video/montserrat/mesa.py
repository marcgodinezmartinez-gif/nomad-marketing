# La mesa de Montserrat: un mapa de papel, piedras de río, papel azul y lana. Blender (bpy), sin ventana.
#   PY=/opt/v01/.venv/bin/python
#   $PY mesa.py sim                                 deja caer las piedras y guarda dónde acaban (baja/piedras.json)
#   $PY mesa.py foto '<estado en json>' salida.png [--alto N] [--spp N]
import bpy, sys, os, math, json, random
from mathutils import Vector, Matrix, Quaternion, noise
AQ = os.path.dirname(os.path.abspath(__file__)); B = AQ + '/baja/'
FU = os.environ.get('FUENTES', '/home/user/NOMAD/mobile/node_modules/@expo-google-fonts')
LA0, LO0 = 41.593, 1.837; N, O, S, E = 42.35, .75, 40.55, 3.15        # Montserrat es el 0,0 · la hoja, como en bajar.py
K = 637.8137 * math.cos(math.radians(LA0)); me = lambda la: math.asinh(math.tan(math.radians(la)))
xy = lambda la, lo: (K * math.radians(lo - LO0), K * (me(la) - me(LA0)))   # 1 = 10 km
(X0, Y0), (X1, Y1) = xy(S, O), xy(N, E)

def nodos(n, **k):
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    for q, v in k.items(): b.inputs[q].default_value = v
    return m, t, b
def imagen(t, f, datos=False):
    i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(f, check_existing=True); i.interpolation = 'Cubic'
    if datos: i.image.colorspace_settings.name = 'Non-Color'
    return i
def grano(t, b, esc, fuerza, det=4, coord='Object'):
    c = t.nodes.new('ShaderNodeTexCoord'); r = t.nodes.new('ShaderNodeTexNoise'); r.inputs['Scale'].default_value = esc; r.inputs['Detail'].default_value = det
    u = t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = fuerza; u.inputs['Distance'].default_value = .02
    t.links.new(c.outputs[coord], r.inputs['Vector']); t.links.new(r.outputs['Fac'], u.inputs['Height']); t.links.new(u.outputs[0], b.inputs['Normal']); return u, r
def pon(o): bpy.context.scene.collection.objects.link(o); return o
def malla(n, v, f, m, suave=True):
    q = bpy.data.meshes.new(n); q.from_pydata(v, [], f); q.materials.append(m)
    if suave: q.shade_smooth()
    return pon(bpy.data.objects.new(n, q))

# ---------------------------------------------------------------- la hoja: doblada como sale de la guantera
PX, PY = 3.35, 4.9
def alto(x, y):
    def doblez(u, p): f = (u / p) % 2; f = f if f < 1 else 2 - f; return .5 - .5 * math.cos(math.pi * f) if .12 < f < .88 else (f * .30 if f < .5 else 1 - (1 - f) * .30)
    return .085 * doblez(x - .9, PX) + .05 * doblez(y + 1.7, PY) + .035 * noise.noise(Vector((x * .35, y * .35, 3))) + .05
def hoja(n=260):
    m, t, b = nodos('mapa', Roughness=.62); i = imagen(t, B + 'mapa.png'); g = t.nodes.new('ShaderNodeNewGeometry'); s = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Position'], s.inputs[0])
    # la tinta se gasta en los dobleces
    def linea(eje, p, o):
        a = t.nodes.new('ShaderNodeMath'); a.operation = 'ADD'; a.inputs[1].default_value = o; t.links.new(s.outputs[eje], a.inputs[0])
        d = t.nodes.new('ShaderNodeMath'); d.operation = 'PINGPONG'; d.inputs[1].default_value = p / 2; t.links.new(a.outputs[0], d.inputs[0])
        r = t.nodes.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .0; r.inputs['From Max'].default_value = .035; r.inputs['To Min'].default_value = 1; r.inputs['To Max'].default_value = 0; t.links.new(d.outputs[0], r.inputs[0]); return r.outputs[0]
    mx = t.nodes.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'; t.links.new(linea('X', PX, -.9), mx.inputs[0]); t.links.new(linea('Y', PY, 1.7), mx.inputs[1])
    r = t.nodes.new('ShaderNodeTexNoise'); r.inputs['Scale'].default_value = 5; r.inputs['Detail'].default_value = 8; t.links.new(g.outputs['Position'], r.inputs['Vector'])
    ra = t.nodes.new('ShaderNodeMapRange'); ra.inputs['From Min'].default_value = .42; ra.inputs['From Max'].default_value = .66; ra.inputs['To Max'].default_value = .75; t.links.new(r.outputs['Fac'], ra.inputs[0])
    mu = t.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; t.links.new(mx.outputs[0], mu.inputs[0]); t.links.new(ra.outputs[0], mu.inputs[1])
    c = t.nodes.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.inputs[7].default_value = (.86, .83, .76, 1); t.links.new(mu.outputs[0], c.inputs[0])
    hs = t.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = .86; hs.inputs['Value'].default_value = .92; t.links.new(i.outputs[0], hs.inputs['Color']); t.links.new(hs.outputs[0], c.inputs[6])
    ca = t.nodes.new('ShaderNodeMix'); ca.data_type = 'RGBA'; ca.blend_type = 'MULTIPLY'; ca.inputs[0].default_value = 1; ca.inputs[7].default_value = (1, .965, .89, 1); t.links.new(c.outputs[2], ca.inputs[6]); t.links.new(ca.outputs[2], b.inputs['Base Color'])
    grano(t, b, 60, .12, 6)
    V, F = [], []
    for j in range(n + 1):
        for k in range(n + 1): x, y = X0 + (X1 - X0) * k / n, Y0 + (Y1 - Y0) * j / n; V.append((x, y, alto(x, y)))
    F = [(j * (n + 1) + k, j * (n + 1) + k + 1, (j + 1) * (n + 1) + k + 1, (j + 1) * (n + 1) + k) for j in range(n) for k in range(n)]
    o = malla('hoja', V, F, m); uv = o.data.uv_layers.new(name='uv')
    for l in o.data.loops: uv.data[l.index].uv = ((V[l.vertex_index][0] - X0) / (X1 - X0), (V[l.vertex_index][1] - Y0) / (Y1 - Y0))
    return o
def mesa():
    m, t, b = nodos('madera'); b.inputs['Specular IOR Level'].default_value = .18; c = t.nodes.new('ShaderNodeTexCoord'); p = t.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value = (.055, .055, 1); p.inputs['Rotation'].default_value = (0, 0, .5); t.links.new(c.outputs['Object'], p.inputs[0])
    for f, e, d in (('diff', 'Base Color', False), ('rough', 'Roughness', True)): i = imagen(t, B + f'wood_table/{f}.jpg', d); t.links.new(p.outputs[0], i.inputs[0]); t.links.new(i.outputs[0], b.inputs[e])
    i = imagen(t, B + 'wood_table/nor.jpg', True); t.links.new(p.outputs[0], i.inputs[0]); nm = t.nodes.new('ShaderNodeNormalMap'); t.links.new(i.outputs[0], nm.inputs['Color']); t.links.new(nm.outputs[0], b.inputs['Normal'])
    return malla('mesa', [(-40, -40, 0), (40, -40, 0), (40, 40, 0), (-40, 40, 0)], [(0, 1, 2, 3)], m, False)

# ---------------------------------------------------------------- las piedras: escaneadas (Poly Haven, CC0) y rodadas
def tipos():
    f = B + 'piedras.blend'
    if os.path.exists(f):
        with bpy.data.libraries.load(f) as (de, a): a.objects = sorted(n for n in de.objects if n.startswith('tipo'))
        return a.objects
    T = []
    for n in ('namaqualand_stones_01', 'namaqualand_rocks_01'):
        antes = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{B}{n}/{n}.gltf')
        for o in sorted(set(bpy.data.objects) - antes, key=lambda o: o.name):
            if o.type != 'MESH': continue
            o.data.transform(o.matrix_world); o.parent = None; o.matrix_world = Matrix(); d = o.data
            for q, k in (('WELD', {'merge_threshold': .00004}), ('DECIMATE', {'ratio': min(1, 9000 / len(d.polygons))}), ('SMOOTH', {'factor': .5, 'iterations': 45})):
                a = o.modifiers.new(q, q); [setattr(a, w, v) for w, v in k.items()]
            dg = bpy.context.evaluated_depsgraph_get(); d = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
            v = [w.co for w in d.vertices]; c = Vector([(min(w[k] for w in v) + max(w[k] for w in v)) / 2 for k in range(3)]); D = [max(w[k] for w in v) - min(w[k] for w in v) for k in range(3)]; M = max(D)
            # un canto de río es más redondo que la piedra del campo: se le quita largo
            d.transform(Matrix.Diagonal([(.62 + .38 * M / q) / M for q in D] + [1]) @ Matrix.Translation(-c)); d.shade_smooth()
            for m in d.materials:
                if m.get('hecho'): continue
                m['hecho'] = 1; t = m.node_tree; b = next(q for q in t.nodes if q.type == 'BSDF_PRINCIPLED'); L = b.inputs['Base Color'].links[0]; s = L.from_socket; oi = t.nodes.new('ShaderNodeObjectInfo'); h = t.nodes.new('ShaderNodeHueSaturation')
                h.inputs['Saturation'].default_value = .62; r = t.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = .85; r.inputs['To Max'].default_value = 2.1; t.links.new(oi.outputs['Random'], r.inputs[0]); t.links.new(r.outputs[0], h.inputs['Value']); t.links.new(s, h.inputs['Color'])
                g = t.nodes.new('ShaderNodeGamma'); g.inputs[1].default_value = .8; t.links.new(h.outputs[0], g.inputs[0]); t.links.new(g.outputs[0], b.inputs['Base Color'])
                for l in list(b.inputs['Roughness'].links): t.links.remove(l)
                b.inputs['Roughness'].default_value = .52
            T.append(d)
    c = bpy.data.collections.new('tipos'); R = []
    for k, d in enumerate(T): o = bpy.data.objects.new(f'tipo{k}', d); c.objects.link(o); R.append(o)
    bpy.data.libraries.write(f, set(R), path_remap='ABSOLUTE'); return R
NP = 190; MENGUA = .74                                                  # el río las gasta: llegan más pequeñas
def piedras(n=NP):
    R = random.Random(7); T = tipos(); L = []
    for k in range(n):
        d = T[k % len(T)].data; g = R.choice((.3, .36, .4, .46, .5, .56, .62, .84)) * R.uniform(.9, 1.1); o = pon(bpy.data.objects.new(f'p{k:03d}', d)); o.scale = (g, g * R.uniform(.82, 1), g * R.uniform(.62, .82)); L.append(o)
    return L
CA = (4.15, -5.15)                                                       # el centro de las montañas viejas, mar adentro de Barcelona
def sencillas(L):
    import bmesh                                                         # para la física basta el casco de cada piedra
    for t in {o.data for o in L}:
        b = bmesh.new(); P = [v.co for v in t.vertices][::23]; [b.verts.new(p) for p in P]; r = bmesh.ops.convex_hull(b, input=b.verts); bmesh.ops.delete(b, geom=[v for v in b.verts if not v.link_faces], context='VERTS'); bmesh.ops.dissolve_limit(b, angle_limit=.12, verts=b.verts, edges=b.edges); q = bpy.data.meshes.new('casco'); b.to_mesh(q)
        for o in [o for o in L if o.data == t]: o.data = q
def simula():
    vacia(); h = hoja(90); L = piedras(); sencillas(L); s = bpy.context.scene; R = random.Random(3); bpy.ops.rigidbody.world_add(); w = s.rigidbody_world; w.collection = bpy.data.collections.new('rb'); w.point_cache.frame_end = 400; w.substeps_per_frame = 10; w.solver_iterations = 20; s.gravity = (0, 0, -22); s.frame_end = 400
    def rb(o, t, f): w.collection.objects.link(o); o.rigid_body.type = t; o.rigid_body.collision_shape = f; o.rigid_body.friction = 1.6; o.rigid_body.restitution = .02; o.rigid_body.collision_margin = .004; o.rigid_body.use_margin = True
    rb(h, 'PASSIVE', 'MESH'); sal = {}
    for q in L: rb(q, 'ACTIVE', 'CONVEX_HULL'); q.rigid_body.linear_damping = .5; q.rigid_body.angular_damping = .97; q.rotation_mode = 'QUATERNION'
    m = bpy.data.materials.new('x')
    def cerco(cx, cy, ang, a, b):                                          # un cerco que las junta y luego se quita: el montón se asienta solo
        n = 40; V = [(cx + r * a * math.cos(t) * math.cos(ang) - r * b * math.sin(t) * math.sin(ang), cy + r * a * math.cos(t) * math.sin(ang) + r * b * math.sin(t) * math.cos(ang), z) for z, r in ((-.2, 1), (12, 1.25)) for t in [6.2832 * i / n for i in range(n)]]
        o = malla('cerco', V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m); rb(o, 'PASSIVE', 'MESH'); o.rigid_body.friction = 0; o.rigid_body.kinematic = True; o.keyframe_insert('location', frame=95); o.location.z = -40; o.keyframe_insert('location', frame=96); return o
    orden = sorted(range(NP), key=lambda k: -L[k].scale[0] * R.uniform(.7, 1.3)); base = [o.scale.copy() for o in L]
    for n, k0, M in (('A', 1, (*CA, math.radians(33), 1.75, .98)), ('B', MENGUA, (.18, .02, math.radians(-26), 1.18, .72))):
        z = cerco(*M); cx, cy, ang, a, b = M
        for j, k in enumerate(orden):
            t, r = R.uniform(0, 6.28), .72 * math.sqrt(R.random()); x, y = a * r * math.cos(t), b * r * math.sin(t); f = 1 - .5 * j / NP
            L[k].scale = base[k] * k0; L[k].location = (cx + f * (x * math.cos(ang) - y * math.sin(ang)), cy + f * (x * math.sin(ang) + y * math.cos(ang)), .4 + j * .052 * k0); L[k].rotation_quaternion = Quaternion([R.gauss(0, 1) for _ in range(4)]).normalized()
        s.frame_set(1); bpy.context.view_layer.update()
        for f in range(1, 175): s.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get(); P = []
        for q in L: l, r, _ = q.evaluated_get(dg).matrix_world.decompose(); P.append([round(v, 4) for v in (*l, *r)])
        bpy.data.objects.remove(z); sal[n] = P; orden = sorted(range(NP), key=lambda k: -P[k][2])      # las de arriba salen antes y llegan abajo
        print(n, 'altura', max(p[2] for p in P), 'fuera', sum(1 for p in P if math.dist(p[:2], M[:2]) > M[3] * 1.7))
    sal['orden'] = sorted(range(NP), key=lambda k: -sal['A'][k][2]); 
    sal['fuera'] = [k for k in range(NP) if any(math.dist(sal[n][k][:2], q) > d or not -.1 < sal[n][k][2] < 4 for n, q, d in (('A', CA, 3.1), ('B', (.18, .02), 2.0)))]; print('quitadas', len(sal['fuera'])); json.dump(sal, open(B + 'piedras.json', 'w'))

# ---------------------------------------------------------------- papel azul, lana, etiquetas
CACHE = {}
def papel_azul(dx=0, dy=0, giro=0, sem=0):
    # el mar de entonces: llegaba hasta el Bages, y Montserrat estaba en la orilla
    m, t, b = nodos('azul', Roughness=.42); b.inputs['Base Color'].default_value = (.10, .42, .70, 1); u, r = grano(t, b, 70, .25, 5)
    tr = t.nodes.new('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value = (.22, .60, .85, 1); tp = t.nodes.new('ShaderNodeBsdfTransparent'); tp.inputs[0].default_value = (.55, .84, .97, 1); s1 = t.nodes.new('ShaderNodeMixShader'); s1.inputs[0].default_value = .3; s2 = t.nodes.new('ShaderNodeMixShader'); s2.inputs[0].default_value = .56
    t.links.new(b.outputs[0], s1.inputs[1]); t.links.new(tr.outputs[0], s1.inputs[2]); t.links.new(s1.outputs[0], s2.inputs[1]); t.links.new(tp.outputs[0], s2.inputs[2]); t.links.new(s2.outputs[0], t.nodes['Material Output'].inputs[0])
    n = 230; V, F = [], []; A, Z = -7.5, 8.2; R = random.Random(5); PL = [(R.uniform(0, 3.14), R.uniform(.9, 3.2), R.random(), R.uniform(.5, 1)) for _ in range(9)]
    def arruga(x, y):                                                      # estuvo arrugado y se alisó con la mano
        q = 0
        for k, (a, l, o, w) in enumerate(PL): u = ((x * math.cos(a) + y * math.sin(a) + .25 * noise.noise(Vector((x * .4, y * .4, k)))) / l + o) % 1; q += w * abs(u - .5) * l * max(0, noise.noise(Vector((x * .45, y * .45, 20 + k))) + .35)
        return q
    def orilla(x): return .02 + .52 * (x + .1) * .62 + .30 * noise.noise(Vector((x * .55, 1.3 + sem, 0))) + .13 * noise.noise(Vector((x * 1.7, 9.1, 0))) + (.42 * math.exp(-((x - .05) / .55) ** 2))
    if 'papel' in CACHE: V = CACHE['papel']
    for j in range(0 if V else n + 1):
        for k in range(n + 1):
            x = A + (Z - A) * k / n; v = j / n; y0 = orilla(x); y = y0 + (7.4 - y0) * v ** 1.25; q = arruga(x, y); c = .16 * math.exp(-(y - y0) / .22) * max(0, .35 + noise.noise(Vector((x * .8, 2, sem))))   # el borde se levanta un poco
            V.append((x, y, .05 + .085 * q + c))
    F = [(j * (n + 1) + k, j * (n + 1) + k + 1, (j + 1) * (n + 1) + k + 1, (j + 1) * (n + 1) + k) for j in range(n) for k in range(n)]
    CACHE['papel'] = V; c, s = math.cos(giro), math.sin(giro); W = [(x * c - y * s + dx, x * s + y * c + dy, z) for x, y, z in V]; W = [(x, y, z + alto(x, y) - .02) for x, y, z in W]; o = malla('mar', W, F, m); q = o.modifiers.new('g', 'SOLIDIFY'); q.thickness = .012; return o
RIO = [(3.0, -4.7), (2.75, -3.6), (1.85, -2.85), (1.5, -1.85), (.75, -1.15), (.12, -.1)]      # el del reel; los de RIOS son de la primera versión
RIOS = [[(3.6, -4.0), (3.35, -3.1), (2.35, -2.35), (1.75, -1.35), (.95, -.75), (.3, -.1)], [(2.7, -5.2), (1.9, -4.1), (1.2, -3.2), (.95, -2.0), (.35, -1.1), (.1, -.15)], [(5.0, -3.9), (4.7, -2.7), (3.6, -1.75), (2.7, -.75), (1.5, -.3), (.35, .05)]]
def spline(P, n=240):
    Q = [2 * Vector(P[0]) - Vector(P[1])] + [Vector(p) for p in P] + [2 * Vector(P[-1]) - Vector(P[-2])]; R = []
    for i in range(n):
        u = i / (n - 1) * (len(P) - 1); k = min(int(u), len(P) - 2); f = u - k; a, b, c, d = Q[k:k + 4]; R.append(.5 * ((2 * b) + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3))
    return R
def lana(P, hasta=1, sem=0, r=.034):
    m = bpy.data.materials.get('lana')
    if not m: m, t, b = nodos('lana', Roughness=.95); b.inputs['Base Color'].default_value = (.03, .16, .36, 1); b.inputs['Sheen Weight'].default_value = .6; grano(t, b, 45, .9, 8)
    C = spline(P); C = [p + Vector((.045 * noise.noise(Vector((i * .06, sem, 0))), .045 * noise.noise(Vector((i * .06, sem, 7))))) for i, p in enumerate(C)]; C = C[:max(3, int(len(C) * hasta))]
    for h in range(3):
        c = bpy.data.curves.new('lana', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r * .72; c.bevel_resolution = 3; c.materials.append(m); s = c.splines.new('POLY'); n = len(C) * 3; s.points.add(n - 1)
        for i in range(n):
            u = i / 3; k = min(int(u), len(C) - 2); p = C[k].lerp(C[k + 1], u - k); d = (C[k + 1] - C[k]).normalized(); a = i * .42 + h * 2.094; nn = Vector((-d.y, d.x))
            s.points[i].co = (p.x + nn.x * r * .62 * math.cos(a), p.y + nn.y * r * .62 * math.cos(a), alto(p.x, p.y) + r * 1.25 + r * .62 * math.sin(a), 1); s.points[i].radius = 1 + .12 * noise.noise(Vector((i * .15, h, sem)))
        pon(bpy.data.objects.new('lana', c))
def etiqueta(txt, x, y, z=None, giro=0, tam=.30, alza=.0):
    # una tira de papel cortada con tijera y escrita a máquina
    f = bpy.data.fonts.load(FU + '/instrument-serif/InstrumentSerif_400Regular.ttf', check_existing=True) if os.path.exists(FU + '/instrument-serif/InstrumentSerif_400Regular.ttf') else bpy.data.fonts.load(FU + '/instrument-serif/400Regular/InstrumentSerif_400Regular.ttf', check_existing=True)
    c = bpy.data.curves.new('t', 'FONT'); c.body = txt; c.font = f; c.size = tam; c.align_x = 'CENTER'; c.align_y = 'CENTER'; ti, _, _ = nodos('tinta', Roughness=.8); ti.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.02, .02, .025, 1); c.materials.append(ti); o = pon(bpy.data.objects.new('t', c)); bpy.context.view_layer.update(); D = o.dimensions.copy(); d = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); o = pon(bpy.data.objects.new('t', d)); w, h = D.x / 2 + tam * .42, tam * .60; d.materials.clear(); d.materials.append(ti)
    for v in d.vertices: v.co.z = alza * (v.co.x / w) ** 2 + .004
    R = random.Random(txt); pa, t, b = nodos('tira', Roughness=.8); b.inputs['Base Color'].default_value = (.84, .81, .74, 1); grano(t, b, 40, .3, 6); z = (alto(x, y) if z is None else z) + .05
    n = 14; V = []; j = [R.uniform(-.02, .02) for _ in range(4)]
    for i in range(n + 1):
        u = i / n * 2 - 1; q = alza * u * u
        V += [(u * w + j[0] * 1.5 * (i == 0), -h + j[0] * u + j[1], q), (u * w + j[2] * 1.5 * (i == n), h + j[2] * u + j[3], q)]
    p = malla('tira', V, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], pa); so = p.modifiers.new('g', 'SOLIDIFY'); so.thickness = .012
    p.location = (x, y, z); p.rotation_euler = (0, 0, giro); o.location = (x, y, z); o.rotation_euler = (0, 0, giro)
def alfiler(x, y, sube=0, col=(.62, .03, .02, 1), incl=(.18, -.1)):
    m, t, b = nodos('cabeza', Roughness=.18); b.inputs['Base Color'].default_value = col; b.inputs['Coat Weight'].default_value = .6; ac, _, _ = nodos('acero', Metallic=1, Roughness=.25); z = alto(x, y) + sube; p, q = Vector((x, y, z)), Vector((x + incl[0], y + incl[1], z + .78))
    c = bpy.data.curves.new('a', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .016; c.materials.append(ac); s = c.splines.new('POLY'); s.points.add(1); s.points[0].co = (*p, 1); s.points[1].co = (*q, 1); pon(bpy.data.objects.new('a', c))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.125, location=q, segments=32, ring_count=20); o = bpy.context.object; o.data.materials.append(m); o.data.shade_smooth()
def cinta(x, y, giro):
    m, t, b = nodos('cinta', Roughness=.45); b.inputs['Base Color'].default_value = (.80, .70, .47, 1); grano(t, b, 25, .5, 5); n = 16; V = []; R = random.Random(giro)
    for i in range(n + 1): u = -1.1 + 2.2 * i / n; dz = R.uniform(-.03, .03) if i in (0, n) else 0; V += [(u + dz, -.36, 0), (u - dz, .36, 0)]
    V = [(x + a * math.cos(giro) - c * math.sin(giro), y + a * math.sin(giro) + c * math.cos(giro)) for a, c, _ in V]; malla('cinta', [(a, c, (alto(a, c) if X0 < a < X1 and Y0 < c < Y1 else 0) + .02) for a, c in V], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], m)
def lapiz(x, y, giro, z=.16):
    def cil(r0, r1, a, b, m, n=6): V = [(a if i < n else b, (r0 if i < n else r1) * math.cos(6.2832 * i / n), (r0 if i < n else r1) * math.sin(6.2832 * i / n)) for i in range(2 * n)]; o = malla('l', V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, n > 8); o.location = (x, y, z); o.rotation_euler = (0, 0, giro); return o
    v, _, _ = nodos('laca', Roughness=.28); v.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.03, .11, .075, 1); w, t, b = nodos('madera-l', Roughness=.7); b.inputs['Base Color'].default_value = (.62, .42, .24, 1); grano(t, b, 12, .4); g, _, _ = nodos('mina', Roughness=.35); g.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.02, .02, .02, 1)
    cil(.15, .15, -4.4, 1.6, v); cil(.15, .045, 1.6, 2.15, w, 24); cil(.045, .008, 2.15, 2.33, g, 16)

# ---------------------------------------------------------------- la luz y la cámara
def vacia():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def luz(brillo=1, sombra=0):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; e = t.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(B + 'luz/' + os.environ.get('LUZ', 'small_empty_room_1') + '.hdr'); c = t.nodes.new('ShaderNodeTexCoord'); p = t.nodes.new('ShaderNodeMapping'); p.inputs['Rotation'].default_value = (0, 0, math.radians(float(os.environ.get('GIRA', 200))))
    t.links.new(c.outputs['Generated'], p.inputs[0]); t.links.new(p.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value = float(os.environ.get('HDR', .75)) * brillo
    d = bpy.data.lights.new('sol', 'SUN'); d.energy = float(os.environ.get('SOL', 3.4)) * brillo; d.angle = math.radians(1.6); d.color = (1, .87, .70); o = pon(bpy.data.objects.new('sol', d)); v = Vector((.95, -.38, -.72)).normalized(); o.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler()
    # el marco de la ventana y una rama: su sombra cruza el mapa
    m, _, _ = nodos('marco'); X = Vector((0, 0, 1)).cross(v).normalized(); Y = v.cross(X); C = Vector((2.2 + sombra, -2.0, 0)) - v * 16; pu = lambda a, c: C + X * a + Y * c
    for a0, c0, a1, c1 in ((-6.9, -12, -6.3, 12), (5.6, -12, 6.3, 12), (-12, 4.3, 12, 4.75), (-40, -30, -14, 30)): malla('m', [pu(a0, c0), pu(a1, c0), pu(a1, c1), pu(a0, c1)], [(0, 1, 2, 3)], m, False)
    R = random.Random(int(os.environ.get('RAMA', 4))); n = 11; rama = [(-5.2 + 5.6 * i / n, 5.2 - .9 * i / n - .06 * i * i) for i in range(n)]
    for i, (a, c) in enumerate(rama):
        for l in (1, -1):
            if i % 5 == 3 and l > 0: continue
            g = -.25 - .02 * i + l * R.uniform(.7, 1.05); u = Vector((math.cos(g), math.sin(g))); w = Vector((-u.y, u.x)); q = R.uniform(1.0, 1.6); K = 9; P2 = [Vector((a, c)) + u * q * k / K + w * .24 * q * math.sin(math.pi * (k / K) ** .75) * e for e in (1, -1) for k in range(K + 1)]
            malla('h', [pu(*p) for p in P2], [list(range(K + 1)) + list(range(2 * K, K + 1, -1))], m, False)
        if i: p, q = rama[i - 1], (a, c); malla('t', [pu(p[0], p[1] - .03), pu(q[0], q[1] - .03), pu(q[0], q[1] + .03), pu(p[0], p[1] + .03)], [(0, 1, 2, 3)], m, False)
def camara(ojo, mira, lente=46, f=.0, foco=None, rueda=0):
    c = bpy.data.cameras.new('c'); c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.lens = lente; o = pon(bpy.data.objects.new('c', c)); o.location = ojo; d = Vector(mira) - Vector(ojo); o.rotation_euler = (d.to_track_quat('-Z', 'Y') @ Quaternion((0, 0, 1), rueda)).to_euler(); bpy.context.scene.camera = o
    if f: c.dof.use_dof = True; c.dof.focus_distance = (Vector(foco or mira) - Vector(ojo)).length; c.dof.aperture_fstop = f; c.dof.aperture_blades = 7
def rinde(sal, alto_px, spp):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = spp; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .03; s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'; s.render.use_persistent_data = True; s.cycles.max_bounces = 5; s.cycles.diffuse_bounces = 3; s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False
    s.render.resolution_y = alto_px; s.render.resolution_x = round(alto_px * 9 / 16); s.render.resolution_percentage = 100; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = float(os.environ.get('EXPO', 0)); s.render.filepath = sal; s.render.image_settings.file_format = 'PNG'; bpy.ops.render.render(write_still=True)
def movil(x, y, giro, pantalla, alza=0):
    # un móvil encima del mapa, con la guía que escribe la app (baja/movil-*.png)
    def redondo(w, h, r, n=14): return [(sx * (w / 2 - r) + r * math.cos(a0 + i / n * math.pi / 2), sy * (h / 2 - r) + r * math.sin(a0 + i / n * math.pi / 2)) for sx, sy, a0 in ((1, 1, 0), (-1, 1, math.pi / 2), (-1, -1, math.pi), (1, -1, 1.5 * math.pi)) for i in range(n + 1)]
    W, H, G = 1.80, 3.80, .20; z = alto(x, y) + .05 + alza; P = redondo(W, H, .29); n = len(P)
    m, t, b = nodos('cuerpo', Metallic=.9, Roughness=.32); b.inputs['Base Color'].default_value = (.045, .045, .05, 1); o = malla('cuerpo', [(a, c, 0) for a, c in P] + [(a, c, G) for a, c in P], [list(range(n))[::-1], list(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, False); q = o.modifiers.new('b', 'BEVEL'); q.width = .035; q.segments = 3; q.limit_method = 'ANGLE'
    m, t, b = nodos('pantalla', Roughness=.10); b.inputs['Base Color'].default_value = (0, 0, 0, 1); i = imagen(t, B + pantalla); t.links.new(i.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = float(os.environ.get('LUCE', 1.35)); w, h = W - .11, (W - .11) * 852 / 393; S = redondo(w, h, .235)
    s = malla('pantalla', [(a, c, G + .003) for a, c in S], [list(range(len(S)))], m, False); uv = s.data.uv_layers.new(name='uv')
    for l in s.data.loops: a, c = S[l.vertex_index]; uv.data[l.index].uv = (a / w + .5, c / h + .5)
    for k in (o, s): k.location = (x, y, z); k.rotation_euler = (0, 0, giro)
def pegado(nivel):
    # la arena y el barro que pegan las piedras: sube entre ellas y las deja a medio enterrar
    CACHE.setdefault('x', 1); m, t, b = nodos('barro', Roughness=.95); c = t.nodes.new('ShaderNodeTexCoord'); r = t.nodes.new('ShaderNodeTexNoise'); r.inputs['Scale'].default_value = 9; r.inputs['Detail'].default_value = 9; r.inputs['Roughness'].default_value = .75; q = t.nodes.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].position = .3; q.color_ramp.elements[0].color = (.20, .125, .08, 1); q.color_ramp.elements[1].position = .72; q.color_ramp.elements[1].color = (.52, .37, .26, 1)
    t.links.new(c.outputs['Object'], r.inputs[0]); t.links.new(r.outputs['Fac'], q.inputs[0]); t.links.new(q.outputs[0], b.inputs['Base Color']); u, g = grano(t, b, 26, 1, 10); u.inputs['Distance'].default_value = .06
    import numpy as np
    L = [p for k, p in enumerate(PIE['B']) if k not in PIE['fuera']]; n = 190; R0 = 2.3
    if 'barro' not in CACHE:
        X, Y = np.meshgrid(np.linspace(-R0, R0, n + 1) + .18, np.linspace(-R0, R0, n + 1)); h = np.zeros_like(X)
        for p in L: d = ((X - p[0]) ** 2 + (Y - p[1]) ** 2) / .075; h = np.maximum(h, np.where(d < 9, (p[2] + .10) * np.exp(-d * .55), 0))
        CACHE['barro'] = [(x, y, z, alto(x, y), noise.fractal(Vector((x * 4, y * 4, 2)), 1, 2, 5)) for x, y, z in zip(X.ravel().tolist(), Y.ravel().tolist(), h.ravel().tolist())]
    V = [(x, y, a - .06 + max(0, h * .97 * nivel + (.05 * q * nivel if h > .03 else 0))) for x, y, h, a, q in CACHE['barro']]
    F = [(j * (n + 1) + k, j * (n + 1) + k + 1, (j + 1) * (n + 1) + k + 1, (j + 1) * (n + 1) + k) for j in range(n) for k in range(n)]; malla('barro', V, F, m)
VISTAS = {'ancha': dict(yaw=26, pitch=56, d=17.5, mira=(2.05, -2.55, 0), lente=46, f=.26), 'mar': dict(yaw=34, pitch=44, d=10.5, mira=(4.0, -4.95, .45), lente=46, f=.24),
          'movil': dict(yaw=30, pitch=58, d=8.3, mira=(1.46, -2.92, .25), lente=50, f=.36),
          'cerca': dict(yaw=30, pitch=42, d=8.2, mira=(.15, -.1, .45), lente=50, f=.30), 'macro': dict(yaw=36, pitch=40, d=4.6, mira=(.25, -.15, .62), lente=50, f=.34), 'final': dict(yaw=14, pitch=62, d=18, mira=(1.08, -.55, 0), lente=46, f=.26)}
def entre(a, b, u): a, b = VISTAS[a], VISTAS[b]; return {k: [p + (q - p) * u for p, q in zip(a[k], b[k])] if k == 'mira' else a[k] + (b[k] - a[k]) * u for k in a}
def ojo(v): y, p, d = math.radians(v['yaw']), math.radians(v['pitch']), v['d']; m = Vector(v['mira']); return m + Vector((math.sin(y) * math.cos(p), -math.cos(y) * math.cos(p), math.sin(p))) * d
PIE = json.load(open(B + 'piedras.json')) if os.path.exists(B + 'piedras.json') else None
FIJO = {}
def monta(e):
    P = PIE
    if not FIJO: vacia(); mesa(); hoja(); luz(); cinta(X0 + .3, Y0 + .5, -.7); FIJO['L'] = piedras(); FIJO['t'] = [o.scale.copy() for o in FIJO['L']]; FIJO['n'] = {o.name for o in bpy.data.objects}
    for o in [o for o in bpy.data.objects if o.name not in FIJO['n'] and not o.name.startswith('tipo')]: d = o.data; bpy.data.objects.remove(o); d and d.users == 0 and bpy.data.batch_remove([d])
    L = FIJO['L']; q = e.get('piedras', 'A')
    for k, o in enumerate(L):
        p = (P[q][k] + [MENGUA if q == 'B' else 1]) if isinstance(q, str) else (q[k] if q else None)
        if k in P['fuera']: p = None
        o.hide_render = not p
        if not p: continue
        o.rotation_mode = 'QUATERNION'; o.location = p[:3]; o.rotation_quaternion = p[3:7]; o.scale = FIJO['t'][k] * p[7]
    if e.get('mar') is not None: papel_azul(*e['mar'])
    if e.get('barro'): pegado(e['barro'])
    for k, h in enumerate(e.get('rios', [])):
        if h > 0: lana(RIOS[k], h, k)
    if e.get('rio'): lana(RIO, e['rio'], 0, .062)
    if e.get('movil'): movil(*e['movil'])
    for a in e.get('etiquetas', []): etiqueta(*a[:3], giro=a[3], tam=a[4] if len(a) > 4 else .3, alza=.05)
    for a in e.get('alfileres', []): alfiler(*a)
    lapiz(6.9, -1.0, 1.25) if e.get('lapiz') else None
    v = VISTAS[e['vista']] if isinstance(e.get('vista', 'ancha'), str) else e['vista']; camara(ojo(v), v['mira'], v['lente'], e.get('f', v.get('f', .28)), rueda=e.get('rueda', 0))
if __name__ == '__main__':
    a = sys.argv[1:]; op = lambda n, d: a[a.index(n) + 1] if n in a else d
    if a[0] == 'sim': simula()
    else: monta(json.loads(a[1])); rinde(os.path.abspath(a[2]), int(op('--alto', 960)), int(op('--spp', 24)))
