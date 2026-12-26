"""La voz y los sonidos de la parada, atados a las palabras.   python3 sonido.py   ·   sale mezcla.wav
Los sonidos son de Mixkit (licencia gratuita) y se bajan a ../3d/baja/s."""
import sys, os, json, urllib.request, subprocess; import numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ + '/..'); from comun import Mezcla
D = AQ + '/../3d/baja/s'; os.makedirs(D, exist_ok=True)
for i in (756, 1105, 1113, 1195, 1198, 1208, 1489, 1530, 2299, 2358, 2368, 2369, 3141, 3194):
    if not os.path.exists(f'{D}/{i}.mp3'): subprocess.run(['curl', '-sfL', '-o', f'{D}/{i}.mp3', f'https://assets.mixkit.co/active_storage/sfx/{i}/{i}-preview.mp3'], check=True)
G = json.load(open(AQ + '/act/guion.json')); M = Mezcla(G['fin'], [D]); P = M.pon
def en(i, p=None): v = next(q for q in G['voz'] if q['id'] == i); return v['a'] if p is None else next(w for w in v['w'] if w[0].startswith(p))[1]
def dura(y, a, d, g, ent=.3, sal=.5, o=0): y = M.son(y); y = np.tile(y, 1 + int((o + d) * M.SR / len(y)))[int(o * M.SR):int((o + d) * M.SR)].copy(); n = len(y); t = np.arange(n) / M.SR; P((y * np.clip(t / ent, 0, 1) * np.clip((d - t) / sal, 0, 1)).astype(np.float32), a, g)
def grave(i, k): y = M.son(i); return np.interp(np.arange(0, len(y), k), np.arange(len(y)), y).astype(np.float32)
raya = lambda a, d, g=.13: P(M.trozo(2368 if d > .5 else 2369, d, (a * 7) % 1), a, g); paso = lambda a, g=.22: P(1489, a, g); toc = lambda a, g=.2: P(1105, a, g)
fin = G['voz'][-1]; fin = fin['a'] + fin['fin'] - fin['ini']; hu = en('f', 'hundió'); un = en('e', 'Un')
dura(1208, 0, G['fin'], .045, .2, 1.2); dura(1195, en('g') - .3, en('i') - en('g'), .05, .8, .8, 2)              # la calle y el río
toc(.02, .22); P(grave(756, .7), en('a', 'uno') + .02, .22); toc(en('b2') - .02, .26); toc(en('b2', 'mirador') - .1, .2)
raya(en('b2', 'todo') - .1, .35); P(1113, en('b2', 'foto') + .16, .42); P(1530, en('b2', 'foto') + .2, .10)
paso(en('c', 'a') - .1, .24); paso(en('c', '¿Ves') - .35, .2); raya(en('c', 'trozo') - .1, .55, .17); raya(en('c', 'arco') - .05, .4); toc(en('c', 'arco') + .05)
paso(un - .1, .26); a0, a1 = en('e', 'de') - .5, en('e', 'Tajo')
for j in range(12): P(grave(3141, .8 + .04 * (j % 3)), a0 + j / 11.5 * (a1 - a0) + .08, .20 + .10 * (j == 11))     # las piedras del arco
toc(en('e', 'En') - .02, .28); raya(en('e', 'Europa') - .05, .35); toc(en('e', 'ocho') - .05, .24)
P(grave(756, .55), hu - .02, .55); P(grave(2299, .8), hu + .02, .40)
for j in range(16): P(grave(3141, .55 + .05 * (j % 5)), hu + .10 + j * .055 + .02 * (j % 3), .30 - .012 * j)          # y se cae
P(grave(756, .42), hu + .62, .34)
z = en('g') - .28; paso(z, .28); raya(en('g', 'Fíjate') + .1, .6); toc(en('g', 'Fíjate') + .6, .16)
for j in range(12): P(M.trozo(3194, .06, .1 * j), en('g', 'no') + .05 + j * .07, .10)
raya(en('g', 'no') + .75, .4, .1); dura(2368, en('g', 'Todo') + .15, 1.5, .11, .05, .2); raya(en('g', '98') - .55, .7, .12); toc(en('g', '98'), .24)
paso(en('h2') - .22, .28); raya(en('h2', 'sale') - .05, .9); raya(en('h2', 'es') - .2, .75, .12); [P(grave(3141, .7), en('h2', 'subieron') - .1 + k * .42 + d, .16) for k in range(3) for d in (0, .75, 1.4)]; dura(1198, en('h2', 'subieron') - .1, 2.2, .06)
toc(en('i') + .05, .2); raya(en('i') + .5, .3, .15); toc(en('i', 'más'), .24); raya(en('i', 'no') - .05, .45, .18); P(1530, en('i', 'no') + .3, .14)
paso(en('j') - .26, .28); raya(en('j') + .15, .55); ca = en('j', 'cárcel'); [P(grave(1105, 1.5), ca - .28 + k * .1, .26) for k in range(5)]; ho = en('j', 'Hoy'); P(grave(2299, 1.3), ho + .3, .18); toc(ho + .15, .24)
paso(en('k') - .26, .28); raya(en('k') + .1, .5); toc(en('k', '¿qué'), .24); toc(en('k', 'te'), .2); toc(fin - .2, .26); P(1530, fin + .02, .16)
S = M.x.copy(); M.x[:] = 0
for v in G['voz']: M.voz(f"{AQ}/baja/{v['id']}-r.wav", v['ini'], v['fin'], v['a'], .60)
e = np.abs(M.x); k = int(.12 * M.SR); e = np.convolve(np.pad(e, (k, k)), np.ones(k) / k, 'same')[k:-k]; M.x += S * (1 - .45 * np.clip(e / .06, 0, 1)); M.guarda(AQ + '/mezcla.wav')   # los ruidos se apartan cuando habla
