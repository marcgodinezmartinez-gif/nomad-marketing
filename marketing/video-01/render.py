"""Uso: python render.py <escena> <instantes separados por comas | ini:fin> [--alto 1536] [--spp 9] [--dir tmp/f]
Los fotogramas se numeran con el tiempo del vídeo entero (30 por segundo) y se saltan los que ya existen."""
import sys, os, time, argparse, shutil, bpy
import papel
from papel import AQUI
p = argparse.ArgumentParser(); p.add_argument('escena'); p.add_argument('cuando'); p.add_argument('--alto', type=int, default=1536); p.add_argument('--spp', type=int, default=9); p.add_argument('--dir', default=f'{AQUI}/tmp/f'); p.add_argument('--hilos', type=int, default=0); p.add_argument('--ancho', type=float, default=0); p.add_argument('--otra', action='store_true')
a = p.parse_args(); mod = __import__(a.escena); C = {k.lower(): v for k, v in vars(mod).items() if isinstance(v, type) and getattr(v, '__module__', '') == a.escena}[a.escena]
t0 = time.time(); e = C(); sc = bpy.context.scene; r = sc.render; r.resolution_y = a.alto; r.resolution_x = round(a.alto*9/16/2)*2; r.resolution_percentage = 100; sc.cycles.samples = a.spp; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96; sc.cycles.denoising_prefilter = 'FAST'; sc.cycles.denoising_quality = 'BALANCED'
if a.escena == 'ciudad' and a.ancho: r.resolution_x = round(a.alto*a.ancho); e.cam.data.sensor_fit = 'VERTICAL'; e.cam.data.sensor_height = 36
if a.hilos: r.threads_mode = 'FIXED'; r.threads = a.hilos
if ':' in a.cuando: i, f = a.cuando.split(':'); fr = range(round(float(i)*30), round(float(f)*30))
else: fr = [round(float(x)*30) for x in a.cuando.split(',')]
os.makedirs(a.dir, exist_ok=True); print('montada en', round(time.time()-t0, 1), 's,', len(bpy.data.objects), 'objetos', flush=True); n = 0; t0 = time.time()
for k in fr:
    ruta = f'{a.dir}/{k:04d}.jpg'
    if os.path.exists(ruta) and not a.otra: continue
    if hasattr(e, 'igual') and e.igual(k) and os.path.exists(f'{a.dir}/{k-1:04d}.jpg'): shutil.copy(f'{a.dir}/{k-1:04d}.jpg', ruta); continue
    sc.cycles.seed = k; e.pose(k/30); r.filepath = ruta; bpy.ops.render.render(write_still=True); n += 1
print(n, 'fotogramas,', round((time.time()-t0)/max(1, n), 1), 's cada uno', flush=True)
