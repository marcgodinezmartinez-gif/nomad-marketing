"""La cámara de la Sagrada Família: la de ../valencia (detrás del grupo, por encima y dentro del móvil), que aquí empieza cuando ya casi han llegado, y otra vuelta."""
import os, sys, importlib.util as iu
AQ = os.path.dirname(os.path.abspath(__file__)); import json, math
G = json.load(open(AQ + '/act/guion.json'))
def en(i, p=None, n=1): v = next(q for q in G['voz'] if q['id'] == i); return v['a'] if p is None else [w for w in v['w'] if w[0].startswith(p)][n - 1][1]
# lo que no cambia sale del fichero de Valencia, sin su guion
_s = open(AQ + '/../valencia/camara.py').read(); _s = _s[_s.index('GIRO = '):_s.index('# ---------------- la vuelta')]; Q0 = 2.4           # la mesa empieza en el segundo 2,4 de la de Valencia
MESA_ = round((en('v2') - .08) * 30) / 30; exec(_s.replace("round((en('v2') - .15) * 30) / 30", 'MESA_ - Q0')); INICIO = MESA_                     # el corte a la mesa; MESA es el cero de esa toma
ENTRA = DENTRO + .35                                                       # aquí la pantalla ya lo llena todo
Z_ = .27 - 4.6; ANCHO = 2 * TG * 9 / 16 * (2.0 - Z_)                       # a qué altura está lo de dentro y lo ancho que es, para que al entrar llene la pantalla justa
VUELVE = round((en('v9') - .20) * 30) / 30 - MESA; FIN = round(G['voz'][-1]['w'][-1][2] + 1.35, 2); SIGUE = en('v9', 'Nomad') - .1 - MESA; GUIA = 999
VUELTA = [(VUELVE, .0, -.02, 2.0, 0, 0, .25), (VUELVE + .55, .0, -.10, 4.3, 0, -.02, .25), (VUELVE + 1.15, .04, -.75, 5.9, 0, -.10, .25), (VUELVE + 1.9, .30, -3.3, 5.7, .0, -.50, .28), (VUELVE + 2.8, .72, -6.3, 4.75, .0, -.75, .3), (FIN - MESA + .2, .74, -6.7, 4.3, .30, .55, .35)]
def fuera(t): v = suave(FUERA if t < 9 else VUELTA, t); return v[:3], v[3:]
def asoma(t):
    o, m = fuera(t); r, u, f = base(o, m); c, s = math.cos(GIRO), math.sin(GIRO)
    for i in range(-8, 9):
        for x, y in ((i / 8, 1), (i / 8, -1), (1, i / 8), (-1, i / 8)):
            d = [r[k] * x * TG * 9 / 16 + u[k] * y * TG + f[k] for k in range(3)]; q = (.27 - o[2]) / d[2]; X, Y = o[0] + d[0] * q, o[1] + d[1] * q; X, Y = abs(X * c + Y * s), abs(-X * s + Y * c); a, b = max(0, X - PW / 2 + PR), max(0, Y - PH / 2 + PR)
            if math.hypot(a, b) > PR - .02: return True
    return False
RAPIDO = VUELVE + 1.3
def vuelta():
    a = next(i for i in range(int(VUELVE * 30), 9999) if asoma(i / 30)); b = int(RAPIDO * 15) * 2; return [round(i / 30, 4) for i in range(a, b)] + [round(i / 15, 4) for i in range(b // 2, int((FIN - MESA) * 15) + 1)]
def tiempos(): return [round(i / 15, 4) for i in range(int(Q0 * 15), int(4.4 * 15) + 1)] + [round(i / 30, 4) for i in range(int(4.4 * 30) + 1, int(DENTRO * 30) + 2)] + vuelta()
if __name__ == '__main__': T = tiempos(); print('corte', INICIO, '· entra', MESA + ENTRA, '· vuelve', MESA + VUELVE, '· fin', FIN, '· fotos', len(T))
