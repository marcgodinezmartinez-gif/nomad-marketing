"""Las tres escenas de «Regalamos 20 itinerarios». Cada una tiene pose(t), con t en segundos del vídeo.
B=/opt/v01/.venv/bin/python   $B escenas.py <paris|movil|calle> <segundos> salida.jpg [alto] [muestras]"""
from adultos import *
AQ = os.path.dirname(os.path.abspath(__file__))
def tira(a, b, w, color, y, g=.05, padre=None):
    """Un listón entre dos puntos."""
    (x0, z0), (x1, z1) = a, b; l = math.hypot(x1-x0, z1-z0); nx, nz = -(z1-z0)/l*w/2, (x1-x0)/l*w/2; return losa([(x0+nx, z0+nz), (x1+nx, z1+nz), (x1-nx, z1-nz), (x0-nx, z0-nz)], color, g, 'crema', y=y, bisel=.01, padre=padre)
def torre(H, color='#A9744A', fondo_='#8C5B39'):
    """La torre Eiffel, con las proporciones de verdad (330 m de alto, 125 de base) y su celosía de listones."""
    g = vacio('torre'); U = H/330
    fuera = [(0, 62.5), (30, 47), (57, 35), (86, 25.5), (115, 19), (160, 12.5), (210, 8.2), (276, 5)]; dentro = [(0, 37), (30, 25.5), (57, 17), (86, 11), (115, 6)]
    def x(T, z):
        for (a, p), (b, q) in zip(T, T[1:]):
            if a <= z <= b: return p+(q-p)*(z-a)/(b-a)
        return T[-1][1]
    for y, c, e in ((.9, fondo_, .985), (0, color, 1)):
        k = vacio('capa', g); k.scale = (e, 1, 1); P = lambda sx, v, z: (sx*v*U, z*U)
        for sx in (-1, 1):
            n = [0, 14, 28, 42, 57, 72, 86, 101, 115]
            for a, b in zip(n, n[1:]):
                tira(P(sx, x(fuera, a), a), P(sx, x(fuera, b), b), 5.2*U, c, y, .22, k); tira(P(sx, x(dentro, a), a), P(sx, x(dentro, b), b), 4.2*U, c, y, .22, k)
                tira(P(sx, x(fuera, a), a), P(sx, x(dentro, b), b), 2.0*U, c, y+.05, .10, k); tira(P(sx, x(dentro, a), a), P(sx, x(fuera, b), b), 2.0*U, c, y+.05, .10, k)
            n = [115, 132, 149, 167, 186, 206, 228, 251, 276]
            for a, b in zip(n, n[1:]): tira(P(sx, x(fuera, a), a), P(sx, x(fuera, b), b), 4.4*U, c, y, .22, k); tira(P(sx, x(fuera, a), a), P(-sx, x(fuera, b), b), 1.7*U, c, y+.05, .10, k)
        for z, w, h in ((57, 37.5, 7), (115, 21, 5.5), (276, 8, 5)): losa(rect(2*w*U, h*U, .5*U, 0, z*U), c, .34, 'crema', y=y-.05, bisel=.02, padre=k)
        ar = [((38-0)*math.cos(math.radians(a))*U, (10+40*math.sin(math.radians(a)))*U) for a in range(0, 181, 9)]
        for p, q in zip(ar, ar[1:]): tira(p, q, 3.4*U, c, y-.03, .16, k)
        losa([(-4*U, 279*U), (4*U, 279*U), (2.6*U, 296*U), (.9*U, 300*U), (.5*U, 330*U), (-.5*U, 330*U), (-.9*U, 300*U), (-2.6*U, 296*U)], c, .2, 'crema', y=y, bisel=.01, padre=k)
        for sx in (-1, 1): losa(rect(32*U, 6*U, 0, sx*50*U, 3*U), 'piedra', .5, 'crema', y=y-.1, bisel=.02, padre=k)
    return g
