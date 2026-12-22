"""Escena 3: el plano era la página de un libro. Se cierra y queda la marca (25,2 a 29 s)."""
import bpy, math
from mathutils import Vector
from papel import *
INI = 25.2; FIN = 29.0
W, H, G = 4.5, 8.0, .16   # cada página mide lo mismo que la pantalla (9:16)
def mat_pagina(ruta):
    m = bpy.data.materials.new('pagina'); m.use_nodes = True; nt = m.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(ruta); t.extension = 'EXTEND'
    e = nt.nodes.new('ShaderNodeEmission'); nt.links.new(t.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], nt.nodes['Material Output'].inputs[0]); m['e'] = 1; return m, e
def pagina(x0, x1, u0, u1, m, padre, z):
    me = bpy.data.meshes.new('pag'); me.from_pydata([(x0, -H/2, z), (x1, -H/2, z), (x1, H/2, z), (x0, H/2, z)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
    for k, c in enumerate(((u0, 0), (u1, 0), (u1, 1), (u0, 1))): uv.data[k].uv = c
    me.materials.append(m); o = bpy.data.objects.new('pag', me); bpy.context.collection.objects.link(o); o.parent = padre; return o
def plancha(w, h, g, color, padre, loc, canto=None, r=.12):
    o = losa(rect(w, h, r), color, g, canto or color, padre=padre, bisel=.02); o.rotation_euler.x = math.pi/2; o.location = loc; return o
class Libro:
    def __init__(s):
        limpia(); mundo('#2B8C82', .5); me = bpy.data.meshes.new('mesa'); q = 60; me.from_pydata([(-q, -q, -.62), (q, -q, -.62), (q, q, -.62), (-q, q, -.62)], [], [(0, 1, 2, 3)]); me.materials.append(mat('#0F5F58', grano=.05)); o = bpy.data.objects.new('mesa', me); bpy.context.collection.objects.link(o)
        s.key = area((-7, 8, 14), (1.5, 0, 0), 2300, 5, (1, .95, .86)); area((10, -7, 9), (2, 0, 0), 700, 7, (.75, 1, .96))
        m, s.e = mat_pagina(f'{AQUI}/tmp/pagina.png'); s.der = vacio('der'); s.izq = vacio('izq')
        # mitad derecha: tapa de atrás, taco de hojas y página. Mitad izquierda: gira sobre el lomo
        plancha(W+.16, H+.24, .10, 'noche', s.der, (W/2+.06, 0, -.55)); plancha(W, H, .46, 'papel', s.der, (W/2, 0, -.25), r=.02); pagina(0, W, .5, 1, m, s.der, .0)
        plancha(W+.16, H+.24, .10, 'noche', s.izq, (-W/2-.06, 0, -.10)); pagina(-W, 0, 0, .5, m, s.izq, .0); s.lomo = plancha(.12, H+.24, .5, 'noche', None, (-.03, 0, -.33))
        # portada, por la cara de fuera
        p = s.port = vacio('portada', s.izq, (-W/2-.06, 0, -.17)); p.rotation_euler = (0, math.pi, 0)
        for k, f in enumerate(marca(2.45)): o = losa(f, 'menta', .10, 'papel', padre=p, bisel=.006); o.rotation_euler.x = math.pi/2; o.scale.z = 1; o.matrix_local = Matrix.Translation((0, 1.35, .03)) @ Matrix.Rotation(-math.pi/2, 4, 'X')
        for tx, tam, y, c, fu in (('Nomad', 1.30, -.72, 'papel', F_SERIF), ('guía de viajes', .56, -1.55, 'menta', F_SERIF_I)): o = letras(tx, tam, c, fu, p, (0, y, .02), .03); o.rotation_euler = (0, 0, 0)
        for i in range(2): d = .20+.10*i; [plancha(a, b, .02, 'verde', p, (x, y, .005), r=0) for a, b, x, y in ((W-2*d, .025, 0, H/2-d), (W-2*d, .025, 0, -H/2+d), (.025, H-2*d, W/2-d, 0), (.025, H-2*d, -W/2+d, 0))]
        c = s.cin = vacio('marcapaginas'); losa([(-.16, .3), (.16, .3), (.16, -1.0), (0, -.82), (-.16, -1.0)], 'menta', .03, padre=c).rotation_euler.x = math.pi/2; c.location = (3.4, -H/2-.02, -.2)
        s.cam = camara(50, 0)
    def pose(s, t):
        td = math.floor(t*15+1e-6)/15; a = 180*suave(tramo(td, 25.62, 26.28)); b = 0
        if td > 26.28: b = 5*math.exp(-(td-26.28)*9)*abs(math.cos((td-26.28)*16))
        s.izq.rotation_euler.y = math.radians(a-b); s.izq.location.z = .13*tramo(a, 60, 180); s.e.inputs[1].default_value = mezcla(1, .82, tramo(t, 25.25, 25.7))
        s.lomo.location.z = -.33; al = H/2/math.tan(math.atan(18/50)); k = suave(tramo(t, 25.2, 25.85)); j = suave(tramo(t, 25.75, 26.5)); l = tramo(t, 26.5, 29)
        g = math.exp(-max(0, t-26.28)*11)*(t > 26.28)*.10
        x = mezcla(0, W/2+.06, j); d = al*mezcla(1, 1.62, k)*mezcla(1, .80, j)*mezcla(1, .955, l); s.cam.location = (x+g*math.sin(t*70), -d*.16*j+g*math.cos(t*61), d); s.cam.rotation_euler = (0, 0, 0); apunta(s.cam, (x, .12*j, 0)) if j > 0 else None
        s.cam.data.shift_y = -.062*j   # el libro sube en el cuadro: deja sitio debajo para el precio, sin entrar en la franja de los botones
