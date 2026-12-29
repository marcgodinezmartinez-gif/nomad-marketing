"""La cámara de Valencia, de una sola toma: detrás del grupo, por encima, dentro del móvil y hasta las letras. Sin Blender, para que la usen la mesa y el montaje."""
import json, math, os
AQ = os.path.dirname(os.path.abspath(__file__)); G = json.load(open(AQ + '/act/guion.json'))
def en(i, p=None, n=1): v = next(q for q in G['voz'] if q['id'] == i); return v['a'] if p is None else [w for w in v['w'] if w[0].startswith(p)][n - 1][1]
GIRO = .06; PW, PH, PR = 1.69, 1.69 * 852 / 393, .235; LENTE = 42; TG = 18 / LENTE      # la pantalla, y la media altura que se ve a 1 de distancia
MESA = round((en('v2') - .15) * 30) / 30                                                   # el corte: aquí empieza la mesa. Los tiempos de abajo se cuentan desde ahí
ENCIENDE = 4.30; DENTRO = 5.92
sua = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, u))); lin = lambda t, a, b: min(1, max(0, (t - a) / (b - a)))
def suave(P, t):
    """Pasa por los puntos P = [(cuándo, v1, v2…)] sin tirones."""
    i = max(0, min(len(P) - 2, sum(t >= c[0] for c in P) - 1)); a, b = P[i], P[i + 1]; o = P[max(0, i - 1)]; e = P[min(len(P) - 1, i + 2)]; h = b[0] - a[0]; u = min(1, max(0, (t - a[0]) / h)); R = []
    for c in range(1, len(a)):
        m0 = (b[c] - o[c]) / (b[0] - o[0]) if i else 0; m1 = (e[c] - a[c]) / (e[0] - a[0]) if i + 2 < len(P) else 0
        for m in (0,):                                                     # que no se pase de largo
            d = (b[c] - a[c]) / h; m0 = 0 if m0 * d <= 0 else math.copysign(min(abs(m0), 3 * abs(d)), d); m1 = 0 if m1 * d <= 0 else math.copysign(min(abs(m1), 3 * abs(d)), d)
        R.append((2 * u ** 3 - 3 * u * u + 1) * a[c] + (u ** 3 - 2 * u * u + u) * h * m0 + (-2 * u ** 3 + 3 * u * u) * b[c] + (u ** 3 - u * u) * h * m1)
    return R
#      cuándo · ojo x y z · mira x y z
FUERA = [(0.0, 1.55, -11.6, 3.05, .05, -5.2, .35), (3.5, 1.05, -8.1, 3.75, .0, -1.75, .25), (4.45, .72, -6.6, 5.0, .0, -.95, .25), (5.35, .02, -.55, 5.9, .0, .0, .25), (DENTRO, .0, -.03, 3.45, 0, 0, .25), (DENTRO + .35, .0, -.02, 2.0, 0, 0, .25)]
def base(o, m):
    """Los ejes de la cámara: derecha, arriba y hacia dónde mira."""
    f = [b - a for a, b in zip(o, m)]; n = math.sqrt(sum(x * x for x in f)); f = [x / n for x in f]; h = (-math.sin(GIRO) * .35, math.cos(GIRO) * .35, 1)
    x = lambda p, q: [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]]; r = x(f, h); n = math.sqrt(sum(v * v for v in r)); r = [v / n for v in r]; return r, x(r, f), f
def fuera(t): v = suave(FUERA, t); return v[:3], v[3:]