def nube(x, y, z, e, hilo=9): 
    g = vacio('nube', loc=(x, y, z)); losa(curva([(-1.1, -.16), (-1.22, .10), (-.86, .30), (-.52, .56), (-.05, .60), (.26, .44), (.66, .48), (1.02, .22), (1.12, -.08), (.95, -.2)]), 'papel', .10, padre=g); g.scale = (e, 1, e)
    for sx in (-.5, .45): losa(rect(.012, hilo, 0, sx, hilo/2+.4), 'plomo', .012, 'plomo', padre=g, y=.02, bisel=0)
    return g
def arbolito(x, y, alto, color, r): 
    losa(rect(.10*alto/3, alto*.55, 0, x, alto*.27), '#7A5A40', .05, y=y+.05); q = random.Random(int(x*91+y*7)); losa(curva([(x+r*(1+q.uniform(-.09, .09))*math.cos(a*math.pi/5), alto*.68+r*1.18*(1+q.uniform(-.09, .09))*math.sin(a*math.pi/5)) for a in range(10)]), color, .06, y=y)
def farola(x, y, alto=3.6):
    losa(rect(.06, alto, 0, x, alto/2), 'noche', .05, y=y); losa(rect(.20, .30, .03, x, .15), 'noche', .10, y=y); losa([(x-.13, alto), (x+.13, alto), (x+.18, alto+.34), (x-.18, alto+.34)], 'mostaza', .06, 'noche', y=y); losa([(x-.21, alto+.34), (x+.21, alto+.34), (x+.05, alto+.50), (x-.05, alto+.50)], 'noche', .08, y=y)
def camara_plana(lente, d, x, ojo, sube):
    """Cámara a la altura de los ojos y sin inclinar: lo alto no se tuerce. sube desplaza el encuadre hacia arriba."""
    c = camara(lente, 0); c.location = (x, -d, ojo); c.rotation_euler = (math.radians(90), 0, 0); c.data.sensor_fit = 'VERTICAL'; c.data.sensor_height = 36; c.data.shift_y = sube; return c
def prota(**k): return Adulto(gafas=True, bufanda='menta', **k)

