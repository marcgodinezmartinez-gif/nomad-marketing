"""Qué hay en la mesa en cada momento, a 10 fotos por segundo, como se hace a mano.
   $PY anima.py lista                    cuántas fotos distintas hay (act/cuadros.json)
   $PY anima.py rinde <i> <de> [alto]    las suyas, a baja/t/ (varios procesos a la vez)"""
import sys, os, json, math, hashlib, random
AQ = os.path.dirname(os.path.abspath(__file__)); G = json.load(open(AQ + '/act/guion.json')); FPS = 10
def en(i, p=None): v = next(q for q in G['voz'] if q['id'] == i); return v['a'] if p is None else next(w for w in v['w'] if w[0].startswith(p))[1]
P = json.load(open(AQ + '/baja/piedras.json')); OR = [k for k in P['orden'] if k not in P['fuera']]; N = len(OR); MENGUA = .74
sua = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, u)))
lin = lambda t, a, b: min(1, max(0, (t - a) / (b - a)))
TIRA = ['Montserrat', -1.66, -1.02, .30, .56]
# los planos: (empieza, qué es). Lo que no es mesa son vídeos y foto de Montserrat (compone.py)
C = {'a': 0, 'a2': en('a', 'Y') - .10, 'b': en('b') - .12, 'c': en('c') - .14, 'e2': en('e', 'Y') - .06, 'f': en('f') - .12, 'g': en('g2') - .10, 'g2': en('g2', 'Piedras') - .08, 'h': en('h3') - .14, 'fin': G['fin']}
MESA = [('a2', 'b'), ('c', 'e2'), ('g2', 'h'), ('h', 'fin')]
T = {'alfiler': en('c') + .35, 'tira': en('c') + .85, 'mar': en('c', 'Aquí') - .25, 'suben': en('c', 'Y') + .05, 'lana': en('d') + .1, 'bajan': en('d', 'las') + .1, 'cerca': en('d', 'dejaban') - .3, 'barro': en('d', 'tiempo') - .15, 'seca': en('e', 'mar') - .25, 'sitios': en('h3', '¿Qué') + .05}
R = random.Random(4); LADO = {k: (R.uniform(-.62, .62), R.uniform(.9, 1.35), R.uniform(1.4, 2.6)) for k in range(400)}
SITIOS = [(-.26, -3.96), (3.48, 3.76), (-1.31, 3.58), (5.0, 2.0)]      # Sitges, Vic, Cardona, el Montseny
def viaje(k, j, u):
    """Una piedra río abajo: del montón viejo a Montserrat, dando vueltas y gastándose."""
    from mesa import RIOS, spline, alto; from mathutils import Vector, Quaternion
    a, b = P['A'][k], P['B'][k]; r = RIOS[j % 3]; w, _, v = LADO[k]
    if u >= 1: return b + [MENGUA]
    c = spline([a[:2]] + r[1:-1] + [b[:2]], 60); i = u * 59; q = int(i); p = c[q].lerp(c[min(q + 1, 59)], i - q); d = (c[min(q + 1, 59)] - c[max(q - 1, 0)]).normalized(); l = w * math.sin(math.pi * u) ** .6
    p = p + Vector((-d.y, d.x)) * l; z = alto(p.x, p.y) + .16; z = a[2] + (z - a[2]) * sua(u / .22) if u < .22 else (z + (b[2] - z) * sua((u - .8) / .2) if u > .8 else z)
    qa, qb = Quaternion(a[3:]), Quaternion(b[3:]); g = Quaternion(Vector((-d.y, d.x, 0)), 6.283 * v * (1 - u)); g0 = Quaternion(Vector((-d.y, d.x, 0)), 6.283 * v); m = g @ qa.slerp(qb, u) if u > .02 else qa
    return [p.x, p.y, z, *m, 1 - (1 - MENGUA) * u]
