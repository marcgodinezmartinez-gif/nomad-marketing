"""La mesa: la de ../valencia/escena.py con el callejero de Barcelona.   $PY escena.py <segundo> salida.png [alto] [muestras]   ·   $PY escena.py rinde <i> <de> [alto]
   $PY escena.py grupo <n> salida.png   ·   el grupo de espaldas, mirando hacia arriba, sin fondo: va delante de la foto y de las obras."""
import sys, os, math, time, importlib.util as iu
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); import camara as C
_e = iu.spec_from_file_location('escena_vlc', AQ + '/../valencia/escena.py'); E = iu.module_from_spec(_e); _e.loader.exec_module(E); M = E.M; bpy = E.bpy; E.AQ = AQ
from mathutils import Vector, Quaternion
_et = M.etiqueta; M.etiqueta = lambda t, *a, **k: _et('Sagrada Família', *a, **k)
E.tiempos = C.tiempos; E.RIT2 = [(a, d * 1.65) for a, d in E.RIT2]      # andan más despacio: les da tiempo a salir en el último plano
E.CAMINO[2] = ((-1.42, -.2), (-1.95, 2.3), (-.42, 3.45)); E.RIT2[2] = (0, 3.6 * 1.5)      # el rojo acaba por debajo del letrero: por el camino de Valencia, le tapaba la cabeza
def monta(t):
    E.monta(t)
    if t > 9: c = E.FIJO['c']; o, m = C.fuera(t); f = C.base(o, m)[2]; c.data.dof.focus_distance = (Vector((0, -.6, .27)) - Vector(o)).dot(Vector(f)); c.data.dof.aperture_fstop = 1.9      # al final, enfocado el móvil: se tiene que leer
FILA = [(-1.18, .10, .10), (-.60, -.16, .05), (.02, .06, .0), (.60, -.20, -.06), (1.17, .05, -.11)]; ORDEN = [2, 0, 4, 1, 3]
def grupo(n, sal, alto=1000):
    """De pie en el borde de arriba del mapa: por detrás no hay nada, y ahí va la foto."""
    M.vacia(); M.luz(); s = bpy.context.scene; s.render.film_transparent = True; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.split('.')[0] in 'mht']; b = M.B; M.B = AQ + '/baja/'; M.hoja(); M.B = b; Y = 13.25
    for i, k in enumerate(ORDEN):
        o = E.figura(k); x, y, g = FILA[i]; b = math.radians(10 + 3 * math.sin(k * 2.3)); w = math.sin(n * 1.57 + k * 1.9); o.location = (x, Y + y, M.alto(x, Y + y)); o.rotation_quaternion = Quaternion((0, 0, 1), g + .10 * w) @ Quaternion((0, 1, 0), .028 * math.sin(n * 1.57 + k)) @ Quaternion((1, 0, 0), b)      # echados hacia atrás: miran arriba
    d = bpy.data.cameras.new('c'); d.sensor_fit = 'HORIZONTAL'; d.sensor_width = 36; d.lens = 62; c = M.pon(bpy.data.objects.new('c', d)); s.camera = c; c.location = (.0, Y - 6.4, 1.95); c.rotation_euler = (Vector((0, Y, .50)) - c.location).to_track_quat('-Z', 'Y').to_euler(); d.dof.use_dof = True; d.dof.focus_distance = 6.5; d.dof.aperture_fstop = 1.1
    s.render.engine = 'CYCLES'; s.cycles.samples = 20; s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'; s.render.resolution_x, s.render.resolution_y = 1080, 760; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'; s.render.filepath = sal; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'grupo': grupo(int(a[2]), os.path.abspath(a[3]))
    elif a[1] == 'rinde':
        i, n, alto = int(a[2]), int(a[3]), int((a[4:] or [1280])[0]); d = f'{AQ}/baja/t{alto}'; os.makedirs(d, exist_ok=True); T = C.tiempos()[i::n]
        for q, t in enumerate(T):
            f = f'{d}/{round(t * 1000):05d}.png'
            if os.path.exists(f) and os.path.exists(f[:-4] + '-m.png'): continue
            if os.path.exists(f): monta(t); M.rinde(f + '.tmp.png', alto, 1); E.mascara(f[:-4] + '-m.png', alto); os.remove(f + '.tmp.png'); continue      # sólo le faltaba saber dónde se ve la pantalla
            t0 = time.time(); monta(t); M.rinde(f + '.tmp.png', alto, int(os.environ.get('SPP', 10)))
            E.mascara(f[:-4] + '-m.png', alto)
            os.replace(f + '.tmp.png', f); print(q + 1, 'de', len(T), t, round(time.time() - t0, 1), 's', flush=True)
    else: t0 = time.time(); t = float(a[1]); monta(t); M.rinde(os.path.abspath(a[2]), int((a[3:] or [640])[0]), int((a[4:] or [8])[0])); E.mascara(os.path.abspath(a[2])[:-4] + '-m.png', int((a[3:] or [640])[0])); print('segundos', round(time.time() - t0, 1))
