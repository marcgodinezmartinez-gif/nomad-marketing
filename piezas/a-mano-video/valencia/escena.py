"""La mesa de Valencia: el callejero, cinco figuritas de madera con cascos y un móvil tumbado encima de la Lonja.
Usa la mesa, la luz y el móvil de ../montserrat/mesa.py.   $PY escena.py <segundo> salida.png [alto] [muestras]"""
import sys, os, math, random, json, time
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/../montserrat')
import bpy, mesa as M
from mathutils import Vector, Quaternion, Matrix, noise
import camara as C
HX, HY = 13.0, 14.0; M.X0, M.X1, M.Y0, M.Y1 = -HX, HX, -HY, HY         # 1 = 40 metros de calle y unos 4 cm de mesa
GIRO = C.GIRO
ZP = M.alto(0, 0) + .05 + .203                                         # la altura del cristal

# ---------------------------------------------------------------- las figuritas: madera torneada, pintura, y unos cascos
GENTE = [dict(c=(.018, .115, .100), h=1.10, r=.185), dict(c=(.62, .30, .035), h=1.00, r=.180, mochila=1), dict(c=(.46, .085, .035), h=1.14, r=.190), dict(c=(.70, .61, .46), h=.95, r=.175, gorro=1), dict(c=(.030, .070, .185), h=1.05, r=.185)]
def torno(perfil, m, n=40):
    V = [(r * math.cos(6.28319 * i / n), r * math.sin(6.28319 * i / n), z) for r, z in perfil for i in range(n)]; K = len(perfil)
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(K - 1) for i in range(n)] + [list(range(n))[::-1], [(K - 1) * n + i for i in range(n)]]; return M.malla('fig', V, F, m)
def madera(nom, esc=3.2):
    m, t, b = M.nodos(nom, Roughness=.52); c = t.nodes.new('ShaderNodeTexCoord'); p = t.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value = (esc * 7, esc * 7, esc * .55); t.links.new(c.outputs['Object'], p.inputs[0])
    r = t.nodes.new('ShaderNodeTexNoise'); r.inputs['Scale'].default_value = 1.6; r.inputs['Detail'].default_value = 7; r.inputs['Distortion'].default_value = 1.1; t.links.new(p.outputs[0], r.inputs['Vector']); q = t.nodes.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].position = .32; q.color_ramp.elements[0].color = (.42, .235, .115, 1); q.color_ramp.elements[1].position = .70; q.color_ramp.elements[1].color = (.70, .47, .27, 1); t.links.new(r.outputs['Fac'], q.inputs[0]); t.links.new(q.outputs[0], b.inputs['Base Color'])
    u = t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .16; u.inputs['Distance'].default_value = .02; t.links.new(r.outputs['Fac'], u.inputs['Height']); t.links.new(u.outputs[0], b.inputs['Normal']); return m
def pintura(nom, col, sem):
    # pintada a pincel: se nota la mano, y en los cantos ha saltado y asoma la madera
    m, t, b = M.nodos(nom, Roughness=.46); c = t.nodes.new('ShaderNodeTexCoord'); p = t.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value = (3, 3, 16); p.inputs['Location'].default_value = (sem, 0, 0); t.links.new(c.outputs['Object'], p.inputs[0]); r = t.nodes.new('ShaderNodeTexNoise'); r.inputs['Scale'].default_value = 3; r.inputs['Detail'].default_value = 6; t.links.new(p.outputs[0], r.inputs['Vector'])
    a = t.nodes.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.inputs[6].default_value = (*[v * .80 for v in col], 1); a.inputs[7].default_value = (*[min(1, v * 1.22 + .006) for v in col], 1); t.links.new(r.outputs['Fac'], a.inputs[0])
    g = t.nodes.new('ShaderNodeNewGeometry'); e = t.nodes.new('ShaderNodeTexNoise'); e.inputs['Scale'].default_value = 9; e.inputs['Detail'].default_value = 5; t.links.new(c.outputs['Object'], e.inputs['Vector']); s = t.nodes.new('ShaderNodeMath'); s.operation = 'ADD'; t.links.new(g.outputs['Pointiness'], s.inputs[0]); k = t.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = .11; t.links.new(e.outputs['Fac'], k.inputs[0]); t.links.new(k.outputs[0], s.inputs[1])
    z = t.nodes.new('ShaderNodeMapRange'); z.inputs['From Min'].default_value = .628; z.inputs['From Max'].default_value = .642; t.links.new(s.outputs[0], z.inputs[0]); w = t.nodes.new('ShaderNodeMix'); w.data_type = 'RGBA'; w.inputs[7].default_value = (.56, .36, .20, 1); t.links.new(z.outputs[0], w.inputs[0]); t.links.new(a.outputs[2], w.inputs[6]); t.links.new(w.outputs[2], b.inputs['Base Color'])
    u = t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .22; u.inputs['Distance'].default_value = .02; t.links.new(r.outputs['Fac'], u.inputs['Height']); t.links.new(u.outputs[0], b.inputs['Normal']); return m
