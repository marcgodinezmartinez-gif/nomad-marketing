"""Junta la mesa con lo que se ve dentro del móvil: la sala de la Lonja, con fondo, y las letras que se encienden.
   PY=<python con opencv, numpy y Pillow>   $PY compone.py <i> <de>  -> f/%04d.jpg      $PY compone.py ver 1.2,5,9 salida.jpg"""
import sys, os, math
import numpy as np, cv2
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, AQ + '/../montserrat']
import camara as C
import importlib.util as iu; _e = iu.spec_from_file_location('papeles', AQ + '/../montserrat/compone.py'); K = iu.module_from_spec(_e); _e.loader.exec_module(K)      # las tiras de papel y el grano, de Montserrat
(W, H), FPS = (2160, 3840) if os.environ.get('GRANDE') else (1080, 1920), 30; ALTO = int(os.environ.get('ALTO', 1280)); en, sua, lin, suave = C.en, C.sua, C.lin, C.suave; cv2.setNumThreads(1)
FIN = C.FIN; M0 = C.MESA; VV = C.vuelta()
# ---------------------------------------------------------------- la sala: una foto con fondo. Lo cercano se mueve más
F = cv2.imread(AQ + '/baja/real/lonja.jpg')[..., ::-1]; FH, FW = F.shape[:2]
def suaviza(q):
    """Quita el grano y deja los bordes: la foto se ve a su tamaño, muy cerca."""
    a = cv2.fastNlMeansDenoisingColored(q, None, 8, 9, 7, 21).astype(np.float32); a = a + .55 * (a - cv2.GaussianBlur(a, (0, 0), 2.2)); h, w = a.shape[:2]; m = np.clip(np.minimum(np.minimum(np.arange(h), h - 1 - np.arange(h))[:, None], np.arange(w)[None]) / 60, 0, 1)[..., None]; return np.clip(q * (1 - m) + a * m, 0, 255).astype(np.uint8)
def limpia():
    f = AQ + '/baja/real/lonja-l.png'                                      # de cerca, la foto tiene mucho grano
    if not os.path.exists(f): q = F[..., ::-1].copy(); y0, x0 = int(FH * .56), int(FW * .80); q[y0:int(FH * .86), x0:] = suaviza(q[y0:int(FH * .86), x0:]); cv2.imwrite(f, q)
    return cv2.imread(f)[..., ::-1]
CERCA = [(1.0, [(.505, .32), (.59, .32), (.601, .6), (.612, .8), (.632, 1.01), (.508, 1.01), (.505, .6)]), (.92, [(.485, .235), (.62, .235), (.59, .325), (.505, .325)]), (.98, [(.315, .305), (.44, .43), (.437, .525), (.30, .532), (.165, .52), (.165, .43)]),
         (.62, [(.285, .53), (.352, .53), (.343, .65), (.333, .8), (.323, 1.01), (.238, 1.01), (.262, .75), (.275, .6)]), (.45, [(.16, .635), (.217, .635), (.203, .8), (.183, 1.01), (.103, 1.01), (.14, .8)]), (.28, [(.083, .72), (.13, .72), (.10, .85), (.08, 1.01), (.028, 1.01)]),
         (.50, [(.718, .575), (.778, .575), (.803, .75), (.815, .9), (.832, 1.01), (.775, 1.01), (.745, .75)]), (.22, [(.825, .71), (.862, .71), (.885, .85), (.912, 1.01), (.882, 1.01), (.858, .85)]), (.75, [(.095, .59), (.165, .67), (.16, .725), (-.01, .728), (-.01, .655)]), (.50, [(.68, .64), (.762, .72), (.755, .775), (.615, .775), (.61, .715)])]
