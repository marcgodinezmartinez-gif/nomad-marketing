# LA SERIE «48 HORAS EN…» (nomad-marketing#24): un reel por ciudad, hecho con el mismo molde.
#
# Cada ciudad es una carpeta de historias-animadas (48h-paris, 48h-londres) con su escenas.json: los textos de
# cada plano, sus cortes, sus fondos y sus tomas de la app. Este guion hace lo demás:
#
#   python3 -I hacer.py <carpeta> html             escribe <carpeta>/index.html desde escenas.json
#   FONDOS=<dir> python3 -I hacer.py <carpeta> fondos
#        corta los fondos de sus originales (vídeos de Mixkit y fotos de Commons, que no están en el repo)
#        a 1080 x 1920 y los deja en <carpeta>/assets/fondos/
#   METRAJE=<dir> python3 -I hacer.py <carpeta> tomas
#        corta las tomas de la app de las grabaciones del simulador (capturas/reel-48h.sh del repo de la app)
#        y las deja en <carpeta>/assets/tomas/, como cortar-tomas.py de puente-cerdanya
#
# El molde es el de puente-cerdanya («un día de viaje»): detrás una imagen, arriba la etiqueta y la frase, y
# el móvil con la app grabada. Dos cambios, del guion de la serie (piezas/48-horas/*/GUION.md):
#   - el móvil está desde el primer fotograma, con el plan quieto: el gancho es el resultado;
#   - el cierre no nombra tiendas: ni insignias ni líneas de marcas.
# SIN VOZ NI MÚSICA (decisión del dueño, 19-dic): la música se elige en Instagram, y la frase de la audioguía
# sale escrita, palabra a palabra.
import html, json, os, re, shutil, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) < 3:
    sys.exit('uso: python3 -I hacer.py <carpeta> html|fondos|tomas')
P = os.path.normpath(sys.argv[1] if os.path.isabs(sys.argv[1]) else os.path.join(AQUI, '..', sys.argv[1]))
ORDEN = sys.argv[2]
E = json.load(open(os.path.join(P, 'escenas.json'), encoding='utf-8'))
C = E['cortes']
ANCHO, ALTO_MOVIL = 680, 1300


def esc(t):
    return html.escape(t, quote=False).replace('€', '&euro;')


def de_a(plano):
    """Los segundos en que empieza y acaba un plano, por su nombre de corte."""
    return C[plano['de']], C[plano['a']]


