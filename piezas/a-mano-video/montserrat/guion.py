"""El guion de Montserrat y el momento de cada palabra. Sale act/guion.json.   PY=/opt/voz/.venv/bin/python  HF_HUB_OFFLINE=1 $PY guion.py
Lo mismo que ../besalu/guion.py. Las tomas (Kore, piezas/ia/voz.py) están en baja/ y no se guardan."""
import sys, os, json, subprocess
AQ = os.path.dirname(os.path.abspath(__file__)); RITMO = 1.13
# (toma, lo que se lee, silencio antes)
F = [('a', 'Montserrat está hecha con otras montañas. Y esas montañas ya no existen.', .10),
     ('b', 'Es una parada con Nomad, muy cerca de Barcelona.', .30),
     ('c', 'Hace unos cuarenta millones de años, el mapa estaba al revés. Aquí llegaba el mar. Y las montañas estaban ahí, donde hoy está el Mediterráneo.', .34),
     ('d', 'Los ríos las fueron deshaciendo. Arrastraban las piedras y las dejaban aquí, en la orilla. Y con el tiempo, se pegaron.', .34),
     ('e', 'Después el mar se secó. Y el agua y el hielo fueron tallando las agujas.', .34),
     ('f', 'Cuando vayas, busca el camino de los Degotalls. Sale del monasterio y va pegado a la pared.', .36),
     ('g2', 'Acércate y mira bien la roca: son cantos rodados. Piedras de río.', .28),
     ('h3', 'Guárdatelo para cuando vayas. ¿Qué sitio te cuento ahora?', .36)]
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
