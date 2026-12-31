"""La cámara de la Sagrada Família: la de ../valencia (detrás del grupo, por encima y dentro del móvil), que aquí se para encima de la pantalla para que se lea la app, al entrar y al salir."""
import os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); import json, math
G = json.load(open(AQ + '/act/guion.json'))
def en(i, p=None, n=1): v = next(q for q in G['voz'] if q['id'] == i); return v['a'] if p is None else [w for w in v['w'] if w[0].startswith(p)][n - 1][1]
# lo que no cambia sale del fichero de Valencia, sin su guion
_s = open(AQ + '/../valencia/camara.py').read(); _s = _s[_s.index('GIRO = '):_s.index('# ---------------- la vuelta')]; exec(_s.replace("round((en('v2') - .15) * 30) / 30", '0'))
f30 = lambda t: round(t * 30) / 30
DENTRO = 6.82; ENTRA = DENTRO + .35; PULSA = 6.02                            # cruza el cristal · la pantalla ya lo llena todo · se pulsa «Listen for free»
INICIO = f30(en('v2') - .08); MESA = f30(en('v4') - .08 - ENTRA); Q0 = round(INICIO - MESA, 4); ENCIENDE = 4.4      # el corte a la mesa; MESA es el cero de esa toma · desde cuándo alumbra la pantalla a las figuritas
#        cuándo · ojo x y z · mira x y z
FUERA = [(0.0, 1.55, -11.6, 3.05, .05, -5.2, .35), (3.5, 1.05, -8.1, 3.75, .0, -1.75, .25), (4.45, .72, -6.6, 5.0, .0, -.95, .25), (5.35, .02, -.55, 5.9, .0, .0, .25), (6.12, .0, -.26, 5.45, 0, 0, .25), (DENTRO, .0, -.03, 3.45, 0, 0, .25), (ENTRA, .0, -.02, 2.0, 0, 0, .25)]
Z_ = .27 - 4.6; ANCHO = 2 * TG * 9 / 16 * (2.0 - Z_)                       # a qué altura está lo de dentro y lo ancho que es, para que al entrar llene la pantalla justa
VUELVE = f30(en('v9') - .42) - MESA; FIN = round(G['voz'][-1]['w'][-1][2] + 1.6, 2); SIGUE = en('v9', 'while') - .25 - MESA; GUIA = 999
PARA = VUELVE + 1.25; ARRANCA = en('v10', 'play') + .35 - MESA               # la cámara se queda quieta encima del móvil, de aquí a aquí
TOCA = en('v10', 'press') + .08 - MESA                                       # otra vez «Listen for free», y empieza a sonar
VUELTA = [(VUELVE, .0, -.02, 2.0, 0, 0, .25), (VUELVE + .55, .0, -.10, 4.4, 0, -.02, .25), (PARA, .03, -.62, 6.25, 0, -.08, .25), (ARRANCA, .03, -.62, 6.25, 0, -.08, .25), (FIN - MESA + .2, .52, -5.7, 5.7, .10, .95, .28)]
def fuera(t): v = suave(FUERA if t < 9 else VUELTA, t); return v[:3], v[3:]
def asoma(t):
    o, m = fuera(t); r, u, f = base(o, m); c, s = math.cos(GIRO), math.sin(GIRO)
    for i in range(-8, 9):
        for x, y in ((i / 8, 1), (i / 8, -1), (1, i / 8), (-1, i / 8)):
            d = [r[k] * x * TG * 9 / 16 + u[k] * y * TG + f[k] for k in range(3)]; q = (.27 - o[2]) / d[2]; X, Y = o[0] + d[0] * q, o[1] + d[1] * q; X, Y = abs(X * c + Y * s), abs(-X * s + Y * c); a, b = max(0, X - PW / 2 + PR), max(0, Y - PH / 2 + PR)
            if math.hypot(a, b) > PR - .02: return True
    return False
def vuelta():
    """30 fotos por segundo al salir, 7,5 con la cámara quieta (sólo andan ellos) y 15 al final."""
    a = next(i for i in range(int(VUELVE * 30), 9999) if asoma(i / 30)); p = int(PARA * 7.5) + 1; q = int(ARRANCA * 7.5) + 1
    return [round(i / 30, 4) for i in range(a, p * 4)] + [round(i / 7.5, 4) for i in range(p, q)] + [round(i / 15, 4) for i in range(q * 2, int((FIN - MESA) * 15) + 1)]
def tiempos(): return [round(i / 15, 4) for i in range(int(Q0 * 15), int(4.4 * 15) + 1)] + [round(i / 30, 4) for i in range(int(4.4 * 30) + 1, int(DENTRO * 30) + 2) if i % 2 == 0 or not 5.4 < i / 30 < 6.1] + vuelta()
if __name__ == '__main__': T = tiempos(); print('corte', INICIO, '· mesa', MESA, 'desde', Q0, '· entra', MESA + ENTRA, '· vuelve', MESA + VUELVE, '· quieta', round(MESA + PARA, 2), round(MESA + ARRANCA, 2), '· fin', FIN, '· fotos', len(T), len(vuelta()))