def fondo_de():
    w, h = 1040, 1560; D = np.interp(np.arange(h) / h, [0, .35, .62, .74, 1], [.62, .42, .16, 0, 0]).astype(np.float32)[:, None].repeat(w, 1)
    for z, P in sorted(CERCA, key=lambda q: q[0]): m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [np.int32([(x * w, y * h) for x, y in P])], 1); m = cv2.GaussianBlur(m, (0, 0), 3.2); D = D * (1 - m) + z * m
    return cv2.GaussianBlur(D, (0, 0), 2.2)
# las letras doradas de la franja, y solo ellas
IZQ = [(-.005, .7155), (.07, .7195), (.20, .7345), (.36, .745), (.50, .756), (.66, .771), (.66, .784), (.50, .770), (.36, .760), (.20, .750), (.07, .7345), (-.005, .7315)]; DER = [(.798, .7305), (.866, .712), (.934, .690), (1.005, .664), (1.005, .682), (.934, .707), (.866, .728), (.798, .746)]
def letras_de(f):
    m = np.zeros((FH, FW), np.uint8); [cv2.fillPoly(m, [np.int32([(x * FW, y * FH) for x, y in P])], 255) for P in (IZQ, DER)]; q = f.astype(np.float32); l = q @ np.array([.45, .45, .1], np.float32); b = cv2.GaussianBlur(l, (0, 0), 16); a = np.clip((l - b * 1.02) / 26, 0, 1) * (cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32) / 255)
    e = np.clip((92 - b) / 20, 0, 1); return a * e                         # sólo donde el fondo es la franja oscura
_c = {}
def piezas():
    if not _c: f = limpia(); _c['f'] = f; _c['f2'] = cv2.resize(f, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); _c['d'] = fondo_de(); l = letras_de(f); _c['l'] = l; _c['l2'] = cv2.resize(l, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); h = cv2.resize(l, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); _c['h'] = np.clip(cv2.GaussianBlur(h, (0, 0), 7) * 2.6, 0, 1.4)
    return _c
P0, PROF, TAM = C.P0, C.PROF, C.TAM; HOND = .13                       # el punto de la foto que cae en el centro del móvil · lo honda que está la sala · su ancho · lo que sobresale lo más cercano: con .46, al inclinar el móvil la bóveda y las letras se derretían
#        cuándo (en el vídeo) · centro x y · ancho que se ve, en tantos por uno de la foto
t0 = M0 + C.DENTRO + .35
DENT = [(t0, None), (en('v4', 'cerraban'), .415, .665, .375), (en('v4', 'mercaderes'), .455, .668, .36), (en('v4', 'avisaba'), .915, .698, .185), (en('v4', 'se') - .05, .922, .696, .163), (en('v4', 'tendrá') + .25, .56, .60, .55), (en('v5') - .1, .52, .60, .59), (en('v5', 'ahí') + .10, .428, .70, .375), (C.VUELVE + M0, *C.LETRAS)]
def ojo(t):
    """Dónde está la cámara, en la mesa y dentro. Devuelve ojo, ejes, y la foto: su altura, su ancho y su centro."""
    q = t - M0; ab = sua(lin(q, C.ENCIENDE + .25, C.DENTRO - .1)); z = .27 - PROF * ab; tam = 3.9 + (TAM - 3.9) * ab
    if t < t0 or q >= C.VUELVE - 1e-6: o, m = C.fuera(q); return o, C.base(o, m), z, tam
    k = tam / (2 * C.TG * W / H); o, m = C.fuera(C.DENTRO + .35); ini = (t0, *a_foto(o, tam), (o[2] - z) / k); u, v, w = suave([ini] + DENT[1:], t); x, y = (u - P0[0]) * tam, -(v - P0[1]) * tam * FH / FW; c, s = math.cos(C.GIRO), math.sin(C.GIRO); o = (x * c - y * s, x * s + y * c, z + w * k); return o, C.base(o, (o[0] - .0001 * -s, o[1] + .0001 * c, z)), z, tam
