"""Simula la torre de papeles que se cae encima del muñeco. Guarda la posición de cada pieza en
cada fotograma, y el instante en que golpea, que luego usa el sonido."""
import bpy, math, random, os, numpy as np, sys
from papel import *
N = 200; SUELTA = 26
def piezas():
    """(ancho, largo, grosor, textura) de abajo arriba; después, los que llueven."""
    r = random.Random(11); L = []; tipos = ['lista0', 'plano0', 'lista1', 'billete', 'calendario', 'plano1', 'lista2', 'nota']
    for k in range(30):
        if k in (0, 7, 15, 22): L.append((1.62, 2.2, .30, 'libro' if k % 2 == 0 else 'libro2'))
        elif k in (4, 11, 19): L.append((1.7, 2.3, .16, 'lista1'))
        else:
            q = tipos[r.randrange(8)]; s = r.uniform(.82, 1.05); L.append((1.45*s if q != 'nota' else 1.1, 2.0*s if q != 'nota' else 1.1, .055, q))
    for k in range(64):
        q = tipos[r.randrange(8)]; s = r.uniform(.8, 1.1); L.append((1.45*s if q != 'nota' else 1.1, 2.0*s if q != 'nota' else 1.1, .05, q))
    return L
TORRE = 30; Z0 = 3.42
def vaiven(t): return .62*math.sin(t*7.2+.9)*(1+t*.4)
def lugar_torre(k, z, t):
    """Dónde está la pieza k de la torre mientras aún se sostiene."""
    u = (z-Z0)/3.6; v = vaiven(t)+max(0, t-.45)*1.5
    return (v*(.18+u*u*1.25), -.10-.25*max(0, t-.5)*u, z), (0.0, v*u*.34, 0)
def alturas():
    z = Z0; o = []
    for p in piezas()[:TORRE]: o.append(z+p[2]/2); z += p[2]+.012
    return o
def simula():
    limpia(); sc = bpy.context.scene; sc.render.fps = 30; sc.frame_end = N
    bpy.ops.rigidbody.world_add(); w = sc.rigidbody_world; w.substeps_per_frame = 14; w.solver_iterations = 24; w.point_cache.frame_end = N
    def cuerpo(o, tipo, forma='BOX', fr=.75, m=1, reb=.02):
        bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.rigidbody.object_add(type=tipo)
        b = o.rigid_body; b.collision_shape = forma; b.friction = fr; b.mass = m; b.restitution = reb; b.use_margin = True; b.collision_margin = .004; b.linear_damping = .16; b.angular_damping = .45; return b
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -.5), scale=(60, 60, 1)); cuerpo(bpy.context.object, 'PASSIVE', fr=.9)
    # el bulto: un cono que ocupa el sitio del muñeco sentado, para que el montón tenga cuerpo.
    # Queda por debajo de la torre, así que hasta que se cae no lo toca nadie.
    sc.gravity = (0, 0, -22)
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=2.3, radius2=.4, depth=2.0, location=(0, .1, 1.0)); cuerpo(bpy.context.object, 'PASSIVE', 'CONVEX_HULL', .95)
    P = piezas(); Z = alturas(); r = random.Random(5); O = []
    for k, (a, l, g, q) in enumerate(P):
        yaw = r.uniform(-.16, .16) if k < TORRE else r.uniform(0, 6)
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = (a, l, g); bpy.ops.object.transform_apply(scale=True, location=False, rotation=False); b = cuerpo(o, 'ACTIVE', m=max(.12, g*2.2)); o.rotation_mode = 'XYZ'
        if k < TORRE:
            jx = r.uniform(-.07, .07); fin = SUELTA+(TORRE-k)//9
            for f in range(1, fin+1):
                loc, rot = lugar_torre(k, Z[k], (f-1)/30); o.location = (loc[0]+jx, loc[1], loc[2]); o.rotation_euler = (0, rot[1], yaw); o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
        else:
            j = k-TORRE; z = 11+j*.30; llega = 1.55+j*.0135; fin = max(2, int((llega-math.sqrt(2*(z-1.5)/20))*30)); o.location = (r.uniform(-1.5, 1.5), r.uniform(-1.5, .9), z); o.rotation_euler = (r.uniform(-.7, .7), r.uniform(-.7, .7), yaw); o.keyframe_insert('location', frame=fin); o.keyframe_insert('rotation_euler', frame=fin)
        b.kinematic = True; b.keyframe_insert('kinematic', frame=1); b.keyframe_insert('kinematic', frame=fin); b.kinematic = False; b.keyframe_insert('kinematic', frame=fin+1); O.append(o)
    M = np.zeros((N, len(O), 7), np.float32); dg = None
    for f in range(1, N+1):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
        for k, o in enumerate(O):
            m = o.evaluated_get(dg).matrix_world; q = m.to_quaternion(); M[f-1, k] = (*m.translation, *q)
    v = np.diff(M[:, :, 2], axis=0); golpes = []
    for k in range(len(O)):
        for f in range(1, N-1):
            if v[f-1, k] < -.10 and v[f, k] > v[f-1, k]*.35: golpes.append((f/30, float(min(1, -v[f-1, k]*3*P[k][2]/.1+.2)), k)); break
    os.makedirs(f'{AQUI}/tmp', exist_ok=True); np.savez(f'{AQUI}/tmp/fisica.npz', M=M, golpes=np.array(golpes))
    fin = M[-1, :, :3]; lejos = [k for k in range(len(O)) if np.hypot(*fin[k, :2]) > 6]; print('lejos', len(lejos)); fin = np.delete(fin, lejos, 0); print('piezas', len(O), 'altura del montón', fin[:, 2].max().round(2), 'radio', np.hypot(fin[:, 0], fin[:, 1]).max().round(2), 'golpes', len(golpes), 'de', min(g[0] for g in golpes).__round__(2), 'a', max(g[0] for g in golpes).__round__(2))
if __name__ == '__main__': simula()
