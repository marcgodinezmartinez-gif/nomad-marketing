"""La voz y los sonidos de Valencia.   python3 sonido.py   ·   sale mezcla.wav
Fuera del móvil suenan la calle y los pasitos de madera. Al entrar se apagan: queda la voz, con el eco de la sala. Los sonidos son de Mixkit, en ../3d/baja/s."""
import sys, os; import numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, AQ + '/..']; from comun import Mezcla; import camara as C
G, en, lin, sua = C.G, C.en, C.lin, C.sua; FIN = C.FIN; M = Mezcla(FIN, [AQ + '/../3d/baja/s']); SR = M.SR; P = M.pon; R = np.random.RandomState(8); M0 = C.MESA; EN = M0 + C.DENTRO; N = M.N; T = np.arange(N) / SR
def dura(y, a, d, g, ent=.3, sal=.5, o=0): y = M.son(y); y = np.tile(y, 1 + int((o + d) * SR / len(y)))[int(o * SR):int((o + d) * SR)].copy(); n = len(y); t = np.arange(n) / SR; P((y * np.clip(t / ent, 0, 1) * np.clip((d - t) / sal, 0, 1)).astype(np.float32), a, g)
def tono(i, k): y = M.son(i); return np.interp(np.arange(0, len(y), k), np.arange(len(y)), y).astype(np.float32)
def corta(y, f, q=1.6): F = np.fft.rfft(y); w = np.fft.rfftfreq(len(y), 1 / SR); return np.fft.irfft(F / (1 + (w / f) ** (2 * q)), len(y)).astype(np.float32)
def eco(y, s=1.9, m=.30):
    n = int(s * SR); r = np.random.RandomState(3).normal(0, 1, n) * np.exp(-np.arange(n) / SR * 3.6 / s * 1.9); r[:int(.022 * SR)] = 0; r = corta(r.astype(np.float32), 3200); r /= np.sqrt((r ** 2).sum()); L = len(y) + n; k = np.fft.irfft(np.fft.rfft(y, L) * np.fft.rfft(r, L), L)[:len(y)]; return y + m * k.astype(np.float32)
# la calle, que se oye venir y se apaga al entrar
dura(1208, M0 - .02, EN - M0 + .3, .13, .04, .1); L = [(0, 3.55), (.12, 3.45), (.05, 3.5), (.22, 3.55), (.28, 3.6)]
for k, (a, d) in enumerate(L):                                             # cada uno con su madera
    for n in range(int(d * 7.5 / 2)): P(tono(1105, .85 + .13 * k)[:int(.10 * SR)], M0 + a + n * 2 / 7.5 + R.uniform(-.012, .012), (.085 if k == 4 else .05) * R.uniform(.7, 1.1))
P(1105, M0 + C.ENCIENDE, .10); P(1530, M0 + C.ENCIENDE + .02, .07)          # se enciende
# la vuelta: la calle otra vez, y el grupo que echa a andar
SA = M0 + C.vuelta()[0]; SI = M0 + C.SIGUE; fu1 = M.x.copy(); M.x[:] = 0; dura(1208, SA - .1, FIN - SA + .2, .13, .5, .6, 9)
for k, (a, d) in enumerate([(.10, 3.5), (.24, 3.6), (0, 3.6), (.06, 3.5), (.42, 3.4)]):
    for n in range(int((FIN - SI - a) * 7.5 / 2) + 1): P(tono(1105, .85 + .13 * k)[:int(.10 * SR)], SI + a + n * 2 / 7.5 + R.uniform(-.012, .012), (.085 if k == 4 else .055) * R.uniform(.7, 1.1))
P(1530, M0 + C.GUIA + .12, .05); fu2 = M.x.copy(); M.x[:] = fu1
fu = M.x.copy(); M.x[:] = 0; s = np.clip((T - (EN - .55)) / .60, 0, 1); fu = fu * (1 - s) ** 1.3 * (1 - s) + corta(fu, 420) * s * (1 - s) * 1.4      # se tapa, como al ponerse unos cascos
dura(2369, EN - .75, .85, .17, .5, .3); P(tono(756, .55), EN - .06, .34)     # el paso
dura(2369, SA - .55, .8, .13, .4, .35); P(tono(1530, .8), en('v5', 'ahí') - .08, .06); P(tono(756, .5), en('v4', 'no') - .08, .16); P(tono(1530, .8), en('v4', 'tendrá') + .1, .06); P(tono(1530, .8), .15, .06)
den = eco(M.x.copy(), 2.2, .45); M.x[:] = 0; aire = corta(np.random.RandomState(9).normal(0, 1, N).astype(np.float32), 190); aire = aire / np.abs(aire).max() * .035; den += aire * (np.clip((T - EN + .2) / .4, 0, 1) * np.clip((SA + .3 - T) / .5, 0, 1) + (T < M0))
voz = np.zeros(N, np.float32)
for v in G['voz']: M.x[:] = 0; M.voz(f"{AQ}/baja/{v['id']}-r.wav", v['ini'], v['fin'], v['a'], .60); voz += eco(M.x.copy(), 2.0, .16) if v['id'] in ('v1', 'v4', 'v5') else M.x
S = fu + fu2 + den; e = np.abs(voz); k = int(.12 * SR); e = np.convolve(np.pad(e, (k, k)), np.ones(k) / k, 'same')[k:-k]; M.x[:] = voz + S * (1 - .45 * np.clip(e / .06, 0, 1)); M.x[:] *= np.clip((FIN - T) / .5, 0, 1); M.guarda(AQ + '/mezcla.wav'); print('sonido', FIN)