def a_foto(o, tam): c, s = math.cos(C.GIRO), math.sin(C.GIRO); x, y = o[0] * c + o[1] * s, -o[0] * s + o[1] * c; return P0[0] + x / tam, P0[1] - y / (tam * FH / FW)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); RX, RY = (xx + .5 - W / 2) / (H / 2) * C.TG, -(yy + .5 - H / 2) / (H / 2) * C.TG
def sala(t):
    P = piezas(); o, (r, u, f), z, tam = ojo(t); d = [RX * r[i] + RY * u[i] + f[i] for i in range(3)]; s = (z - o[2]) / np.minimum(d[2], -.05); X, Y = o[0] + d[0] * s, o[1] + d[1] * s; c, n = math.cos(C.GIRO), math.sin(C.GIRO); a = FH / FW
    U, V = P0[0] + (X * c + Y * n) / tam, P0[1] - (-X * n + Y * c) / (tam * a); cu, cv = a_foto(o, tam); Z = o[2] - z; hd = HOND * tam / TAM * min(1, Z / 2.2); dh, dw = P['d'].shape; u1, v1 = U, V
    for _ in range(5): D = cv2.remap(P['d'], u1 * dw - .5, v1 * dh - .5, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); q = (Z - D * hd) / Z; u1, v1 = cu + (U - cu) * q, cv + (V - cv) * q
    an = float(abs(u1[H // 2, -1] - u1[H // 2, 0])) * FW / W; f, l, e = (P['f'], P['l'], 1) if an < 1.7 else (P['f2'], P['l2'], .5); R = lambda im, e, i=cv2.INTER_LINEAR: cv2.remap(im, u1 * FW * e - .5, v1 * FH * e - .5, i, borderMode=cv2.BORDER_REFLECT)
    o = R(f, e, cv2.INTER_CUBIC if an < 1.05 else cv2.INTER_LINEAR).astype(np.float32); L, B = R(l, e), R(P['h'], .25); b = brillo(t, u1); o = o * (1 - (.15 + .14 * sua(lin(t, en('v4', 'tendrá'), en('v4', 'tendrá') + 1.2))) * min(1.2, float(b.max())) * (1 - np.clip(L + B, 0, 1))[..., None])
    return o + (np.clip(L, 0, 1) * b)[..., None] * np.array([150, 112, 40], np.float32) + (B * b)[..., None] * np.array([58, 34, 6], np.float32)
def brillo(t, u):
    """Cuánto lucen las letras: al nombrarlas, de izquierda a derecha; y con «no engañe», las de «non decipit»."""
    k = np.zeros_like(u)
    if t < M0: return .30 + .85 * np.clip((lin(t, 0, 1.1) * .36 - (u - .30)) / .05, 0, 1)
    a = en('v3', '¿Veis'); k = 1.35 * np.clip((sua(lin(t, a - .1, a + .75)) * 1.3 - u) / .15, 0, 1) * (1 - .45 * sua(lin(t, en('v4', 'mercaderes'), en('v4', 'mercaderes') + .8)))
    a = en('v4', 'no') - .1; w = sua(lin(t, a, a + .5)) * (1 - sua(lin(t, en('v4', 'tendrá'), en('v4', 'tendrá') + .7))); k = np.maximum(k * (1 - .5 * w), w * 1.25 * np.clip((u - .926) / .008, 0, 1)); a = en('v4', 'tendrá') + .1; k = np.maximum(k, sua(lin(t, a, a + 1.1)) * 1.45 * (1 - .75 * sua(lin(t, a + 1.7, a + 2.6)))); a = en('v5', 'ahí') - .1; return np.maximum(k, 1.5 * np.clip((sua(lin(t, a, a + .8)) * .45 - (u - .22)) / .06, 0, 1))
_g = []
def guia(t):
    """La pantalla de la app, tumbada en el cristal del móvil."""
    if not _g:
        i = cv2.imread(AQ + '/baja/movil.png')[..., ::-1]
        while i.shape[1] > 90: _g.append(i); i = cv2.pyrDown(i)
    q = t - M0; T = max((v for v in VV if v <= q + .002), default=VV[0]); o, m = C.fuera(T); r, u, f = C.base(o, m); d = [RX * r[i] + RY * u[i] + f[i] for i in range(3)]; s = (.27 - o[2]) / np.minimum(d[2], -.05); X, Y = o[0] + d[0] * s, o[1] + d[1] * s; c, n = math.cos(C.GIRO), math.sin(C.GIRO); U, V = (X * c + Y * n) / C.PW + .5, .5 - (-X * n + Y * c) / C.PH
    an = 1179 * float(abs(U[H // 2, W // 2 + 40] - U[H // 2, W // 2 - 40])) / 80; k = min(len(_g) - 1, max(0, int(math.log2(max(1, an)) + .35))); i = _g[k]; h, w = i.shape[:2]; return cv2.remap(i, U * w - .5, V * h - .5, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) * np.array([.955, .945, .92], np.float32)
_m = {}
def mesa(q):
    T = max((v for v in VV if v <= q + .002), default=VV[0]) if q > 9 else q if q > 4.4 else math.floor(q * 15 + 1e-6) / 15; n = f'{round(round(T, 4) * 1000):05d}'
    if n not in _m:
        _m.clear(); d = f'{AQ}/baja/t{ALTO}/{n}'; L = [cv2.imread(d + s) for s in ('.png', '-m.png')]; assert L[0] is not None, d; _m[n] = (cv2.resize(L[0][..., ::-1], (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32), None if L[1] is None else np.clip(cv2.resize(L[1][..., 1], (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 250, 0, 1))
    return _m[n]
hook = lambda t: suave([(0, .395, .745, .27), (M0 + .1, .425, .752, .178)], t)
def fondo(t):
    if t < M0:                                                             # el principio: las letras, de cerca
        P = piezas(); u, v, w = hook(t); U, V = u + (xx / W - .5) * w, v + (yy / H - .5) * w * H / W * FW / FH; im = cv2.remap(P['f'], U * FW, V * FH, cv2.INTER_LINEAR).astype(np.float32); L, B = cv2.remap(P['l'], U * FW, V * FH, cv2.INTER_LINEAR), cv2.remap(P['h'], U * FW / 4, V * FH / 4, cv2.INTER_LINEAR); b = brillo(t, U); im = im * (1 - .28 * (1 - np.clip(L + B, 0, 1)))[..., None]; return im + (L * b)[..., None] * np.array([150, 112, 40], np.float32) + (B * b)[..., None] * np.array([58, 34, 6], np.float32), 'sala'
    q = t - M0
    if C.DENTRO + 1e-6 <= q < VV[0] - .002:
        g = rapido(t); v = [sala(t + k * .6 / FPS / g) for k in range(g)]; return sum(v) / len(v), 'sala'
    a, m = mesa(q); o = grada(a)
    if m is not None: e = sua(lin(q, C.ENCIENDE, C.ENCIENDE + .35)); g = sua(lin(q, C.GUIA, C.GUIA + .4)); s = cala(sala(t)) if g < 1 else 0; s = s * (1 - g) + guia(t) * g if g else s; o = o + (s - o) * (m * e)[..., None]
    return o, 'mesa'
def rapido(t):
    """Cuántas fotos hay que sumar para que la estela no se vea a saltos."""
    a, b = ojo(t)[0], ojo(t + 1 / FPS)[0]; return 1 if math.dist(a, b) < .03 else min(9, 2 + int(math.dist(a, b) / .02))
def grada(o): o = o / 255; m = o.mean(-1, keepdims=True); o = np.clip(m + (o - m) * 1.12, 0, 1) ** 1.06; return 255 * (o + .10 * (o - .5) * (4 * o * (1 - o)))
def cala(o): return np.clip(o, 0, 300) * np.array([1.03, 1.0, .93], np.float32)
D = K.D; R = [D(0, M0, [(0, 'En Valencia'), (en('v1', 'hay') - .05, 'hay una pared'), (en('v1', 'que') - .05, 'que promete'), (en('v1', 'la') - .05, 'la vida eterna')], 330, 104),
     D(M0, en('v2', 'Hoy') - .06, [(M0, 'Soy la audioguía de Nomad')], 330, 88), D(en('v2', 'Hoy') - .06, en('v3') - .06, [(en('v2', 'Hoy') - .06, 'Hoy paramos aquí'), (en('v2', 'en') - .05, 'en la Lonja de la Seda')], 330, 92),
     D(en('v3') - .06, en('v3', '¿Veis') - .06, [(en('v3') - .06, 'Mirad arriba')], 625, 104), D(en('v3', '¿Veis') - .06, en('v4') - .1, [(en('v3', '¿Veis') - .06, '¿Veis esas letras?')], 330, 104),
     D(en('v4') - .1, en('v4', 'Y') - .06, [(en('v4') - .1, 'Aquí cerraban sus tratos'), (en('v4', 'los') - .05, 'los mercaderes')], 330, 88), D(en('v4', 'Y') - .06, en('v4', 'el') - .08, [(en('v4', 'Y') - .06, 'Y la pared'), (en('v4', 'les') - .05, 'les avisaba')], 330, 100),
     D(en('v4', 'el') - .08, en('v4', 'y') - .06, [(en('v4', 'el') - .08, 'El que no engañe'), (en('v4', 'se') - .05, 'se hará rico')], 330, 100), D(en('v4', 'y') - .06, en('v5') - .08, [(en('v4', 'y') - .06, 'y tendrá'), (en('v4', 'la', 2) - .05, 'la vida eterna')], 330, 112),
     D(en('v5') - .08, en('v5', 'Por') - .08, [(en('v5') - .08, 'Más de 500 años después'), (en('v5', 'ahí') - .06, 'ahí sigue')], 330, 92), D(en('v5', 'Por') - .08, en('v6') - .08, [(en('v5', 'Por') - .08, 'Por si acaso')], 330, 120),
     D(en('v6', 'vais') - .06, en('v6', '¿Dónde') - .08, [(en('v6', 'vais') - .06, 'Vais juntos'), (en('v6', 'os') - .05, 'os paráis'), (en('v6', 'y') - .05, 'y yo os lo cuento')], 440, 78), D(en('v6', '¿Dónde') - .08, 99, [(en('v6', '¿Dónde') - .08, '¿Dónde paramos ahora?')], 440, 92)]
K.R = R; K.FIJOS = [(en('v4', 'no') - .05, en('v4', 'se') + .22, 600, 1345, '«non decipit»: no engaña', 70, True, False), (en('v6') - .08, 99, 540, 300, 'Así son las guías de Nomad', 88, True, True)]
def cuadro(n):
    t = n / FPS; o, k = fondo(t); o = cala(o) if k == 'sala' else o; o = o * K.VI; g = K._g[(n // 2) % 5]; l = o.mean(-1) / 255; o = o + (g * (2.4 + 3.0 * (1 - np.abs(2 * l - 1))))[..., None]; K.letreros(o, t); return np.clip(o, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    if sys.argv[1] == 'ver':
        S = [float(x) for x in sys.argv[2].split(',')]; o = np.full((800, len(S) * 460 - 10, 3), 255, np.uint8)
        for i, t in enumerate(S): o[:, i * 460:i * 460 + 450] = cv2.resize(cuadro(round(t * FPS)), (450, 800), interpolation=cv2.INTER_AREA)
        cv2.imwrite(sys.argv[3], o[..., ::-1], [1, 92])
    else:
        i, n = int(sys.argv[1]), int(sys.argv[2]); os.makedirs(AQ + '/f', exist_ok=True); N = round(FIN * FPS)
        for q in range(N * i // n, N * (i + 1) // n): cv2.imwrite(f'{AQ}/f/{q:04d}.jpg', cuadro(q)[..., ::-1], [1, 95])
        print('hechas', i, N)
