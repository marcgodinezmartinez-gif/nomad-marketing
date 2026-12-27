"""La voz y los sonidos de Montserrat, atados a las palabras.   python3 sonido.py   ·   sale mezcla.wav
Como ../besalu/sonido.py. Los sonidos son grabaciones de Mixkit (licencia gratuita) y se bajan a ../3d/baja/s."""
import sys, os, json, subprocess; import numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/..'); from comun import Mezcla
D = AQ + '/../3d/baja/s'; os.makedirs(D, exist_ok=True)
for i in (756, 1105, 1195, 1198, 1208, 1489, 1530, 2358, 2369, 2380, 2393, 3141, 3019, 400):
    if not os.path.exists(f'{D}/{i}.mp3'): subprocess.run(['curl', '-sfL', '-o', f'{D}/{i}.mp3', f'https://assets.mixkit.co/active_storage/sfx/{i}/{i}-preview.mp3'], check=True)
G = json.load(open(AQ + '/act/guion.json')); J = json.load(open(AQ + '/act/cuadros.json')); C, T = J['C'], J['T']; M = Mezcla(G['fin'], [D]); P = M.pon; R = np.random.RandomState(8)
def en(i, p=None): v = next(q for q in G['voz'] if q['id'] == i); return v['a'] if p is None else next(w for w in v['w'] if w[0].startswith(p))[1]
def dura(y, a, d, g, ent=.3, sal=.5, o=0): y = M.son(y); y = np.tile(y, 1 + int((o + d) * M.SR / len(y)))[int(o * M.SR):int((o + d) * M.SR)].copy(); n = len(y); t = np.arange(n) / M.SR; P((y * np.clip(t / ent, 0, 1) * np.clip((d - t) / sal, 0, 1)).astype(np.float32), a, g)
def grave(i, k): y = M.son(i); return np.interp(np.arange(0, len(y), k), np.arange(len(y)), y).astype(np.float32)
toc = lambda a, g=.2: P(1105, a, g); paso = lambda a, g=.2: P(1489, a, g)
def piedra(a, g): P(grave(3141, R.uniform(.75, 1.5))[:int(.22 * M.SR)], a, g * R.uniform(.6, 1.1))
dura(1208, 0, C['a2'], .06, .1, .1); dura(1208, C['b'], C['c'] - C['b'], .06, .1, .2, 3); dura(3019, C['b'], C['c'] - C['b'], .07, .1, .2, 1)      # la calle y el cremallera
for j in range(9): piedra(C['a2'] + .02 + .09 * j, .26 - .02 * j)                                            # las piedras del gancho
P(2380, C['c'] + .04, .12); P(1105, T['quita'] + .05, .26); dura(2369, T['quita'] + .1, .5, .10, .05, .2)     # Montserrat se quita del mapa
for j in range(24): piedra(T['suben'] + 1.5 * j / 24, .24)                                                   # las montañas, piedra a piedra
for k in range(2): dura(2369, T['lana'] + .35 * k, .6, .07, .05, .2, .3 * k)
b = T['barro'] - T['bajan'] - .4
for j in range(56): u = j / 56; piedra(T['bajan'] + .15 + b * u, .13 + .08 * np.sin(np.pi * u))              # río abajo
dura(1198, T['bajan'], b, .05, .5, .6)
for j in range(4): P(grave(2299 if os.path.exists(D + '/2299.mp3') else 756, .8)[:int(.3 * M.SR)], T['barro'] + .2 * j, .10)
P(grave(756, .7), en('n6', 'pegaron') - .05, .22); P(1105, T['corona'] + .2, .34)                            # se pegan, y el alfiler
P(grave(756, .7), C['e2'], .24); dura(1208, C['e2'], C['h'] - C['e2'], .06, .1, .2, 5)
paso(en('n8', 'Acércate') + .10, .16); paso(en('n8', 'verás') - .10, .16)
for j in range(3): piedra(en('n8', 'piedras') + .11 * j, .24)
P(2369, T['movil'], .10); P(grave(756, .9), T['movil'] + .42, .20); P(1105, T['suena'], .16); P(1530, en('n9', '¿Qué') - .05, .08)      # el móvil encima del mapa
S = M.x.copy(); M.x[:] = 0
for v in G['voz']: M.voz(f"{AQ}/baja/{v['id']}-r.wav", v['ini'], v['fin'], v['a'], .60)
e = np.abs(M.x); k = int(.12 * M.SR); e = np.convolve(np.pad(e, (k, k)), np.ones(k) / k, 'same')[k:-k]; M.x += S * (1 - .45 * np.clip(e / .06, 0, 1)); M.guarda(AQ + '/mezcla.wav')
