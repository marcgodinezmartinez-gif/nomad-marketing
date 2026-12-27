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
C = {'a': 0, 'a2': en('n1', 'de') - .04, 'b': en('n2') - .12, 'c': en('n3') - .14, 'e2': en('n7', 'es') - .05, 'f': en('n8') - .12, 'g': en('n8', 'Acércate') - .10, 'h': en('n9') - .14, 'fin': G['fin']}
T = {'quita': en('n3', 'no') - .05, 'suben': en('n4', 'otras') - .15, 'nombre': en('n4', 'Donde') - .1, 'lana': en('n5', 'bajaba') - .1, 'bajan': en('n5', 'que') - .1, 'cerca': en('n5', 'dejando') - .2, 'barro': en('n6', 'Hasta') + .25, 'corona': en('n7') + .05, 'movil': en('n9') + .05, 'suena': en('n9', 'yo') - .15}
R = random.Random(4); LADO = {k: (R.uniform(-.78, .78), R.uniform(1.1, 1.6), R.uniform(1.4, 2.6)) for k in range(400)}
def viaje(k, u):
    """Una piedra río abajo: del montón viejo a Montserrat, dando vueltas y gastándose."""
    from mesa import RIO, spline, alto; from mathutils import Vector, Quaternion
    a, b = P['A'][k], P['B'][k]; w, _, v = LADO[k]
    if u >= 1: return b + [MENGUA]
    c = spline([a[:2]] + RIO[1:-1] + [b[:2]], 60); i = u * 59; q = int(i); p = c[q].lerp(c[min(q + 1, 59)], i - q); d = (c[min(q + 1, 59)] - c[max(q - 1, 0)]).normalized(); l = w * math.sin(math.pi * u) ** .6
    p = p + Vector((-d.y, d.x)) * l; z = alto(p.x, p.y) + .16; z = a[2] + (z - a[2]) * sua(u / .22) if u < .22 else (z + (b[2] - z) * sua((u - .8) / .2) if u > .8 else z)
    qa, qb = Quaternion(a[3:]), Quaternion(b[3:]); g = Quaternion(Vector((-d.y, d.x, 0)), 6.283 * v * (1 - u)); m = g @ qa.slerp(qb, u) if u > .02 else qa
    return [p.x, p.y, z, *m, 1 - (1 - MENGUA) * u]
def estado(t):
    t = math.floor(t * FPS + 1e-6) / FPS
    if C['a2'] <= t < C['b']: return {'vista': 'macro', 'piedras': 'B', 'barro': .78}
    if C['c'] <= t < C['e2']:
        e = {'vista': 'ancha', 'piedras': 0}; x = lin(t, T['quita'], T['quita'] + .5)
        if x < 1:                                                            # el Montserrat de hoy se quita de la mesa
            e['alfileres'] = [[0, 0, round(1.3 * max(0, x - .3), 2)]] if x < .8 else []
            y = sua(x); e['etiquetas'] = [[TIRA[0], round(TIRA[1] - 2.9 * y, 3), round(TIRA[2] - .9 * y, 3), round(TIRA[3] - .4 * y, 3), TIRA[4]]]
        n = len(P['A']); L = [None] * n; hay = False
        if T['suben'] <= t < T['bajan']:
            u = lin(t, T['suben'], T['suben'] + 1.4) * 14
            for j, k in enumerate(reversed(OR)):
                w = u - 13 * j / N
                if w >= 0: hay = True; L[k] = P['A'][k][:2] + [P['A'][k][2] + (.55 if w < .9 and u < 14 else 0)] + P['A'][k][3:] + [1]
        elif t >= T['bajan']:
            hay = True; s0, s1 = T['bajan'], T['barro'] - .25 - 1.6
            for j, k in enumerate(OR): u = lin(t, s0 + (s1 - s0) * j / N, s0 + (s1 - s0) * j / N + LADO[k][1]); L[k] = P['A'][k] + [1] if u <= 0 else [round(x, 4) for x in viaje(k, u)]
        if hay: e['piedras'] = L
        if t >= T['lana']: e['rio'] = round(lin(t, T['lana'], T['lana'] + 1.0), 2)
        if t >= T['cerca']: e['vista'] = ['ancha', 'cerca', round(sua(lin(t, T['cerca'], T['cerca'] + 2.4)), 3)]
        if t >= T['barro']: e['barro'] = round(.78 * lin(t, T['barro'], T['barro'] + .8), 2)
        if t >= T['corona']: e['alfileres'] = [[.12, .02, 1.45 if t < T['corona'] + .1 else (.95 if t < T['corona'] + .2 else .72)]]
        return e
    if C['h'] <= t < C['fin']:
        e = {'vista': 'movil', 'piedras': 'B', 'barro': .78, 'alfileres': [[.12, .02, .72]]}
        if t >= T['movil']: u = 1 - sua(lin(t, T['movil'], T['movil'] + .5)); e['movil'] = [round(1.62 + 2.6 * u, 3), round(-3.60 - 2.2 * u, 3), round(.47 + .5 * u, 3), 'movil-1.png' if t < T['suena'] else 'movil-2.png', round(.25 * u, 3)]
        return e
huella = lambda e: hashlib.md5(json.dumps(e, sort_keys=True).encode()).hexdigest()[:12]
def todo():
    L, E = [], {}
    for i in range(math.ceil(C['fin'] * FPS)):
        # cada plano empieza en su corte, no en la décima siguiente
        t = i / FPS; e = estado(t); h = huella(e) if e else None; L.append(h)
        if e: E.setdefault(h, e)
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
