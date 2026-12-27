"""La voz y los sonidos de Besalú, atados a las palabras.   python3 sonido.py   ·   sale mezcla.wav
Como ../parada/sonido.py (Ronda). Los sonidos son de Mixkit (licencia gratuita) y se bajan a ../3d/baja/s."""
import sys, os, json, subprocess; import numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/..'); from comun import Mezcla
D = AQ + '/../3d/baja/s'; os.makedirs(D, exist_ok=True)
for i in (756, 1105, 1113, 1195, 1198, 1208, 1489, 1530, 2299, 2368, 2369, 3141):
    if not os.path.exists(f'{D}/{i}.mp3'): subprocess.run(['curl', '-sfL', '-o', f'{D}/{i}.mp3', f'https://assets.mixkit.co/active_storage/sfx/{i}/{i}-preview.mp3'], check=True)
G = json.load(open(AQ + '/act/guion.json')); M = Mezcla(G['fin'], [D]); P = M.pon
def en(i, p=None): v = next(q for q in G['voz'] if q['id'] == i); return v['a'] if p is None else next(w for w in v['w'] if w[0].startswith(p))[1]
def fin(i): v = next(q for q in G['voz'] if q['id'] == i); return v['a'] + v['fin'] - v['ini']
def dura(y, a, d, g, ent=.3, sal=.5, o=0): y = M.son(y); y = np.tile(y, 1 + int((o + d) * M.SR / len(y)))[int(o * M.SR):int((o + d) * M.SR)].copy(); n = len(y); t = np.arange(n) / M.SR; P((y * np.clip(t / ent, 0, 1) * np.clip((d - t) / sal, 0, 1)).astype(np.float32), a, g)
def grave(i, k): y = M.son(i); return np.interp(np.arange(0, len(y), k), np.arange(len(y)), y).astype(np.float32)
raya = lambda a, d, g=.13: P(M.trozo(2368 if d > .5 else 2369, d, (a * 7) % 1), a, g); paso = lambda a, g=.24: P(1489, a, g); toc = lambda a, g=.2: P(1105, a, g)
dura(1208, 0, G['fin'], .04, .2, 1.2); dura(1195, en('c', 'abajo') - .5, fin('f2') - en('c', 'abajo'), .06, .9, .9, 2)      # la calle, y el río al asomarse
raya(.15, 1.1, .15); toc(en('a', 'lo') - .02, .2); P(grave(756, .7), en('a', 'a') - .02, .24)
paso(en('b') - .26); toc(en('b') + .02, .24); toc(en('b', 'Te') - .1, .2); raya(en('b', 'justo') - .1, .4, .15); toc(en('b', 'antes'), .2)
raya(en('c', 'mira') - .1, .35); paso(en('c', 'Tú') + .15, .26); raya(en('c', '¿Ves') - .1, .6, .16); raya(en('c', '¿Ves') + .35, .4); toc(en('c', 'Ya') - .05, .2); toc(en('c', 'Son') - .05, .2); dura(1198, en('c', 'Son') - .2, 1.3, .05)
paso(en('d') - .24); raya(en('d') - .02, .75, .15); toc(en('d') + .4, .2); raya(en('d', 'levantaron') - .1, .6, .15)
for j in range(4): P(grave(3141, .7 + .05 * j), en('d', 'levantaron') + j * .16, .18)                                       # piedra sobre piedra
paso(en('e') - .1, .2)
for j in range(4): P(grave(3141, .85 + .06 * j), en('e', 'rocas') - .1 + j * .09 + .06, .22)                                  # caen las rocas en el papel
raya(en('e', 'línea') - .15, .5, .15); raya(en('e', 'tampoco') - .1, .16, .2); raya(en('e', 'tampoco') + .06, .16, .2); raya(en('e', 'Va') - .05, 1.5, .15); raya(en('e', 'gira') - .25, .35, .16); toc(en('e', 'gira') - .1, .24)
paso(en('f2') - .28); raya(en('f2', 'no') - .1, .55, .16); raya(en('f2', 'roca') - .15, .35); toc(en('f2', 'roca'), .24); P(grave(756, .6), en('f2', '2011') - .04, .26); raya(en('f2', 'moviendo') - .15, .5); dura(2299, en('f2', 'moviendo'), 1.8, .10, .3, .6)
for j in range(5): P(grave(3141, .45), en('f2', 'moviendo') + .3 + j * .36, .12)                                               # cruje
raya(en('f2', 'Hubo'), .55, .16); P(grave(3141, .6), en('f2', 'reforzarlo') + .1, .26)
paso(en('g2') - .24); toc(en('g2', 'no') - .04, .24); toc(en('g2', 'mal') - .04, .2); raya(en('g2', 'hecho') + .05, .35, .18); P(1530, en('g2', 'hecho') + .22, .14)
paso(en('h') - .26); raya(en('h', 'cruza') - .05, .75, .15); toc(en('h', 'baño') - .08, .24); toc(en('h', 'casualidad') - .04, .2); P(grave(756, .7), en('h', '1964') - .04, .22)
paso(en('k') - .26); raya(en('k') + .1, .5); toc(en('k', '¿qué'), .24); toc(en('k', 'te'), .2); toc(fin('k') - .2, .26); P(1530, fin('k') + .02, .16)
S = M.x.copy(); M.x[:] = 0
for v in G['voz']: M.voz(f"{AQ}/baja/{v['id']}-r.wav", v['ini'], v['fin'], v['a'], .60)
e = np.abs(M.x); k = int(.12 * M.SR); e = np.convolve(np.pad(e, (k, k)), np.ones(k) / k, 'same')[k:-k]; M.x += S * (1 - .45 * np.clip(e / .06, 0, 1)); M.guarda(AQ + '/mezcla.wav')   # los ruidos se apartan cuando habla