def hacer_html():
    planos = E['planos']
    capas = []      # los fondos, en orden: el último pintado encima
    textos = []
    tomas = []
    for k, pl in enumerate(planos):
        t0, t1 = de_a(pl)
        f = E['fondos'][pl['fondo']]
        src = f"assets/fondos/{pl['fondo']}.{'mp4' if f['tipo'] == 'video' else 'jpg'}"
        if f['tipo'] == 'video':
            capas.append(f'        <video id="f-{pl["id"]}" class="foto clip" src="{src}" data-start="{t0}" '
                         f'data-duration="{round(t1 - t0, 3)}" muted playsinline></video>')
        else:
            capas.append(f'        <img id="f-{pl["id"]}" class="foto" src="{src}" alt="" />')
        if pl.get('etiqueta'):
            textos.append(f'        <p id="h-{pl["id"]}" class="hora sans">{esc(pl["etiqueta"])}</p>')
        if pl.get('titulo'):
            a, b = pl['titulo']
            clase = 'dt' + (' chico' if pl.get('chico') else '')
            textos.append(f'        <p id="t-{pl["id"]}-a" class="{clase} a serif">{esc(a)}</p>')
            textos.append(f'        <p id="t-{pl["id"]}-b" class="{clase} b serif">{esc(b)}</p>')
        if pl.get('dato'):
            textos.append(f'        <p id="d-{pl["id"]}" class="dato sans">{esc(pl["dato"])}</p>')
        if pl.get('pie'):
            textos.append(f'        <p id="p-{pl["id"]}" class="pie sans">{esc(pl["pie"])}</p>')
        if pl.get('cita'):
            textos.append(f'        <p id="q-rotulo" class="sans">La audiogu&iacute;a</p>')
            for j, linea in enumerate(pl['cita']):
                spans = ' '.join(f'<span>{esc(w)}</span>' for w in linea.split())
                textos.append(f'        <p id="q-{j}" class="q sans" style="top: {448 + 64 * j}px;">{spans}</p>')
    for t in E['tomas']:
        t0, t1 = C[t['de']], C[t['a']]
        tomas.append(f'          <video id="toma-{t["id"]}" class="toma clip" src="assets/tomas/{t["id"]}.mp4" '
                     f'data-start="{t0}" data-duration="{round(t1 - t0, 3)}" muted playsinline></video>')
    G = E['gancho']
    cierre = E['cierre']
    datos = {'planos': [{'id': p['id'], 'de': C[p['de']], 'a': C[p['a']], 'etiqueta': bool(p.get('etiqueta')),
                         'titulo': bool(p.get('titulo')), 'dato': bool(p.get('dato')), 'pie': bool(p.get('pie')),
                         'cita': bool(p.get('cita')), 'tipo': E['fondos'][p['fondo']]['tipo']} for p in planos],
             'tomas': [{'id': t['id'], 'de': C[t['de']], 'a': C[t['a']]} for t in E['tomas']],
             'cortes': C}
    h = PLANTILLA
    for k, v in {
        '__TITULO__': esc(E['titulo']), '__ID__': E['id'], '__FIN__': str(C['fin']),
        '__FIRMA__': esc(E['firma']), '__G1__': esc(G[0]), '__G2__': esc(G[1]), '__G3__': esc(G[2]),
        '__CAPAS__': '\n'.join(capas), '__TEXTOS__': '\n'.join(textos), '__TOMAS__': '\n'.join(tomas),
        '__C1__': esc(cierre[0]), '__C2__': esc(cierre[1]), '__C3__': esc(cierre[2]), '__C4__': esc(cierre[3]),
        '__DATOS__': json.dumps(datos, ensure_ascii=False),
    }.items():
        h = h.replace(k, v)
    open(os.path.join(P, 'index.html'), 'w', encoding='utf-8').write(h)
    os.makedirs(os.path.join(P, 'assets'), exist_ok=True)
    molde = os.path.join(AQUI, '..', 'puente-cerdanya', 'assets')
    for f in ('gsap.min.js', 'icono-app.png'):
        if not os.path.exists(os.path.join(P, 'assets', f)):
            shutil.copy(os.path.join(molde, f), os.path.join(P, 'assets', f))
    print(f'{P}/index.html: {len(planos)} planos y {len(tomas)} tomas, {C["fin"]} s')


def hacer_fondos():
    origen = os.environ.get('FONDOS') or sys.exit('falta FONDOS=<carpeta con los originales>')
    os.makedirs(os.path.join(P, 'assets', 'fondos'), exist_ok=True)
    for pl in E['planos']:
        f = E['fondos'][pl['fondo']]
        t0, t1 = de_a(pl)
        dur = round(t1 - t0, 3)
        src = os.path.join(origen, f['fuente'])
        if f['fuente'] == 'PENDIENTE' or not os.path.exists(src):
            print(f"fondo {pl['fondo']}: SIN FUENTE ({f['fuente']}), no se corta")
            continue
        if f['tipo'] == 'video':
            sal = os.path.join(P, 'assets', 'fondos', f"{pl['fondo']}.mp4")
            # Del 1920 x 1080 se corta una franja vertical de 9:16 (607 px) centrada en `x` (0 a 1) y se lleva a
            # 1080 x 1920. `desde` es el segundo del original en que empieza, y `vel`, la velocidad (1 si falta).
            vel = f.get('vel', 1)
            ancho = 607
            x = max(0, min(1920 - ancho, round(1920 * f['x'] - ancho / 2)))
            # Un fondo que dos planos usan seguidos (el gancho) se corta una vez, con lo que duran los dos.
            dur = f.get('dura', dur)
            grafo = (f"fps=30,setpts=PTS/{vel},crop={ancho}:1080:{x}:0,scale=1080:1920:flags=lanczos,"
                     f"eq=saturation={f.get('saturacion', 1)}")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(f.get('desde', 0)), '-i', src, '-vf', grafo, '-an',
                            '-t', f'{dur:.3f}', '-c:v', 'libx264', '-crf', '22', '-preset', 'slow', '-pix_fmt', 'yuv420p',
                            '-movflags', '+faststart', sal], check=True)
        else:
            from PIL import Image
            sal = os.path.join(P, 'assets', 'fondos', f"{pl['fondo']}.jpg")
            im = Image.open(src).convert('RGB')
            w, h = im.size
            # La franja de 9:16 más alta que cabe, centrada en `x`, y a 1080 x 1920.
            cw = min(w, round(h * 9 / 16)); ch = round(cw * 16 / 9)
            cx = max(0, min(w - cw, round(w * f['x'] - cw / 2)))
            cy = max(0, min(h - ch, round(h * f.get('y', 0.5) - ch / 2)))
            im.crop((cx, cy, cx + cw, cy + ch)).resize((1080, 1920), Image.LANCZOS).save(sal, quality=88, optimize=True)
        print(f"fondo {pl['fondo']}: {sal}")


