"""El guion de la Sagrada Família, en inglés, y el momento de cada palabra. Sale act/guion.json.   PY=/opt/voz/.venv/bin/python  HF_HUB_OFFLINE=1 $PY guion.py
Lo mismo que ../valencia/guion.py. Las tomas (Kore, piezas/ia/voz.py) están en baja/ y no se guardan."""
import sys, os, json, subprocess, re
AQ = os.path.dirname(os.path.abspath(__file__)); RITMO = dict(v1=1.12, v2=1.24, vn=1.08, v3=1.20, v4=1.14, v5=1.15, v6=1.15, v8=1.12, v9=1.12, v10=1.12)      # lo que va más viva cada toma: las cifras las dice despacio
# (toma, lo que se lee, silencio antes). La voz dice las cifras con palabras
F = [('v1', 'Look up. This church had no building permit.', .10),
     ('v2', 'For 137 years.', .14),
     ('vn', "I'm Nomad, the audio guide on your phone.", .30),
     ('v4', '1882: they lay the first stone.', .95),
     ('v5', "1885: they ask the town hall for a permit. There's no record of an answer.", .26),
     ('v6', '1926: Gaudí dies. Still no permit.', .34),
     ('v3', '2019: the city finally signs.', .34),
     ('v8', "And today, it's the tallest church in the world.", .50),
     ('v9', 'Nomad is the app that tells you the story while you walk.', .55),
     ('v10', 'Pick a place and press play. The first stops are free.', .30)]
if __name__ == '__main__':
    import importlib.util as iu; e = iu.spec_from_file_location('alineador', AQ + '/../3d/guion.py'); g = iu.module_from_spec(e); e.loader.exec_module(g); import inspect
    src = inspect.getsource(g.palabras).replace("language='es'", "language='en'"); exec(src, g.__dict__); palabras, alinea = g.palabras, g.alinea; os.makedirs(AQ + '/act', exist_ok=True)
    from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4); t = 0; V = []
    for q, txt, sil in F:
        r = f'{AQ}/baja/{q}-r.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{AQ}/baja/{q}.wav', '-af', f'silenceremove=stop_periods=-1:stop_duration=0.26:stop_threshold=-42dB,atempo={RITMO[q]}', r], check=True)
        W = palabras(m, r); P = txt.split(); T = alinea(P, W); ini = max(0, W[0][1] - .06); fin = W[-1][2] + .16; a = t + sil
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', r], capture_output=True, text=True).stdout)
        if dur > fin: T[-1] = (T[-1][0], dur - .08); fin = dur
        V.append({'id': q, 'a': round(a, 3), 'ini': round(ini, 3), 'fin': round(fin, 3), 'w': [[p, round(a + x - ini, 3), round(a + y - ini, 3)] for p, (x, y) in zip(P, T)]}); t = a + fin - ini - .1
        print(q, round(a, 2), ' '.join(f'{w[0]}@{w[1]:.2f}' for w in V[-1]['w']), '|', ' '.join(w[0] for w in W))
    json.dump({'fin': round(t + 1.6, 2), 'voz': V}, open(f'{AQ}/act/guion.json', 'w'), ensure_ascii=False); print('fin', round(t + 1.6, 2))