FIG = {}
def figura(k):
    g = GENTE[k]; h, r = g['h'], g['r']; ma = madera(f'mad{k}'); pi = pintura(f'pin{k}', g['c'], k * 3.7); rc = .165; zc = h - rc; hombro = zc - .13
    cu = torno([(r * .90, 0), (r, .018), (r, .05), (r * .985, .16), (r * .93, hombro * .55), (r * .84, hombro * .82), (r * .70, hombro * .95), (r * .46, hombro + .035), (r * .40, hombro + .06)], pi)
    ca = torno([(rc * math.sin(math.pi * i / 22) + 1e-4, zc - rc * math.cos(math.pi * i / 22)) for i in range(23)], ma); L = [cu, ca]
    n, _, b = M.nodos(f'casco{k}', Roughness=.38); b.inputs['Base Color'].default_value = (.018, .018, .020, 1); al, _, ba = M.nodos(f'almo{k}', Roughness=.9); ba.inputs['Base Color'].default_value = (.05, .05, .055, 1)
    c = bpy.data.curves.new('dia', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .017; c.bevel_resolution = 4; c.materials.append(n); s = c.splines.new('POLY'); K = 24; s.points.add(K); R = rc + .026
    for i in range(K + 1): a = math.pi * i / K; s.points[i].co = (R * math.cos(a), 0, zc + R * math.sin(a), 1)
    L.append(M.pon(bpy.data.objects.new('dia', c)))
    for lado in (1, -1):                                                       # las almohadillas, a los dos lados de la cabeza
        for q0, q1, rr, mm in ((.0, .030, .078, al), (.030, .062, .070, n)):
            o = torno([(rr * .8, q0), (rr, q0 + .008), (rr, q1 - .010), (rr * .82, q1)], mm, 26); o.rotation_euler = (0, lado * math.pi / 2, 0); o.location = (lado * (rc - .012), 0, zc); L.append(o)
    if g.get('mochila'):
        q, t, b = M.nodos('moch', Roughness=.95); b.inputs['Base Color'].default_value = (.10, .055, .028, 1); M.grano(t, b, 40, .6, 6); bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -r - .035, hombro * .62)); o = bpy.context.object; o.scale = (.225, .13, .30); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(q); e = o.modifiers.new('b', 'BEVEL'); e.width = .045; e.segments = 5; o.data.shade_smooth(); L.append(o)
    if g.get('gorro'):
        q, t, b = M.nodos('paja', Roughness=.85); b.inputs['Base Color'].default_value = (.60, .42, .17, 1); M.grano(t, b, 55, .7, 5); z = zc + rc * .50; L.append(torno([(.27, z - .012), (.285, z), (.27, z + .012), (.152, z + .020), (.146, z + .085), (.128, z + .125), (.06, z + .142), (.001, z + .145)], q))
    p = M.pon(bpy.data.objects.new(f'gente{k}', None)); p.rotation_mode = 'QUATERNION'
    for o in L: o.parent = p
    return p