def estado(t):
    t = math.floor(t * FPS + 1e-6) / FPS
    if C['a2'] <= t < C['b']:                                             # las montañas que ya no existen: se las llevan piedra a piedra
        n = round(N * lin(t, C['a2'] + .28, en('a', 'existen') + .35)); fuera = set(OR[:n]); return {'vista': 'mar', 'piedras': [None if (k in fuera or k in P['fuera']) else P['A'][k] + [1] for k in range(len(P['A']))]}
    if C['c'] <= t < C['e2']:
        e = {'vista': 'ancha', 'piedras': 0}
        if T['alfiler'] <= t < T['bajan'] + .9: e['alfileres'] = [[0, 0, .9 if t < T['alfiler'] + .1 else (.25 if t < T['alfiler'] + .2 else 0)]]
        if T['barro'] + 1.0 <= t: e['alfileres'] = [[.12, .02, 1.45 if t < T['barro'] + 1.1 else .72]]      # corona el montón: esto es Montserrat
        if T['tira'] <= t < T['bajan'] + .8: x = 1 - sua(lin(t, T['tira'], T['tira'] + .4)) + sua(lin(t, T['bajan'] + .3, T['bajan'] + .8)); e['etiquetas'] = [[TIRA[0], round(TIRA[1] - 2.6 * x, 3), round(TIRA[2] - .8 * x, 3), round(TIRA[3] - .4 * x, 3), TIRA[4]]]
        if t >= T['mar'] and t < T['seca'] + .9:
            u = 1 - sua(lin(t, T['mar'], T['mar'] + .9)) if t < T['seca'] else sua(lin(t, T['seca'], T['seca'] + .9)); e['mar'] = [round(1.4 * u, 3), round(8.6 * u, 3), round(-.22 * u, 3)]
        n = len(P['A']); L = [None] * n; hay = False
        if T['suben'] <= t < T['bajan']:
            u = lin(t, T['suben'], T['suben'] + 1.6) * 16
            for j, k in enumerate(reversed(OR)):
                w = u - 15 * j / N
                if w >= 0: hay = True; L[k] = P['A'][k][:2] + [P['A'][k][2] + (.55 if w < .9 and u < 16 else 0)] + P['A'][k][3:] + [1]
        elif t >= T['bajan']:
            hay = True; s0, s1 = T['bajan'], T['barro'] - .1 - 1.35
            for j, k in enumerate(OR): u = lin(t, s0 + (s1 - s0) * j / N, s0 + (s1 - s0) * j / N + LADO[k][1]); L[k] = P['A'][k] + [1] if u <= 0 else [round(x, 4) for x in viaje(k, j, u)]
        if hay: e['piedras'] = L
        if t >= T['lana']: e['rios'] = [round(lin(t, T['lana'] + .25 * i, T['lana'] + .25 * i + .7), 2) for i in range(3)]
        if t >= T['cerca']: e['vista'] = ['ancha', 'cerca', round(sua(lin(t, T['cerca'], T['barro'] - .2)), 3)]
        if t >= T['barro']: e['barro'] = round(.78 * lin(t, T['barro'], T['barro'] + .8), 2)
        return e
    if C['g2'] <= t < C['h']: return {'vista': 'macro', 'piedras': 'B', 'barro': .78}
    if C['h'] <= t < C['fin']:
        s = [[0, 0, 0]]
        for j, (x, y) in enumerate(SITIOS):
            a = T['sitios'] + .32 * j
            if t >= a: s.append([x, y, .8 if t < a + .1 else 0])
        return {'vista': 'final', 'piedras': 0, 'alfileres': s, 'etiquetas': [TIRA]}
huella = lambda e: hashlib.md5(json.dumps(e, sort_keys=True).encode()).hexdigest()[:12]
def todo():
    L, E = [], {}
    for i in range(math.ceil(C['fin'] * FPS)):
        # cada plano empieza en su corte, no en la décima siguiente
        t = i / FPS; e = estado(t); h = huella(e) if e else None; L.append(h)
        if e: E.setdefault(h, e)
    for a, b in MESA:                                                      # el primer trozo de cada plano, antes de su primera décima
        i = math.floor(C[a] * FPS + 1e-6)
        if L[i] is None or i / FPS < C[a] - 1e-6: L[i] = L[i]
    return L, E
if __name__ == '__main__':
    L, E = todo(); json.dump({'L': L, 'C': C, 'T': T}, open(AQ + '/act/cuadros.json', 'w'))
    if sys.argv[1] == 'lista': print('fotos distintas', len(E), 'de', sum(h is not None for h in L), {k: round(v, 2) for k, v in C.items()})
    else:
        import mesa, time; i, n = int(sys.argv[2]), int(sys.argv[3]); alto = int(sys.argv[4]) if len(sys.argv) > 4 else 1920; d = f'{AQ}/baja/t' if alto == 1920 else f'{AQ}/baja/t{alto}'; os.makedirs(d, exist_ok=True); K = [h for h in dict.fromkeys(L) if h][i::n]
        for q, h in enumerate(K):
            f = f'{d}/{h}.png'
            if os.path.exists(f): continue
            t0 = time.time(); e = dict(E[h]); v = e['vista']; e['vista'] = v if isinstance(v, str) else mesa.entre(*v); mesa.monta(e); mesa.rinde(f + '.tmp.png', alto, int(os.environ.get('SPP', 12))); os.replace(f + '.tmp.png', f); print(q + 1, 'de', len(K), h, round(time.time() - t0, 1), 's', flush=True)
