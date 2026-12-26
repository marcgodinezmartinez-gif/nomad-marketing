"""El guion de una parada y el momento de cada palabra. Sale act/guion.json.   PY=/opt/voz/.venv/bin/python  $PY guion.py
Usa el alineador de ../3d/guion.py. Las tomas de voz (Kore, piezas/ia/voz.py) están en baja/ y no se guardan."""
import sys, os, json, subprocess
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/../3d')
from guion import palabras, alinea
RITMO = 1.15
# (toma, lo que se lee, silencio antes)
F = [('a', 'En esta foto hay dos puentes. Y uno se cayó.', .10),
     ('b2', 'Es una parada con Nomad, en Ronda. Te pones en el mirador de Aldehuela, donde todo el mundo se hace la foto.', .30),
     ('c', 'Y ahora mira donde nadie mira: a la derecha, debajo de las terrazas. ¿Ves ese trozo de arco que no lleva a ninguna parte?', .25),
     ('e', 'Es lo que queda del primer puente. Un solo arco, de lado a lado del Tajo. En 1735 presumían de que era el mayor de Europa. Lo hicieron en ocho meses.', .35),
     ('f', 'Y se hundió.', .45),
     ('g', 'Por eso el de ahora es así. Fíjate en el arco: no llega ni a la mitad del otro. Todo lo demás es piedra, hasta el río, 98 metros más abajo.', 1.9),
     ('h2', 'Y parece que sale de la roca. Normal: es la misma piedra. La subieron desde el fondo del Tajo.', .30),
     ('i', 'Tardaron más de treinta años. Pero éste no se ha movido.', .30),
     ('j', '¿Y esa ventana? Era una cárcel. Hoy se puede entrar.', .35),
     ('k', 'Guárdatelo para cuando vayas a Ronda. Y dime: ¿qué pueblo te cuento ahora?', .35)]
if __name__ == '__main__':
    from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=6); t = 0; V = []
    for q, txt, sil in F:
        r = f'{AQ}/baja/{q}-r.wav'
        # los silencios de dentro, a 0,26 s como mucho; y un poco más viva
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{AQ}/baja/{q}.wav', '-af', f'silenceremove=stop_periods=-1:stop_duration=0.26:stop_threshold=-42dB,atempo={RITMO}', r], check=True)
        W = palabras(m, r); P = txt.split(); T = alinea(P, W); ini = max(0, W[0][1] - .06); fin = W[-1][2] + .16; a = t + sil
        V.append({'id': q, 'a': round(a, 3), 'ini': round(ini, 3), 'fin': round(fin, 3), 'w': [[p, round(a + x - ini, 3), round(a + y - ini, 3)] for p, (x, y) in zip(P, T)]}); t = a + fin - ini - .1
        print(q, round(a, 2), ' '.join(f'{w[0]}@{w[1]:.2f}' for w in V[-1]['w']), '|', ' '.join(w[0] for w in W))
    json.dump({'fin': round(t + 2.6, 2), 'voz': V}, open(f'{AQ}/act/guion.json', 'w'), ensure_ascii=False); print('fin', round(t + 2.6, 2))
