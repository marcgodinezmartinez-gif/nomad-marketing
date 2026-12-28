"""El arranque sin «montón» (28-dic): dos frases nuevas en el sitio de las de antes, sin mover el resto.
   «Montserrat está hecha de piedras de río.»   y   «Y todas esas piedras son Montserrat.»
   HF_HUB_OFFLINE=1 /opt/voz/.venv/bin/python arranque.py tomas      y después      $PY arranque.py cuadros <i> <de>      (los que cambian; el sonido y el MP4, como en montar.sh)
Rehacer el guion entero movería todos los tiempos y habría que repetir las fotos de la mesa (hora y media). Lo de antes: baja/*-montón*.wav y act/guion-montón.json."""
import sys, os, json, math, subprocess
AQ = os.path.dirname(os.path.abspath(__file__)); NUEVAS = {'n1': (.10, 1.13, 'Montserrat está hecha de piedras de río.'), 'n7': (25.72, 1.20, 'Y todas esas piedras son Montserrat.')}
if sys.argv[1] == 'tomas':
    import importlib.util as iu; e = iu.spec_from_file_location('al', AQ + '/../3d/guion.py'); al = iu.module_from_spec(e); e.loader.exec_module(al); from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4); g = json.load(open(AQ + '/act/guion-montón.json')); V = {v['id']: v for v in g['voz']}
    for q, (a, ritmo, txt) in NUEVAS.items():
        r = f'{AQ}/baja/{q}-r.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{AQ}/baja/{q}-hecha.wav', '-af', f'silenceremove=stop_periods=-1:stop_duration=0.26:stop_threshold=-42dB,atempo={ritmo}', r], check=True)
        W = al.palabras(m, r); P = txt.split(); X = al.alinea(P, W); dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', r], capture_output=True, text=True).stdout); ini = max(0, W[0][1] - .06); fin = min(dur, W[-1][2] + .16)
        V[q].update(a=a, ini=round(ini, 3), fin=round(fin, 3), w=[[p, round(a + x - ini, 3), round(a + y - ini, 3)] for p, (x, y) in zip(P, X)]); print(q, dur, 'acaba en', round(a + fin - ini, 2), V[q]['w'])
    json.dump(g, open(AQ + '/act/guion.json', 'w'), ensure_ascii=False); c = json.load(open(AQ + '/act/cuadros.json')); C = c['C']; d = lambda q, p: next(w[1] for w in V[q]['w'] if w[0] == p)
    C['a2'] = round(d('n1', 'de') - .04, 3); C['e2'] = round(d('n7', 'son') - .05, 3); L = c['L']; f = [i for i, h in enumerate(L) if h]
    for i in range(int(C['a2'] * 10), 29): L[i] = L[25]                                                    # las piedras de cerca, quietas
    for i in range(256, int(C['e2'] * 10) + 1): L[i] = L[255]                                                 # el montón de la mesa, hasta que sale la montaña
    c['T']['corona'] = C['e2'] - .2; json.dump(c, open(AQ + '/act/cuadros.json', 'w')); print(C['a2'], C['e2'], L[250:275])
else:
    import cv2, compone as c; i, n = int(sys.argv[2]), int(sys.argv[3]); L = [*range(0, math.ceil(c.C['b'] * 30) + 1), *range(770, math.ceil(c.C['f'] * 30) + 1)]
    for q in L[len(L) * i // n:len(L) * (i + 1) // n]: cv2.imwrite(f'{AQ}/f/{q:04d}.jpg', c.cuadro(q)[..., ::-1], [1, 95])
