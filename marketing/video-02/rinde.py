"""Uso: python rinde.py paris|calle ini:fin i n [alto] [muestras]   fotogramas a tmp/f-<escena>/NNNN.jpg (30 por segundo, los que falten)
       python rinde.py movil                                       las piezas del móvil: fondo, mano y pulgar, y dónde cae la pantalla
Desde que ella se para, en la calle sólo se repinta la franja donde pasa algo."""
import sys, os, json, time; from escenas import *
e, *q = sys.argv[1:]
def prepara(H, spp):
    sc = bpy.context.scene; r = sc.render; r.resolution_y = H; r.resolution_x = H*9//16; sc.cycles.samples = spp; sc.cycles.denoising_prefilter = 'ACCURATE'; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 97; return sc, r
if e == 'movil':
    from bpy_extras.object_utils import world_to_camera_view as wv
    m = Movil(); sc, r = prepara(int((q or [1920])[0]), int((q+[0, 16])[1] or 16)); m.pose(2.5); d = f'{AQ}/tmp/movil'; os.makedirs(d, exist_ok=True); bpy.context.view_layer.update(); w, h = m.wh; H = r.resolution_y; W = r.resolution_x
    todo = list(m.g.children_recursive); luces = [o for o in bpy.data.objects if o.type in ('LIGHT', 'CAMERA')]
    P = [m.g.matrix_world @ Vector((x, -.0215, z)) for x, z in ((-w/2, h/2), (w/2, h/2), (w/2, -h/2), (-w/2, -h/2), (-.20, -.345), (-.10, -.178))]; json.dump([[round(v.x*W, 2), round((1-v.y)*H, 2)] for v in (wv(sc, sc.camera, p) for p in P)], open(d+'/pantalla.json', 'w'))
    def pinta(n, ver, png=True):
        for o in bpy.data.objects: 
            if o.type not in ('LIGHT', 'CAMERA', 'EMPTY'): o.hide_render = o not in ver
        r.film_transparent = png; r.image_settings.file_format = 'PNG' if png else 'JPEG'; r.image_settings.color_mode = 'RGBA' if png else 'RGB'; sc.camera.data.dof.use_dof = not png; r.filepath = f'{d}/{n}.{"png" if png else "jpg"}'; bpy.ops.render.render(write_still=True)
    pinta('mano', [o for o in todo if o not in m.dedo]); pinta('pulgar', m.dedo); pinta('fondo', [o for o in bpy.data.objects if o not in todo], False); sys.exit()
(a, b), i, n = map(float, q[0].split(':')), int(q[1]), int(q[2]); H, spp = int((q+['1920'])[3] if len(q) > 3 else 1920), int(q[4]) if len(q) > 4 else 8; E = dict(paris=Paris, calle=Calle)[e](); sc, r = prepara(H, spp); d = f'{AQ}/tmp/f-{e}'+('' if H == 1920 else f'-{H}'); os.makedirs(d, exist_ok=True); t0 = time.time(); c = 0
if H == 1920 and e == 'calle': r.resolution_y, r.resolution_x = 1600, 900      # se amplía al montar: un tercio menos de espera y no se nota
for k in range(round(a*30), round(b*30))[i::n]:
    f = f'{d}/{k:04d}.jpg'
    if os.path.exists(f): continue
    E.pose(k/30); r.filepath = f; r.use_border = e == 'calle' and k > 30*(E.PARA+1.0) or e == 'paris' and k > 0
    if e == 'calle': r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = 0, 1, .06, 1 if E.CARTA <= k/30 < E.CARTA+.5 else .60 if k < 312 else .52      # el bocadillo, al salir, se pasa de tamaño
    else: r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = 0, 1, .10, .52
    bpy.ops.render.render(write_still=True); c += 1
print(e, c, 'fotogramas,', round((time.time()-t0)/max(1, c), 1), 's cada uno')
