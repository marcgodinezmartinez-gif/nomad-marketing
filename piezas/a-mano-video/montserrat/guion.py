"""El guion de Montserrat y el momento de cada palabra. Sale act/guion.json.   PY=/opt/voz/.venv/bin/python  HF_HUB_OFFLINE=1 $PY guion.py
Lo mismo que ../besalu/guion.py. Las tomas (Kore, piezas/ia/voz.py) están en baja/ y no se guardan."""
import sys, os, json, subprocess
AQ = os.path.dirname(os.path.abspath(__file__)); RITMO = 1.13
# (toma, lo que se lee, silencio antes)
F = [('n1', 'Montserrat es un montón de piedras de río.', .10),
     ('n2', 'Soy la audioguía de Nomad. Y hoy paramos aquí, muy cerca de Barcelona.', .30),
     ('n3', 'Hace cuarenta millones de años, esta montaña no existía.', .34),
     ('n4', 'Había otras, ahí. Donde hoy está el mar.', .26),
     ('n5', 'De esas montañas bajaba un río que arrastraba piedras. Y las iba dejando aquí, unas encima de otras.', .30),
     ('n6', 'Así, durante millones de años. Hasta que se pegaron, como el cemento.', .30),
     ('n7', 'Y ese montón de piedras es Montserrat.', .30),
     ('n8', 'Cuando vayas, compruébalo. Del monasterio sale un paseo fácil, pegado a la pared. Acércate, y verás las piedras.', .34),
     ('n9', 'Así son las guías de Nomad: tú paseas, y yo te cuento lo que ves. ¿Qué sitio te cuento ahora?', .95)]
if __name__ == '__main__':
    import importlib.util as iu; e = iu.spec_from_file_location('alineador', AQ + '/../3d/guion.py'); g = iu.module_from_spec(e); e.loader.exec_module(g); palabras, alinea = g.palabras, g.alinea; os.makedirs(AQ + '/act', exist_ok=True)
    from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4); t = 0; V = []
    for q, txt, sil in F:
        r = f'{AQ}/baja/{q}-r.wav'
        # los silencios de dentro, a 0,26 s como mucho; y un poco más viva
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{AQ}/baja/{q}.wav', '-af', f'silenceremove=stop_periods=-1:stop_duration=0.26:stop_threshold=-42dB,atempo={RITMO}', r], check=True)
        W = palabras(m, r); P = txt.split(); T = alinea(P, W); ini = max(0, W[0][1] - .06); fin = W[-1][2] + .16; a = t + sil
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', r], capture_output=True, text=True).stdout)
        if dur > fin: T[-1] = (T[-1][0], dur - .08); fin = dur      # Whisper cortaba «1964» por la mitad: la toma se oye entera
        V.append({'id': q, 'a': round(a, 3), 'ini': round(ini, 3), 'fin': round(fin, 3), 'w': [[p, round(a + x - ini, 3), round(a + y - ini, 3)] for p, (x, y) in zip(P, T)]}); t = a + fin - ini - .1
        print(q, round(a, 2), ' '.join(f'{w[0]}@{w[1]:.2f}' for w in V[-1]['w']), '|', ' '.join(w[0] for w in W))
    json.dump({'fin': round(t + 2.6, 2), 'voz': V}, open(f'{AQ}/act/guion.json', 'w'), ensure_ascii=False); print('fin', round(t + 2.6, 2))
