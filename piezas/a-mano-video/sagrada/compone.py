"""El teatro de la Sagrada Família: el grupo, de pie en el borde del mapa, y detrás la iglesia de cada año, con fotos de verdad. Por medio, la mesa y el móvil.
   PY=<python con opencv, numpy y Pillow>   $PY compone.py <i> <de>  -> f/%04d.jpg      $PY compone.py ver 1.2,5,9 salida.jpg"""
import sys, os, math, zlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); import camara as C
import importlib.util as iu; _e = iu.spec_from_file_location('papeles', AQ + '/../montserrat/compone.py'); K = iu.module_from_spec(_e); _e.loader.exec_module(K)      # las tiras de papel y el grano, de Montserrat
W, H, FPS = 1080, 1920, 30; ALTO = int(os.environ.get('ALTO', 1280)); en, sua, lin = C.en, C.sua, C.lin; cv2.setNumThreads(1); FIN = C.FIN; M0 = C.MESA; VV = C.vuelta(); EE = [v for v in C.tiempos() if v < 9]; T_IN = M0 + C.ENTRA; T_OUT = M0 + C.VUELVE
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
sale = lambda u: 1 - (1 - min(1, max(0, u))) ** 3
salto = lambda t, n=12: math.floor(t * n + 1e-6) / n                      # lo de papel se mueve a saltos, como en los otros
_f = {}
def lee(f): 
    if f not in _f: _f[f] = cv2.imread(f)[..., ::-1]
    return _f[f]