def hacer_tomas():
    M = os.environ.get('METRAJE') or sys.exit('falta METRAJE=<carpeta con recorrido-48h-*.mp4>')
    os.makedirs(os.path.join(P, 'assets', 'tomas'), exist_ok=True)
    for t in E['tomas']:
        dur = round(C[t['a']] - C[t['de']], 3)
        fuente = sum(s[1] - s[0] for s in t['trozos'])
        vel = fuente / dur
        if not 0.6 <= vel <= 2.0:
            print(f"OJO {t['id']}: {fuente:.2f} s de grabación en {dur:.2f} s de vídeo es {vel:.2f}x")
        f = os.path.join(M, t['fichero'])
        alto_fuente = min(2622 - t['y0'], int(ALTO_MOVIL * 1206 / ANCHO))
        alto_fuente -= alto_fuente % 2
        alto = int(alto_fuente * ANCHO / 1206); alto -= alto % 2
        n = len(t['trozos'])
        # Los `trozos` son segundos de la grabación pasada a 30 fps. Para elegirlos, mira la grabación pasada así
        # (ffmpeg -i <rec> -vf fps=30 …), no con `-ss` sobre el original: el 19-dic los dos relojes se separaban
        # unos 10 s en el plan de París, por la espera quieta del principio.
        # Las grabaciones del simulador sólo guardan un fotograma cuando la pantalla cambia: se pasan antes a 30
        # por segundo, o un trozo que empieza con la pantalla quieta pierde esa espera (cortar-tomas.py).
        fijo = f"[0:v]fps=30,split={n}" + ''.join(f'[s{i}]' for i in range(n)) + ';'
        partes = fijo + ''.join(f"[s{i}]trim=start={s[0]}:end={s[1]},setpts=PTS-STARTPTS[p{i}];" for i, s in enumerate(t['trozos']))
        junta = ''.join(f'[p{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[j];'
        grafo = partes + junta + f"[j]crop=1206:{alto_fuente}:0:{t['y0']},scale={ANCHO}:{alto}:flags=lanczos,setpts=PTS/{vel:.6f},fps=30[v]"
        sal = os.path.join(P, 'assets', 'tomas', f"{t['id']}.mp4")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-filter_complex', grafo, '-map', '[v]', '-an', '-t', f'{dur:.3f}',
                        '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sal], check=True)
        print(f"toma {t['id']}: {n} trozo(s), {fuente:.2f} s a {vel:.2f}x en {dur:.2f} s, desde y={t['y0']}")


PLANTILLA = open(os.path.join(AQUI, 'plantilla.html'), encoding='utf-8').read()
{'html': hacer_html, 'fondos': hacer_fondos, 'tomas': hacer_tomas}[ORDEN]()
