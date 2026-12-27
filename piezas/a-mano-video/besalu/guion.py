"""El guion de Besalú y el momento de cada palabra. Sale act/guion.json.   PY=/opt/voz/.venv/bin/python  $PY guion.py
Lo mismo que ../parada/guion.py (Ronda), con el alineador de ../3d/guion.py. Las tomas (Kore, piezas/ia/voz.py) están en baja/ y no se guardan."""
import sys, os, json, subprocess
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/../3d')
from guion import palabras, alinea
RITMO = 1.15
# (toma, lo que se lee, silencio antes)
F = [('a', 'Este puente está torcido. Y lo hicieron a propósito.', .10),
     ('b', 'Es una parada con Nomad, en Besalú, a menos de dos horas de Barcelona. Te paras en el puente, justo antes de la torre.', .30),
     ('c', 'Todo el mundo mira la torre. Tú asómate y mira abajo. ¿Ves esas rocas? Ya estaban ahí. Son del río.', .28),
     ('d', 'Y los pilares se levantaron encima.', .22),
     ('e', 'Pero las rocas no están en línea recta. Así que el puente tampoco. Va de una a otra. Y por eso gira.', .32),
     ('f2', 'Hay un pilar que no pisa roca. Y en 2011 vieron que estaba moviendo, poquito a poco, el puente entero. Hubo que reforzarlo.', .40),
     ('g2', 'Así que no: no está mal hecho.', .30),
     ('h', 'Ahora cruza la torre y busca el baño judío. Lo encontraron por casualidad, en 1964.', .32),
     ('k', 'Guárdatelo para cuando vayas a Besalú. Y dime: ¿qué pueblo te cuento ahora?', .32)]
if __name__ == '__main__':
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