def pon(o, im, cx, cy, s, m=None, giro=0, mult=False):
    """Pega im (o la multiplica) con su centro en cx, cy y a escala s."""
    h, w = im.shape[:2]; A = cv2.getRotationMatrix2D((w / 2, h / 2), giro, s); A[:, 2] += (cx - w / 2, cy - h / 2); q = cv2.GaussianBlur(im, (0, 0), .45 / s) if s < .75 else im
    p = cv2.warpAffine(q.astype(np.float32), A, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine((np.ones((h, w), np.float32) if m is None else m), A, (W, H), flags=cv2.INTER_LINEAR)[..., None]; a = np.clip(a, 0, 1)
    o[:] = o * (1 - a + a * p / 255) if mult else o * (1 - a) + p * a; return o
# ---------------------------------------------------------------- el suelo: el grupo en el borde del mapa (escena.py grupo)
SUELO = 1160
def suelo(o, t, dy=0, z=1.0):
    n = int(t * 4) % 4; k = ('g', n)
    if k not in _f: g = cv2.imread(f'{AQ}/baja/g{n}.png', -1).astype(np.float32); _f[k] = (np.concatenate([g[..., 2::-1], g[-1:, :, 2::-1].repeat(260, 0)], 0), np.concatenate([g[..., 3], g[-1:, :, 3].repeat(260, 0)], 0) / 255)
    p, a = _f[k]; h, w = a.shape; A = np.float32([[z, 0, W / 2 - w / 2 * z], [0, z, SUELO + 420 - 420 * z + dy]]); p = cv2.warpAffine(p, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine(a, A, (W, H), flags=cv2.INTER_LINEAR)[..., None]; o[:] = o * (1 - a) + p * a; return o
# ---------------------------------------------------------------- hoy: la foto del dueño, con más cielo por arriba
def hoy_foto():
    if 'hoy' not in _f:
        q = cv2.imread(AQ + '/../../../banco/fotos/historia/f-sagrada-pasion.jpg'); m = np.zeros(q.shape[:2], np.uint8); m[0:115, 0:58] = 255; q = cv2.inpaint(q, m, 9, cv2.INPAINT_TELEA); E = 420      # fuera la ramita de la esquina
        c = cv2.GaussianBlur(cv2.resize(q[:280][::-1], (q.shape[1], E)), (0, 0), 28); c = np.concatenate([c, q], 0).astype(np.float32); b = cv2.GaussianBlur(c, (0, 0), 28); a = np.clip((np.arange(len(c)) - E - 10) / 150, 0, 1)[:, None, None]; c = b * (1 - a) + c * a; _f['hoy'] = np.clip(c + np.random.RandomState(4).normal(0, 1.2, c.shape[:2])[..., None], 0, 255).astype(np.float32)[..., ::-1]
    return _f['hoy']
def hoy(o, dy, z): f = hoy_foto(); h, w = f.shape[:2]; A = np.float32([[z, 0, W / 2 - w / 2 * z], [0, z, dy - 420 * z]]); o[:] = cv2.warpAffine(f, A, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return o
# ---------------------------------------------------------------- las fotos de época: tinta en un papel viejo
def papel():
    if 'papel' not in _f: r = np.random.RandomState(3); g = lambda s, a: cv2.resize(cv2.GaussianBlur(r.normal(0, 1, (H // 4, W // 4)).astype(np.float32), (0, 0), s), (W, H), interpolation=cv2.INTER_CUBIC) * a; _f['papel'] = np.array([233, 222, 197], np.float32) + (g(40, 60) + g(9, 14) + cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .9) * 4)[..., None]
    return _f['papel'].copy()
def tinta(f, r, negro, blanco, gama=1.0, borde=90, sem=1, abajo=False):
    """La foto en gris, con el cielo llevado al blanco del papel y los bordes que se pierden. r: el trozo que se usa (x0, y0, x1, y1), de 0 a 1."""
    k = ('t', f)
    if k not in _f:
        q = cv2.imread(f'{AQ}/fotos/{f}.jpg', 0).astype(np.float32); h, w = q.shape; q = q[int(r[1] * h):int(r[3] * h), int(r[0] * w):int(r[2] * w)]; h, w = q.shape; z = 1080 / w * 1.0
        if z < 1: q = cv2.resize(q, None, fx=z, fy=z, interpolation=cv2.INTER_AREA)
        if f == '1917': q = q + 1.1 * (q - cv2.GaussianBlur(q, (0, 0), 3.0)) + .6 * (q - cv2.GaussianBlur(q, (0, 0), 1.2))      # ésta es la foto de una página, y está blanda
        if z > 1: q = cv2.fastNlMeansDenoising(q.astype(np.uint8), None, 5, 5, 15).astype(np.float32); q = cv2.resize(q, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC); q = q + .6 * (q - cv2.GaussianBlur(q, (0, 0), 2.2))
        h, w = q.shape; q = np.clip((q - negro) / (blanco - negro), 0, 1) ** gama; b = borde; R = np.random.RandomState(sem); n = cv2.resize(cv2.GaussianBlur(R.normal(0, 1, (h // 8 + 1, w // 8 + 1)).astype(np.float32), (0, 0), 3.0), (w, h), interpolation=cv2.INTER_CUBIC); n = n / np.abs(n).max() * b * .7
        Y, X = np.mgrid[0:h, 0:w].astype(np.float32); d = np.minimum(np.minimum(X, w - 1 - X), Y); d = d if abajo else np.minimum(d, h - 1 - Y); m = np.clip((d + n - b * .35) / b, 0, 1); m = m * m * (3 - 2 * m); c = 1 - (1 - q) * m; _f[k] = np.stack([c * 226 + 29, c * 235 + 20, c * 243 + 12], -1).astype(np.float32) * 1.0
        _f[k][..., :] = np.where(c[..., None] > .995, 255, _f[k])
    return _f[k]
def color(f, r, borde, sem):
    k = ('t', f)
    if k not in _f: q = lee(f'{AQ}/../../../banco/fotos/historia/{f}.jpg').astype(np.float32); h, w = q.shape[:2]; q = q[int(r[1] * h):int(r[3] * h), int(r[0] * w):int(r[2] * w)]; h, w = q.shape[:2]; n = cv2.GaussianBlur(np.random.RandomState(sem).normal(0, 1, (h // 8 + 1, w // 8 + 1)).astype(np.float32), (0, 0), 3.0); n = cv2.resize(n, (w, h)); n = n / np.abs(n).max() * borde * .7; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); m = np.clip((np.minimum(np.minimum(X, w - 1 - X), Y) + n - borde * .35) / borde, 0, 1)[..., None]; m = m * m * (3 - 2 * m); l = cv2.GaussianBlur(q.mean(-1), (0, 0), 4); d = ((l < 118) & (Y < h * .30) & (X < w * .56) & (Y < h * (.34 - .30 * X / w))).astype(np.float32); d = np.clip(cv2.GaussianBlur(cv2.dilate(d, np.ones((25, 25))), (0, 0), 11) * 1.3, 0, 1)[..., None]; _f[k] = 255 - (255 - np.clip(q * 1.12 + 6, 0, 255)) * m * (1 - d)      # fuera las ramas de arriba: parecían humo
    return _f[k]
A85, A26, A19, HOY = en('v5') - .10, en('v6') - .10, en('v3') - .10, en('v8') - .10
exec(open(AQ + '/obras.py').read())                                         # las fotos, con su sitio y su momento
def obras(o, t):
    """La iglesia crece: cada foto sube desde detrás del mapa y la de antes se borra."""
    o[:] = papel(); i = max(k for k, q in enumerate(OBRA) if q[0] <= t + 1e-6 or k == 0)
    for j in (i - 1, i):
        if j < 0: continue
        a, f, cx, base, s, dur = OBRA[j]; u = sale((salto(t, 15) - a) / dur) if j == i and j else 1.0; v = 1 - (sale((salto(t, 15) - OBRA[i][0]) / OBRA[i][5]) if j < i else 0)
        if v <= .02: continue
        im = TINTAS[f]() ; h = im.shape[0] * s; p = 255 - (255 - im) * v if v < 1 else im; pon(o, p, cx, base - h / 2 + (1 - u) * min(h, 900) * .85, s, mult=True)
    return o
# ---------------------------------------------------------------- la solicitud, que se queda esperando
def ficha(sello=0, tasa=False):
    k = ('ficha', bool(sello), tasa)
    if k not in _f:
        S = 2; w, h = 452, 330; r = np.random.RandomState(6); p = np.array([248, 243, 230], np.float32) + cv2.GaussianBlur(r.normal(0, 1, (h * S, w * S)).astype(np.float32), (0, 0), 12)[..., None] * 24; im = Image.fromarray(np.clip(p, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); I = (30, 27, 24); L = lambda y, x0=34, c=(150, 140, 120): [d.ellipse((x * S, y * S, x * S + 4, y * S + 4), fill=c) for x in range(x0, w - 32, 7)]
        d.rectangle((14 * S, 14 * S, (w - 14) * S, (h - 14) * S), outline=(120, 110, 92), width=3); d.text((w / 2 * S, 62 * S), 'Building permit', font=K.letra(58 * S), fill=I, anchor='mm'); d.line((34 * S, 100 * S, (w - 34) * S, 100 * S), fill=(120, 110, 92), width=3)
        for y, a, b in ((152, 'Asked for', '1885'), (226, 'Answer', '')): d.text((34 * S, y * S), a, font=K.letra(29 * S, 'sans'), fill=(84, 74, 58), anchor='ls'); L(y + 5, 188); d.text((212 * S, (y - 2) * S), b, font=K.letra(56 * S), fill=(28, 52, 120), anchor='ls')
        if sello:
            q = Image.new('RGBA', (300 * S, 116 * S)); e = ImageDraw.Draw(q); V = (18, 98, 82, 235); e.rounded_rectangle((6, 6, 300 * S - 7, 116 * S - 7), 22, outline=V, width=11); e.text((150 * S, 58 * S), 'SIGNED 2019', font=K.letra(42 * S, 'sans'), fill=V, anchor='mm'); q = np.asarray(q.rotate(7, expand=True, resample=Image.BICUBIC)).astype(np.float32); n = cv2.GaussianBlur(r.normal(0, 1, q.shape[:2]).astype(np.float32), (0, 0), 2.2); a = q[..., 3:] / 255 * np.clip(.94 + n[..., None] * .55, .35, 1); im = np.asarray(im).astype(np.float32); y, x = 172 * S, 128 * S; z = im[y:y + q.shape[0], x:x + q.shape[1]]; a = a[:z.shape[0], :z.shape[1]]; z[:] = z * (1 - a) + z * a * np.array(V[:3], np.float32) / 255 * .75 + a * .25 * np.array(V[:3], np.float32)
        im = np.asarray(im).astype(np.float32); _f[k] = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
    return _f[k]
PIDE = en('v5', 'permit') - .25; SELLA = en('v3', 'signs') - .02
def pon_ficha(o, t, dy=0):
    if not PIDE <= t < HOY + .3: return
    q = salto(t, 15); u = sale((q - PIDE) / .30); g = -3.2 + 5 * (1 - u); x, y = FICHA; s = 1.0
    for a in [k[0] for k in OBRA if k[0] > PIDE + .3]:                      # cada año que pasa la mueve un poco
        w = q - a
        if 0 <= w < .30: g += 2.2 * math.cos(w * 40) * (1 - w / .30); y += 5 * (1 - w / .30)
    if SELLA <= t < SELLA + .16: s = .955
    im = ficha(t >= SELLA); h, w = im.shape[:2]; m = np.pad(np.ones((h - 2, w - 2), np.float32), 1); x -= (1 - u) * 560; so = np.zeros_like(im); M = cv2.GaussianBlur(np.pad(m, 40), (0, 0), 14) * .42; pon(o, np.zeros((*M.shape, 3), np.float32) + 20, x + 9, y + 14 + dy, s, M, g); pon(o, im, x, y + dy, s, m, g)
# ---------------------------------------------------------------- el teatro entero en un momento
def teatro(t):
    o = np.zeros((H, W, 3), np.float32)
    if t < C.INICIO + .5:                                            # el principio: cerca del grupo, y la cámara sube
        u = sua(lin(t, .15, 1.6)); v = lin(t, 0, 3.2); z = 1.30 - .27 * u + .03 * v; hoy(o, 40 + 130 * u + 130 * (1 - u) * -1.55, z); return suelo(o, t, -30 * (1 - u) + 46 * u, 1.12 - .10 * u)
    if t < HOY:
        a = OBRA[0][0]; z = 1 + .012 * math.sin(t * .8); obras(o, t); suelo(o, t, 0, 1.0 + .006 * math.sin(t * .9 + 1))
        for b in (SELLA,):
            if b <= t < b + .22: d = 9 * (1 - (t - b) / .22) * math.cos((t - b) * 90); o = cv2.warpAffine(o, np.float32([[1, 0, 0], [0, 1, d]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
        pon_ficha(o, t); return o
    u = sua(lin(t, HOY, HOY + 2.0)); w = sale((salto(t, 15) - HOY) / .34); hoy(o, 60 + 300 * u, 1.16 - .12 * u)
    if w < 1: q = np.zeros_like(o); obras(q, HOY - .01); k = int((1 - w) * 1500); o[:k] = q[:k] if k else o[:k]      # la de hoy sube y tapa las obras
    return suelo(o, t, 90 * u, 1.02 + .02 * u)
# ---------------------------------------------------------------- lo mismo, visto a través del cristal del móvil
RX, RY = (xx + .5 - W / 2) / (H / 2) * C.TG, -(yy + .5 - H / 2) / (H / 2) * C.TG; CUBRE = C.PH * 9 / 16 * 1.01
def cristal(t, T=None):
    q = (t if T is None else T) - M0; o, m = C.fuera(q); r, u, f = C.base(o, m); ab = sua(lin(q, C.PULSA - .1, C.ENTRA - .1)) if q < 9 else 1 - sua(lin(q, C.VUELVE, C.VUELVE + 1.05)); z = .27 + (C.Z_ - .27) * ab; an = max(CUBRE + (C.ANCHO - CUBRE) * ab, min(CUBRE / (o[2] - .27), C.ANCHO / (2.0 - C.Z_)) * (o[2] - z))      # lo de dentro llena siempre el cristal
    d = [RX * r[i] + RY * u[i] + f[i] for i in range(3)]; s = (z - o[2]) / np.minimum(d[2], -.05); X, Y = o[0] + d[0] * s, o[1] + d[1] * s; c, n = math.cos(C.GIRO), math.sin(C.GIRO); e = C.ENTRA if q < 9 else C.VUELVE; oe, me = C.fuera(e); s = (C.Z_ - oe[2]) / (me[2] - oe[2]); cx, cy = (oe[0] + (me[0] - oe[0]) * s) * ab, (oe[1] + (me[1] - oe[1]) * s) * ab; X, Y = X - cx, Y - cy
    U, V = (X * c + Y * n) / an + .5, .5 - (-X * n + Y * c) / (an * H / W); i = teatro(t); es = float(abs(U[H // 2, W // 2 + 40] - U[H // 2, W // 2 - 40])) * W / 80
    if es > 1.3: i = cv2.GaussianBlur(i, (0, 0), .42 * es)
    return cv2.remap(i, U * W - .5, V * H - .5, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
# ---------------------------------------------------------------- la app en la pantalla: «Guías» y, al darle a escuchar, la primera parada
_g = {}
BOTON = (.0508, .8125, .4861, .8685)                                       # «Listen for free», en tantos por uno de la pantalla
def pantallas(n, pulsa=0):
    """La captura, y con el dedo encima del botón: se hunde y se apaga un poco."""
    k = (n, round(pulsa, 1))
    if k not in _g:
        i = cv2.imread(f'{AQ}/baja/app-{n}.png')[..., ::-1].copy(); h, w = i.shape[:2]
        if pulsa:
            x0, y0, x1, y1 = int(BOTON[0] * w), int(BOTON[1] * h), int(BOTON[2] * w), int(BOTON[3] * h); z = 1 - .07 * k[1]; q = i[y0:y1, x0:x1]; m = np.zeros(q.shape[:2], np.uint8); R = (y1 - y0) // 2; cv2.rectangle(m, (R, 0), (x1 - x0 - R, y1 - y0), 255, -1); [cv2.circle(m, (c, R), R, 255, -1, cv2.LINE_AA) for c in (R, x1 - x0 - R - 1)]; fo = i[y0 - 3, x0 + 40].astype(np.float32); u = np.float32([[z, 0, (x1 - x0) * (1 - z) / 2], [0, z, (y1 - y0) * (1 - z) / 2]]); q = cv2.warpAffine(q, u, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA).astype(np.float32) * (1 - .22 * k[1]); m = cv2.warpAffine(m, u, (x1 - x0, y1 - y0)).astype(np.float32)[..., None] / 255; i[y0:y1, x0:x1] = q * m + fo * (1 - m)
            c = (int((x0 + x1) / 2 + w * .06), int((y0 + y1) / 2 + 6)); d = i.astype(np.float32); a = np.zeros(i.shape[:2], np.float32); cv2.circle(a, c, int(w * .062), 1, -1, cv2.LINE_AA); a = cv2.GaussianBlur(a, (0, 0), 3)[..., None] * .55 * k[1]; i = np.clip(d * (1 - a) + np.array([16, 118, 108], np.float32) * a, 0, 255).astype(np.uint8)      # la huella del dedo, con el verde de la app
        L = [i]
        while L[-1].shape[1] > 90: L.append(cv2.pyrDown(L[-1]))
        _g[k] = L
    return _g[k]
def plano(t, n, pulsa=0, T=None):
    """Una pantalla de la app, tumbada en el cristal."""
    L = pantallas(n, pulsa); o, m = C.fuera((t if T is None else T) - M0); r, u, f = C.base(o, m); d = [RX * r[i] + RY * u[i] + f[i] for i in range(3)]; s = (.27 - o[2]) / np.minimum(d[2], -.05); X, Y = o[0] + d[0] * s, o[1] + d[1] * s; c, k = math.cos(C.GIRO), math.sin(C.GIRO); U, V = (X * c + Y * k) / C.PW + .5, .5 - (-X * k + Y * c) / C.PH
    an = 1179 * float(abs(U[H // 2, W // 2 + 40] - U[H // 2, W // 2 - 40])) / 80; j = min(len(L) - 1, max(0, int(math.log2(max(1, an)) + .35))); i = L[j]; h, w = i.shape[:2]; return cv2.remap(i, U * w - .5, V * h - .5, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
T_PULSA, T_TOCA = M0 + C.PULSA, M0 + C.TOCA; dedo = lambda t, a: sua(lin(t, a - .16, a)) * (1 - sua(lin(t, a + .10, a + .26)))
def movil(t, T=None):
    """Lo que hay en el cristal: «Guías», la historia, otra vez «Guías» y la parada que suena."""
    if t < M0 + C.ENTRA: w = sua(lin(t, T_PULSA + .10, T_PULSA + .42)); a = plano(t, 'guias', dedo(t, T_PULSA), T) if w < 1 else 0; b = cristal(t, T) if w > 0 else 0; return a * (1 - w) + b * w
    w = sua(lin(t, T_OUT + .42, T_OUT + .80)); v = sua(lin(t, T_TOCA + .12, T_TOCA + .40)); o = cristal(t, T) * (1 - w) if w < 1 else 0
    if w > 0: a = plano(t, 'guias', dedo(t, T_TOCA), T) if v < 1 else 0; b = plano(t, 'parada', 0, T) if v > 0 else 0; o = o + (a * (1 - v) + b * v) * w
    return o
_m = {}
def mesa(q):
    T = max((v for v in VV if v <= q + .002), default=VV[0]) if q > 9 else (max((v for v in EE if v <= q + .002), default=EE[0])); n = f'{round(round(T, 4) * 1000):05d}'
    if n not in _m:
        _m.clear(); d = f'{AQ}/baja/t{ALTO}/{n}'; L = [cv2.imread(d + s) for s in ('.png', '-m.png')]
        if L[0] is None and os.environ.get('FALTA'): L = [np.full((64, 36, 3), 120, np.uint8), None]
        assert L[0] is not None, d; _m[n] = (cv2.resize(L[0][..., ::-1], (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32), None if L[1] is None else np.clip(cv2.resize(cv2.dilate(L[1][..., 1], np.ones((3, 3), np.uint8)), (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 235, 0, 1), T)
    return _m[n]
def grada(o): o = o / 255; m = o.mean(-1, keepdims=True); o = np.clip(m + (o - m) * 1.12, 0, 1) ** 1.06; return 255 * (o + .10 * (o - .5) * (4 * o * (1 - o)))
def fondo(t):
    q = t - M0
    if t < C.INICIO: return teatro(t)
    if q <= C.DENTRO + 1e-3 or q >= VV[0] - .002:
        a, m, T = mesa(q); o = grada(a)
        if m is not None: o = o + (movil(t, T + M0) * np.array([.97, .96, .93], np.float32) - o) * m[..., None]
        if q > C.PARA: z = 1 + .03 * sua(lin(q, C.PARA, C.ARRANCA + .6)); o = cv2.warpAffine(o, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H * .55 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR)      # con la cámara quieta, se acerca un poco
        return o
    if t < T_IN or t >= T_OUT: return movil(t)
    return teatro(t)
# ---------------------------------------------------------------- lo que se lee
cv = lambda i, p=None, n=1: en(i, p, n) - .05
# (desde, hasta, [(cuándo, texto)], y, tamaño)
LEE = [(cv('v1', 'Look'), cv('v1', 'This'), [(cv('v1', 'Look'), 'Look up')], 430, 128), (cv('v1', 'This'), C.INICIO, [(cv('v1', 'This'), 'This church had'), (cv('v1', 'no'), 'no building permit')], 430, 108),
       (C.INICIO, cv('vn'), [(C.INICIO, 'for 137 years')], 330, 122), (cv('vn', 'the'), M0 + C.ENTRA - .25, [(cv('vn', 'the'), 'the audio guide'), (cv('vn', 'on'), 'on your phone')], 396, 92),
       (cv('v4', 'they'), A85, [(cv('v4', 'they'), 'They lay'), (cv('v4', 'the'), 'the first stone')], 462, 92), (cv('v5', 'they'), cv('v5', "There's"), [(cv('v5', 'they'), 'They ask the town hall'), (cv('v5', 'for'), 'for a permit')], 462, 88),
       (cv('v5', "There's"), A26, [(cv('v5', "There's"), "There's no record"), (cv('v5', 'of'), 'of an answer')], 462, 92), (cv('v6', 'Gaudí'), cv('v6', 'Still'), [(cv('v6', 'Gaudí'), 'Gaudí dies')], 462, 104), (cv('v6', 'Still'), A19, [(cv('v6', 'Still'), 'Still no permit')], 462, 104),
       (cv('v3', 'the'), HOY, [(cv('v3', 'the'), 'The city'), (cv('v3', 'finally'), 'finally signs')], 462, 96),
       (cv('v8', "it's"), T_OUT + .1, [(cv('v8', "it's"), 'The tallest church'), (cv('v8', 'in'), 'in the world')], 462, 96),
       (cv('v9', 'that'), cv('v10'), [(cv('v9', 'that'), 'that tells you the story'), (cv('v9', 'while'), 'while you walk')], 372, 84),
       (cv('v10'), cv('v10', 'The'), [(cv('v10'), 'Pick a place'), (cv('v10', 'and'), 'and press play')], 262, 100)]
FIJO = [(0, C.INICIO, 540, 282, 'Nomad audio guides', 70, True, True), (cv('vn'), M0 + C.ENTRA - .25, 540, 262, "I'm Nomad", 96, True, True), (cv('v4'), A85, 540, 318, '1882', 118, True, False), (A85, A26, 540, 318, None, 118, True, False), (A26, A19, 540, 318, '1926', 118, True, False), (A19, HOY, 540, 318, '2019', 118, True, False), (HOY, T_OUT + .1, 540, 318, 'Today', 118, True, False),
        (cv('v9'), cv('v10'), 540, 240, 'Nomad is the app', 92, True, True), (cv('v10', 'The'), 99, 540, 240, 'The first stops are free', 94, True, True)]
def letreros(o, t):
    for a, b, L, y, tam in LEE:
        if not a <= t < b: continue
        for i, (ti, txt) in enumerate(L):
            if t >= ti: K.pega(o, K.tira(txt, tam if len(txt) < 24 else int(tam * .9)), W / 2 + (9 if i % 2 else -9), y + i * tam * 1.42 + (16 if t - ti < .08 and ti > .05 else 0))
    for a, b, x, y, txt, tam, v, ic in FIJO:
        if a <= t < b: K.pega(o, K.tira(txt or año(t), tam, v, ic), x, y + (14 if 0 < a <= t < a + .08 else 0))
def cuadro(n):
    t = n / FPS; o = fondo(t); o = o * K.VI; g = K._g[(n // 2) % 5]; l = o.mean(-1) / 255; o = o + (g * (2.4 + 3.0 * (1 - np.abs(2 * l - 1))))[..., None]; letreros(o, t); return np.clip(o, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    if sys.argv[1] == 'ver':
        S = [float(x) for x in sys.argv[2].split(',')]; N = int(os.environ.get('COL', 6)); R = -(-len(S) // N); o = np.full((R * 490 - 10, min(N, len(S)) * 280 - 10, 3), 255, np.uint8)
        for i, t in enumerate(S): r, c = divmod(i, N); o[r * 490:r * 490 + 480, c * 280:c * 280 + 270] = cv2.resize(cuadro(round(t * FPS)), (270, 480), interpolation=cv2.INTER_AREA)
        cv2.imwrite(sys.argv[3], o[..., ::-1], [1, 92])
    else:
        i, n = int(sys.argv[1]), int(sys.argv[2]); os.makedirs(AQ + '/f', exist_ok=True); N = round(FIN * FPS)
        for q in range(N * i // n, N * (i + 1) // n): cv2.imwrite(f'{AQ}/f/{q:04d}.jpg', cuadro(q)[..., ::-1], [1, 95])
        print('hechas', i, N)