# ---------------------------------------------------------------- quién está dónde
sua, lin = C.sua, C.lin
#        dónde se para (alrededor del móvil) · cuándo echa a andar y cuánto tarda
SITIO = [(-.62, -2.30), (.56, -2.22), (-1.34, -1.30), (1.40, -1.18), (-.02, -2.62)]
SALE = [(-.55, -7.2), (.55, -7.0), (-1.05, -6.3), (1.10, -6.2), (.05, -8.0)]
RIT = [(0, 3.55), (.12, 3.45), (.05, 3.5), (.22, 3.55), (.28, 3.6)]
CAMINO = [((-1.35, -1.6), (-1.55, 1.2), (-1.25, 3.3)), ((1.75, -1.9), (2.05, 1.2), (1.50, 3.9)), ((-1.42, -.2), (-1.75, 2.6), (.05, 4.9)), ((1.95, -.3), (2.25, 2.0), (2.45, 4.6)), ((1.35, -2.75), (1.75, -.9), (1.85, 1.35))]      # se van rodeando el móvil, unos por cada lado
RIT2 = [(.10, 3.5), (.24, 3.6), (0, 3.6), (.06, 3.5), (.42, 3.4)]
def sigue(k, t):
    """La parada ha terminado: se enderezan, se giran y siguen la ruta."""
    t = math.floor(t * 7.5 + 1e-6) / 7.5 - C.SIGUE; a, d = RIT2[k]; u = max(0, (t - a) / d); L = [Vector(SITIO[k])] + [Vector(p) for p in CAMINO[k]]; e = min(1, u); q = L
    w = (1 - e) ** 3 * q[0] + 3 * e * (1 - e) ** 2 * q[1] + 3 * e * e * (1 - e) * q[2] + e ** 3 * q[3]; v = 3 * (1 - e) ** 2 * (q[1] - q[0]) + 6 * e * (1 - e) * (q[2] - q[1]) + 3 * e * e * (q[3] - q[2]); w = w + v * (u - e)
    mira = math.atan2(SITIO[k][0], -SITIO[k][1]); al = math.atan2(-v.x, v.y); g = mira + (al - mira) * sua(lin(t, a - .15, a + .30)); anda = t > a; n = int(round((t - a) * 7.5)) + k; x = noise.noise(Vector((n * .7, k, 5))) * .02 if anda else 0
    lad = (1 if (n // 2) % 2 else -1) * math.radians(8.5) if anda else 0; alza = .055 if anda and n % 2 else 0; asoma = (1 - sua(lin(t, a - .25, a + .05))) * math.radians(9)
    return (w.x + x, w.y, M.alto(w.x, w.y) + alza), Quaternion((0, 0, 1), g) @ Quaternion((0, 1, 0), lad) @ Quaternion((1, 0, 0), -asoma + (math.radians(-3) if anda else 0))
def pose(k, t):
    """A 7,5 fotos por segundo, la mitad que la cámara: un pasito cada dos, ladeándose a un lado y a otro."""
    if t > 9: return sigue(k, t)
    t = math.floor(t * 7.5 + 1e-6) / 7.5; a, d = RIT[k]; u = lin(t, a, a + d); R = random.Random(k); p, q = Vector(SALE[k]), Vector(SITIO[k]); c = (p + q) / 2 + Vector((.35 * math.sin(k * 2.1), 0)); w = p.lerp(c, u).lerp(c.lerp(q, u), u); v = (c - p).lerp(q - c, u); n = int(round((t - a) * 7.5)) + k
    anda = 0 < u < 1; al = math.atan2(-v.x, v.y); mira = math.atan2(w.x, -w.y); g = al + (mira - al) * sua((u - .82) / .18); x = noise.noise(Vector((n * .7, k, 0))) * .02 if anda else 0
    lad = (1 if (n // 2) % 2 else -1) * math.radians(8.5) if anda else 0; alza = .055 if anda and n % 2 else 0
    asoma = sua(lin(t, a + d + .15, a + d + .55)) * math.radians(9)             # al llegar, se inclinan para mirar dentro
    z = M.alto(w.x, w.y) + alza; e = Quaternion((0, 0, 1), g) @ Quaternion((0, 1, 0), lad) @ Quaternion((1, 0, 0), -asoma + (math.radians(-3) if anda else 0)); return (w.x + x, w.y, z), e
FIJO = {}
def monta(t):
    if not FIJO:
        M.vacia(); M.mesa(); b = M.B; M.B = AQ + '/baja/'; M.hoja(); M.B = b; M.luz(sombra=float(os.environ.get('SOMBRA', 0))); M.movil(0, 0, GIRO, '../../valencia/baja/negro.png'); FIJO['g'] = [figura(k) for k in range(5)]; M.etiqueta('La Lonja de la Seda', .18, 2.62, giro=.05, tam=.36, alza=.05)
    for k, o in enumerate(FIJO['g']): o.location, o.rotation_quaternion = pose(k, t)
    c = FIJO.get('c')
    if not c: d = bpy.data.cameras.new('c'); d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.lens = C.LENTE; d.dof.aperture_blades = 7; c = FIJO['c'] = M.pon(bpy.data.objects.new('c', d)); bpy.context.scene.camera = c
    ojo, mira = C.fuera(t); r, u, f = C.base(ojo, mira); c.matrix_world = Matrix.Translation(ojo) @ Matrix((r, u, [-x for x in f])).transposed().to_4x4(); foco = Vector((0, -5.0, .5)).lerp(Vector((0, -2.2, .5)), sua(lin(t, 0, 3.2))) if t < 4.4 else Vector((0, 0, .27)).lerp(Vector((.3, 1.6, .5)), sua(lin(t, C.SIGUE + .3, C.SIGUE + 2.2)))
    c.data.dof.use_dof = True; c.data.dof.focus_distance = max(.5, (foco - Vector(ojo)).dot(Vector(f))); c.data.dof.aperture_fstop = .50 + 1.6 * sua(lin(t, 4.4, 5.4)) if t < 9 else .85 + 1.25 * (1 - sua(lin(t, C.VUELVE + 2.0, C.SIGUE)))
    b = bpy.data.materials['pantalla'].node_tree.nodes['Principled BSDF']                # encendida, alumbra a los que se asoman; lo que se ve dentro lo pone compone.py
    for l in list(b.inputs['Emission Color'].links): bpy.data.materials['pantalla'].node_tree.links.remove(l)
    g = sua(lin(t, C.GUIA, C.GUIA + .4)); b.inputs['Emission Color'].default_value = (1, .60 + .33 * g, .27 + .53 * g, 1); b.inputs['Emission Strength'].default_value = (1.9 - .6 * g) * C.lin(t, C.ENCIENDE, C.ENCIENDE + .3)
def mascara(sal, alto):
    """La misma foto a oscuras y con la pantalla en blanco: dice qué trozo de pantalla se ve por detrás de las cabezas."""
    s = bpy.context.scene; b = bpy.data.materials['pantalla'].node_tree.nodes['Principled BSDF']; w = s.world.node_tree.nodes['Background'].inputs[1]; L = [o for o in bpy.data.objects if o.type == 'LIGHT']; g = w.default_value, b.inputs['Emission Strength'].default_value
    w.default_value = 0; b.inputs['Emission Color'].default_value = (1, 1, 1, 1); b.inputs['Emission Strength'].default_value = 1
    for o in L: o.hide_render = True
    v = s.view_settings.view_transform, s.view_settings.look, s.cycles.max_bounces, s.cycles.use_denoising, s.cycles.samples; s.view_settings.look = 'None'; s.view_settings.view_transform = 'Raw'; s.cycles.max_bounces = 0; s.cycles.use_denoising = False; s.cycles.samples = 14; s.render.filepath = sal; bpy.ops.render.render(write_still=True)
    s.view_settings.view_transform = v[0]; s.view_settings.look = v[1]; s.cycles.max_bounces, s.cycles.use_denoising, s.cycles.samples = v[2:]; w.default_value, b.inputs['Emission Strength'].default_value = g
    for o in L: o.hide_render = False
def tiempos():
    """15 fotos por segundo mientras andan, y 30 cuando la cámara sube y entra."""
    return [round(i / 15, 4) for i in range(int(4.4 * 15) + 1)] + [round(i / 30, 4) for i in range(int(4.4 * 30) + 1, int(C.DENTRO * 30) + 2)] + C.vuelta()
if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'rinde':                                                        # $PY escena.py rinde <i> <de> [alto]   -> baja/t/<milésimas>.png
        i, n, alto = int(a[2]), int(a[3]), int((a[4:] or [1920])[0]); d = f'{AQ}/baja/t{alto}'; os.makedirs(d, exist_ok=True); T = tiempos()[i::n]
        for q, t in enumerate(T):
            f = f'{d}/{round(t * 1000):05d}.png'
            if os.path.exists(f): continue
            t0 = time.time(); monta(t); M.rinde(f + '.tmp.png', alto, int(os.environ.get('SPP', 10)))
            if t >= C.ENCIENDE: mascara(f[:-4] + '-m.png', alto)
            os.replace(f + '.tmp.png', f); print(q + 1, 'de', len(T), t, round(time.time() - t0, 1), 's', flush=True)
    else: t0 = time.time(); t = float(a[1]); monta(t); M.rinde(os.path.abspath(a[2]), int((a[3:] or [640])[0]), int((a[4:] or [10])[0])); t >= C.ENCIENDE and mascara(os.path.abspath(a[2])[:-4] + '-m.png', 640); print('segundos', round(time.time() - t0, 1))