class Paris:
    """0-2,9 s. Llega, se para y mira arriba. Los demás ya estaban: se mueven de uno en uno."""
    def __init__(s):
        limpia(); mundo('#CFEAE4', .80)
        cielo = losa([(-60, -5), (60, -5), (60, 90), (-60, 90)], '#9FD6CC', .1, y=75, bisel=0); suelo = bpy.data.meshes.new('suelo'); suelo.from_pydata([(-60, -8, 0), (60, -8, 0), (60, 74, 0), (-60, 74, 0)], [], [(0, 1, 2, 3)]); suelo.materials.append(mat('arena', grano=.05)); bpy.context.collection.objects.link(bpy.data.objects.new('suelo', suelo))
        def franja(y0, y1, color, x0=-60, x1=60, z=.004):
            m = bpy.data.meshes.new('f'); m.from_pydata([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [], [(0, 1, 2, 3)]); m.materials.append(mat(color, grano=.05)); bpy.context.collection.objects.link(bpy.data.objects.new('f', m))
        franja(6.1, 7.2, 'crema'); franja(9, 60, '#7DBBA6'); 
        for k in range(-7, 8): franja(-8, 6.1, '#DCC9A4', k*1.15-.012, k*1.15+.012)
        for y in (-2.6, -1.2, .4, 2.2, 4.1): franja(y-.012, y+.012, '#DCC9A4', z=.0055)
        s.torre = torre(17.0); s.torre.location = (1.55, 40, 0)
        r = random.Random(5)
        for i in range(34): w = r.uniform(1.6, 3.0); x = -26+i*1.62; h = r.uniform(1.8, 3.3); losa([(x-w/2, 0), (x+w/2, 0), (x+w/2, h), (x+w/2-.28, h+.62), (x-w/2+.28, h+.62), (x-w/2, h)], ['#CFE3D6', '#BBD8CC', '#DDE6D3'][i % 3], .1, 'crema', y=56+(i % 3)*.4)
        for i in range(26): arbolito(-17+i*1.36+r.uniform(-.2, .2), 27+(i % 4)*1.1, r.uniform(1.5, 2.1), ['verde', '#2C8A7B', '#1B5F57'][i % 3], r.uniform(.50, .72))
        for i in range(9): arbolito([-9.4, -8.0, -6.7, -5.4, 6.9, 8.2, 9.5, 10.8, 12.2][i], 15+(i % 2)*.7, r.uniform(3.6, 4.3), ['#1B5F57', 'verde'][i % 2], r.uniform(.8, 1.0))
        for x in [k*.155 for k in range(-34, 35)]: losa(curva([(x-.035, .16), (x-.022, .30), (x-.05, .46), (x-.022, .66), (x-.035, .78), (x+.035, .78), (x+.022, .66), (x+.05, .46), (x+.022, .30), (x+.035, .16)], 3), 'papel', .06, y=6.15, bisel=0)
        losa(rect(12, .16, 0, 0, .08), 'piedra', .3, y=6.15); losa(rect(12, .13, 0, 0, .845), 'piedra', .3, y=6.12)
        farola(-2.05, 6.6, 3.9); farola(3.25, 6.6, 3.9)
        s.nubes = [nube(-2.6, 30, 15.4, 1.9, 14), nube(7.4, 34, 13.0, 1.7, 16), nube(-6.2, 38, 11.4, 1.5, 18)]
        s.a = prota(); s.m = Maleta()
        s.b = Adulto(piel='pielB', abrigo='verde', pantalon='tinta', bota='teja', pelo='gris', peinado='corto', barba='gris', alto=1.80, largo=.72, sombra='#0B5750', recto=True, mira=-1); s.camara = losa(rect(.13, .085, .012, .0, 0), 'tinta', .03); losa(disco(.030, 18, cx=-.075), 'plomo', .03, padre=s.camara)
        s.d = Adulto(piel='pielD', abrigo='coral', pantalon='noche', bota='tinta', pelo='ladrillo', peinado='melena', alto=1.66, sombra='#B94F39', mira=-1)
        s.e = Adulto(piel='pielC', abrigo='noche', pantalon='kraft', bota='tinta', pelo='tinta', peinado='corto', gorra='mostaza', mochila='teja', alto=1.76, largo=.74, sombra='#052523', recto=True)
        area((-7, -6, 8), (0, 1, 1), 900, 2.4, (1, .93, .82)); area((6, -7, 3), (0, 0, 1), 130, 4, (.86, .96, 1)); l = area((-22, 8, 26), (4, 40, 6), 9000, 6, (1, .93, .82)); camara_plana(35, 5.0, .12, 1.30, .115)
    PARA = .55
    def pose(s, t):
        T, xf, V = s.PARA, -.44, .95                                              # entra andando, da el último paso y mira arriba
        if t < T: s.a.anda(1-(T-t)*V, True); x = xf-.78*(math.sin(PASO)-math.sin(math.radians(3)))*s.a.e-(T-t)*V*s.a.zancada
        else: v = suave((t-T-.40)/.45); d = s.a.para((t-T)/.45, True, cabeza=19*v, brazo=(-4, 8)); x = xf-.78*(math.sin(PASO)-math.sin(math.radians(3)))*s.a.e+d
        s.a.r.location = (x, 0, 0); s.m.sigue(mano(s.a), .10, 1-suave((t-T-.02)/.42), xf-.34)
        w = suave((t-1.05)/.4); s.b.pose(((-2, 0), (3, -2)), ((64-20*w, 84-22*w), (54-18*w, 94-20*w)), -2, 9-9*w); s.b.r.location = (1.18, 3.0, 0); q = mano(s.b); s.camara.location = (q.x-.03, q.y-.05, q.z+.075)
        w = suave((t-1.65)/.4); s.d.pose(((-4, 0), (5, -3)), ((8, 14), (12+34*w, 24+64*w)), 0, 6+8*w); s.d.r.location = (1.72, 3.5, 0)
        s.e.anda(t*.82+.1); s.e.r.location = (-1.0+.82*t*s.e.zancada, 4.7, 0)
class Movil:
    """2,9-9 s. La mano con el móvil, y la torre detrás desenfocada."""
    def __init__(s, pantalla='crear-paris.png', parte=None):
        p = Paris(); s.p = p
        for o in (p.a.r, p.m.r): o.location.x = -30
        bpy.context.view_layer.update(); g = s.g = vacio('movil', loc=(.12, -3.9, 1.36)); w, h = .0715*4.6, .1500*4.6; s.wh = (w, h); s.dedo = []; losa(rect(w+.028, h+.028, .062, 0, 0, 10), 'tinta', .034, 'plomo', padre=g, bisel=.003)
        pts = rect(w, h, .050, 0, 0, 12); o = losa(pts, 'papel', .002, padre=g, y=-.0185, bisel=0); m = bpy.data.materials.new('app'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f'{AQ}/baja/{pantalla}'); t.extension = 'EXTEND'; uvn = nt.nodes.new('ShaderNodeUVMap'); nt.links.new(uvn.outputs[0], t.inputs[0]); nt.links.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Roughness'].default_value = .5; b.inputs['Specular IOR Level'].default_value = 0; o.data.materials[0] = m; uv = o.data.uv_layers.new(name='uv')
        for l in o.data.loops: v = o.data.vertices[l.vertex_index].co; uv.data[l.index].uv = (v.x/w+.5, v.z/h+.5)
        # la mano izquierda: la palma detrás, cuatro dedos que asoman por la derecha y el pulgar por la izquierda
        pz([(-.17, -.10), (-.205, -.24), (-.190, -.38), (-.125, -.50), (-.110, -.66, 1), (.115, -.66, 1), (.125, -.50), (.185, -.36), (.20, -.16), (.05, -.05)], 'pielA', .034, g, .03)
        for i, z in enumerate((-.030, -.098, -.164, -.224)): pz([(.10, z+.029), (.170, z+.033), (.196+.010*(1.5-abs(i-1.2)), z+.004), (.170, z-.028), (.10, z-.029)], 'pielA', .004, g, .026)
        s.dedo += [pz([(-.200, -.385), (-.168, -.365), (-.152, -.315), (-.128, -.262), (-.092, -.212), (-.088, -.178), (-.114, -.162), (-.148, -.186), (-.186, -.236), (-.216, -.300)], 'pielA', -.034, g, .024), pz([(-.094, -.186), (-.104, -.206), (-.122, -.196), (-.120, -.174), (-.106, -.168)], '#F8DEC2', -.0475, g, .003)]
        pz([(-.155, -.545), (.155, -.545), (.215, -.86, 1), (-.225, -.86, 1)], 'mostaza', .012, g, .04); pz([(-.165, -.535), (.165, -.535), (.168, -.590), (-.168, -.590)], '#D9962A', -.012, g, .012)
        area((-.9, -5.4, 2.4), (.1, -3.9, 1.3), 9, .8, (1, .95, .88)); c = bpy.context.scene.camera; c.data.dof.use_dof = True; c.data.dof.focus_distance = 1.1; c.data.dof.aperture_fstop = 1.0
    def pose(s, t): s.p.pose(t); s.p.a.r.location.x = -30; s.p.m.r.location.x = -30; s.g.rotation_euler = (0, math.radians(-3), math.radians(4))
class Calle:
    """9-15 s. Una calle de París a su tamaño: puerta de 2,4 m y gente de 1,7. Ella anda y la calle pasa."""
    def __init__(s):
        limpia(); mundo('#D9EDE6', .85); m = bpy.data.meshes.new('suelo'); m.from_pydata([(-60, -8, 0), (60, -8, 0), (60, 3, 0), (-60, 3, 0)], [], [(0, 1, 2, 3)]); m.materials.append(mat('#D9CDB6', grano=.05)); bpy.context.collection.objects.link(bpy.data.objects.new('suelo', m))
        def franja(y0, y1, color, x0=-60, x1=60, z=.004): q = bpy.data.meshes.new('f'); q.from_pydata([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [], [(0, 1, 2, 3)]); q.materials.append(mat(color, grano=.05)); bpy.context.collection.objects.link(bpy.data.objects.new('f', q))
        franja(-8, -1.05, '#8FA6A0'); franja(-1.05, -.88, 'papel', z=.02)
        for k in range(-16, 17): franja(-.88, 2.6, '#C7B99D', k*.9-.01, k*.9+.01)
        Y = 2.6; L = lambda P, c, y=0, g=.06, canto='papel': losa(P, c, g, canto, y=Y+y, bisel=.006)
        L(rect(30, 9.5, 0, 0, 4.75), 'piedra', .10, .1); L(rect(30, .34, 0, 0, .17), '#CDBB9A', .02); L(rect(30, .22, 0, 0, 3.62), 'papel', -.02, .12); L(rect(30, .12, 0, 0, 3.82), '#DCCCAE', -.05, .16)
        for z in (.75, 1.25, 1.75, 2.25, 2.75, 3.2): L(rect(30, .018, 0, 0, z), '#D3C3A3', .055, .01, '#D3C3A3')
        def ventana(x, z, w=1.05, h=2.15, luz=False):
            L(rect(w+.26, h+.26, 0, x, z+h/2), 'papel', .035, .05); L(rect(w, h, 0, x, z+h/2), '#2F5E5A' if not luz else 'mostaza', .015, .03, 'noche'); L(rect(.05, h, 0, x, z+h/2), 'papel', -.01, .03)
            for q in (.33, .66): L(rect(w, .04, 0, x, z+h*q), 'papel', -.01, .03)
        def balcon(x, z, w=1.6):
            L(rect(w, .08, 0, x, z), '#CDBB9A', -.18, .42); L(rect(w, .04, 0, x, z+.88), 'noche', -.36, .03, 'noche')
            for k in range(13): a = x-w/2+.06+k*(w-.12)/12; losa(rect(.022, .84, 0, a, z+.46), 'noche', .02, 'noche', y=Y-.36, bisel=0)
            for k in range(6): a = x-w/2+.2+k*(w-.4)/5; losa(disco(.075, 14, cx=a, cz=z+.5), 'noche', .012, 'noche', y=Y-.362, bisel=0)
        for x in (-4.0, -1.55, .9, 3.35, 5.8, 8.25): ventana(x, 4.35, luz=x == .9); balcon(x, 4.25); ventana(x, 7.4, h=1.9)
        # el café: escaparate con toldo a 2,5 m
        L(rect(3.3, 2.95, 0, -1.85, 1.60), 'verde', .02, .08); L(rect(2.9, 1.65, 0, -1.85, 1.55), 'mostaza', -.03, .03, 'noche')
        for a in (-2.8, -1.85, -.9): L(rect(.07, 1.65, 0, a, 1.55), 'verde', -.05, .04)
        L(rect(2.9, .06, 0, -1.85, 1.95), 'verde', -.05, .04)
        for k in range(11): a = -3.48+k*.297; losa(curva([(a, 2.72, 1), (a+.297, 2.72, 1), (a+.297, 2.30, 1), (a+.148, 2.21), (a, 2.30, 1)], 5), ['coral', 'papel'][k % 2], .03, y=Y-.62+.0*k, bisel=0).rotation_euler.x = 0
        L(rect(3.36, .10, 0, -1.85, 2.78), 'noche', -.36, .62)
        # el portal: puerta de 2,4 m
        L(curva([(.62, 0, 1), (.62, 2.35), (1.22, 2.98), (1.82, 2.35), (1.82, 0, 1)], 6), 'papel', .02, .10); L(curva([(.74, .02, 1), (.74, 2.32), (1.22, 2.82), (1.70, 2.32), (1.70, .02, 1)], 6), 'noche', -.04, .04); L(rect(.03, 2.4, 0, 1.22, 1.2), 'menta', -.07, .02, 'menta')
        for sx in (-1, 1):
            for z, h in ((.55, .7), (1.62, 1.05)): L(rect(.32, h, .02, 1.22+sx*.24, z), '#0F4F49', -.07, .02, 'menta')
            L(disco(.03, 14, cx=1.22+sx*.07, cz=1.08), 'oro', -.10, .03, 'oro')
        L(rect(1.7, 1.75, 0, 3.4, 1.65), 'papel', .02, .06); L(rect(1.45, 1.5, 0, 3.4, 1.65), 'noche', -.02, .03)
        losa(rect(.56, .035, 0, -2.35, .74), 'papel', .5, y=1.55); losa(rect(.035, .72, 0, -2.35, .37), 'noche', .03, y=1.55); losa(rect(.34, .03, 0, -2.35, .015), 'noche', .3, y=1.55); losa(rect(.055, .07, .008, -2.27, .79), 'coral', .05, y=1.4)
        # la librería, por donde empieza a andar
        L(rect(2.7, 2.95, 0, -5.55, 1.60), 'coral', .02, .08); L(rect(1.55, 1.75, 0, -5.95, 1.50), 'crema', -.03, .03, 'noche'); L(rect(.72, 2.05, .02, -4.72, 1.10), 'noche', -.03, .03, 'noche'); L(rect(.50, 1.05, .02, -4.72, 1.48), 'mostaza', -.05, .02); L(rect(2.76, .10, 0, -5.55, 2.78), 'noche', -.10, .30); r = random.Random(3)
        for z in (.70, 1.24, 1.78):
            L(rect(1.5, .035, 0, -5.95, z), 'noche', -.06, .06); x = -6.62
            while x < -5.30: w = r.uniform(.045, .085); h = r.uniform(.24, .40); L(rect(w, h, .004, x+w/2, z+.02+h/2), r.choice(['verde', 'teja', 'mostaza', 'menta', 'papel', 'noche']), -.07, .03); x += w+(.012 if r.random() < .86 else .16)
        for x in (-6.45,): ventana(x, 4.35); balcon(x, 4.25)
        farola(-3.62, 1.15, 3.3)
        for x in (.30, 2.16): losa([(x-.15, .34), (x+.15, .34), (x+.11, 0), (x-.11, 0)], 'teja', .22, y=2.2); [losa(curva([(x, .34), (x+d*.5-.035, .62), (x+d, .86+.2*(1-abs(d)*4)), (x+d*.5+.035, .60)], 5), ['verde', '#2C8A7B', '#1B5F57'][i % 3], .012, y=2.16+.02*i) for i, d in enumerate((-.20, -.11, 0, .12, .21))]
        # la marca, colgada de hilos como las nubes
        s.l = l = vacio('marca', loc=(.12, .85, 3.75)); losa(disco(.42, 64), 'noche', .05, padre=l)
        for f in marca(.50): losa(f, 'menta', .03, 'papel', padre=l, y=-.045, bisel=.003)
        for sx in (-.27, .27): losa(rect(.010, 6, 0, sx, 3.3), 'plomo', .01, 'plomo', padre=l, y=.03, bisel=0)
        # lo que comenta ella, y la carta que le llega
        s.boca = g = vacio('boca'); losa(curva([(.20, .10), (.62, .085), (.735, .17), (.735, .29), (.62, .375), (.20, .37), (.075, .29), (.07, .18)], 8), 'papel', .012, 'crema', padre=g, y=0, bisel=.002); losa([(.12, .16), (.23, .105), (-.015, .02)], 'papel', .012, 'crema', padre=g, y=.0005, bisel=0); letras('¡A París!', .185, 'tinta', F_SERIF, g, (.405, -.012, .222), .006)
        s.carta = g = vacio('carta'); losa(rect(.50, .33, .012), 'papel', .012, 'crema', padre=g, bisel=.002); losa([(-.247, .160), (.247, .160), (.02, -.035), (-.02, -.035)], '#EFE4CF', .008, 'papel', padre=g, y=-.011, bisel=.002); losa(disco(.066, 40), 'noche', .008, padre=g, y=-.023, bisel=.002)
        for f in marca(.082): losa(f, 'menta', .005, 'menta', padre=g, y=-.031, bisel=0)
        for q in g.children: 
            if q.name.startswith('losa') and False: pass
        for sx in (-.17, .17): losa(rect(.006, 5, 0, sx, 2.65), 'plomo', .006, 'plomo', padre=g, y=.01, bisel=0)
        s.a = prota(); s.m = Maleta()
        s.b = Adulto(piel='pielB', abrigo='verde', pantalon='tinta', bota='teja', pelo='gris', peinado='corto', barba='gris', alto=1.80, largo=.72, sombra='#0B5750', recto=True, mira=-1)
        s.d = Adulto(piel='pielD', abrigo='coral', pantalon='noche', bota='tinta', pelo='ladrillo', peinado='melena', alto=1.66, sombra='#B94F39')
        area((-5, -6, 7), (0, 1, 1), 700, 1.8, (1, .93, .82)); area((6, -7, 3), (0, 0, 1), 120, 4, (.86, .96, 1)); s.cam = camara_plana(35, 5.0, .12, 1.30, .115)
    INI, PARA, COMENTA, CARTA = 6.3, 9.0, 10.05, 11.0
    def pose(s, t):
        T, xf, V = s.PARA, -.10, .93; hu = .78*(math.sin(PASO)-math.sin(math.radians(3)))*s.a.e; c = t-s.COMENTA; k = t-s.CARTA
        if t < T: s.a.anda(8-(T-t)*V, True); x = xf-hu-(T-t)*V*s.a.zancada
        else:                                                                     # se para, lo dice con la mano y mira bajar la carta
            m = suave(c/.30)*(1-suave((c-.80)/.35)); w = suave((k+.05)/.22)*(1-suave((k-.18)/.40)); r = suave((k-.42)/.35); d = s.a.para((t-T)/.45, True, brazo=(-4+44*m+22*r, 8+70*m+48*r), cabeza=20*w-5*r); x = xf-hu+d
        s.a.r.location = (x, 0, 0); s.m.sigue(mano(s.a), .10, 1-suave((t-T-.02)/.42), xf-.34); s.cam.location.x = .12+x-xf
        s.b.anda(.88*(t-6.3)+.3); s.b.r.location = (.62-.88*(t-6.3)*s.b.zancada, 1.35, 0)
        w = suave((t-12.0)/.35); s.d.pose(((-3, 0), (3, -2)), ((4, 12), (-2+40*w, 14+66*w)), 0, 6+5*w); s.d.r.location = (-1.22, 2.0, 0)
        s.l.location.x = s.cam.location.x; s.l.rotation_euler.y = math.radians(2.4*math.sin(2*math.pi*.62*(t-T))*(1 if t < T else math.exp(-(t-T)*2.2)))
        e = rebota(c/.34, 2.2) if c > 0 else .001; f = .001 if c <= 0 else e; s.boca.scale = (f, 1, f); s.boca.location = (x+.155, -.08, 1.545); s.boca.rotation_euler.y = math.radians(-3+(1-min(1, max(0, c)/.34))*14)
        h = 1.17+3.0*(1-min(1, max(0, k)/.46))**2 if k > 0 else 6.; b = max(0, k-.46); s.carta.location = (x+.66, -.05, h-.035*math.exp(-b*6)*math.sin(b*20)); s.carta.rotation_euler.y = math.radians(4+9*math.exp(-max(0, k)*2.6)*math.cos(k*9))
if __name__ == '__main__':
    n, t, sal = sys.argv[1:4]; H = int((sys.argv[4:] or [960])[0]); e = dict(paris=Paris, movil=Movil, calle=Calle)[n](); sc = bpy.context.scene; r = sc.render; r.resolution_y = H; r.resolution_x = H*9//16; sc.cycles.samples = int((sys.argv[5:] or [10])[0]); sc.cycles.denoising_prefilter = 'ACCURATE' if H > 1000 else 'FAST'; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 97
    for q in t.split(','): e.pose(float(q)); r.filepath = os.path.abspath(sal.replace('%', q)); bpy.ops.render.render(write_still=True)
