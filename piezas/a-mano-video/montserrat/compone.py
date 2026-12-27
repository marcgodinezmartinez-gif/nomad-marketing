"""Junta las fotos de la mesa, los vídeos y la foto de Montserrat, y las tiras de papel con lo que se dice.
   PY=<python con opencv, numpy y Pillow>   $PY compone.py <i> <de> [alto de las fotos]   -> f/%04d.jpg      $PY compone.py ver 1.2,5,9 salida.jpg"""
import sys, os, json, math, subprocess, zlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); RAIZ = AQ + '/../../..'; FU = os.environ.get('FUENTES', '/home/user/NOMAD/mobile/node_modules/@expo-google-fonts')
G = json.load(open(AQ + '/act/guion.json')); Q = json.load(open(AQ + '/act/cuadros.json')); C, T = Q['C'], Q['T']; W, H, FPS = 1080, 1920, 30; ALTO = 1920
def en(i, p=None, n=1): v = next(q for q in G['voz'] if q['id'] == i); return v['a'] if p is None else [w for w in v['w'] if w[0].startswith(p)][n - 1][1]
sua = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, u)))
cv2.setNumThreads(1)
def letra(tam, s='serif'):
    base = f'{FU}/instrument-{s}'; n = 'InstrumentSerif_400Regular' if s == 'serif' else 'InstrumentSans_600SemiBold'
    for r, _, fs in os.walk(base):
        if n + '.ttf' in fs: return ImageFont.truetype(f'{r}/{n}.ttf', tam)
_t = {}
def tira(txt, tam, verde=False, icono=False):
    """Una tira de papel cortada con tijera, con la letra de la app."""
    k = (txt, tam, verde, icono)
    if k in _t: return _t[k]
    S = 2; f = letra(tam * S); r = np.random.RandomState(zlib.crc32(txt.encode())); x0, y0, x1, y1 = f.getbbox(txt); px, al = int(tam * .42 * S), int(tam * 1.34 * S); ic = int(al * .66) if icono else 0; w = x1 - x0 + 2 * px + (ic + px // 2 if icono else 0); M = 40 * S
    im = Image.new('L', (w + 2 * M, al + 2 * M), 0); d = ImageDraw.Draw(im); j = lambda a: r.uniform(-a, a) * S
    ar = [(M + w * i / 6, M + j(1.3)) for i in range(7)]; ab = [(M + w * i / 6, M + al + j(1.3)) for i in range(6, -1, -1)]; ar[0] = (ar[0][0] + j(5), ar[0][1]); ar[-1] = (ar[-1][0] + j(5), ar[-1][1]); d.polygon(ar + ab, fill=255)
    papel = np.array((23, 68, 63) if verde else (247, 243, 233), np.float32) + cv2.GaussianBlur(r.normal(0, 1, (al + 2 * M, w + 2 * M)).astype(np.float32), (0, 0), 1.2)[..., None] * 5 + cv2.GaussianBlur(r.normal(0, 1, (al + 2 * M, w + 2 * M)).astype(np.float32), (0, 0), 14)[..., None] * 26
    t = Image.new('L', im.size, 0); ImageDraw.Draw(t).text((M + px - x0 + (ic + px // 2 if icono else 0), M + al / 2), txt, font=f, fill=255, anchor='lm'); a = np.asarray(t, np.float32)[..., None] / 255 * (.93 + .07 * r.rand(*im.size[::-1])[..., None]); tin = np.array((247, 243, 233) if verde else (22, 20, 18), np.float32); papel = papel * (1 - a) + tin * a
    if icono:
        q = Image.open(RAIZ + '/banco/marca/icono-app.png').convert('RGBA').resize((ic, ic), Image.LANCZOS); m = Image.new('L', (ic * 2, ic * 2)); ImageDraw.Draw(m).rounded_rectangle((0, 0, ic * 2 - 1, ic * 2 - 1), int(ic * .45), fill=255); m = np.asarray(m.resize((ic, ic), Image.LANCZOS), np.float32)[..., None] / 255; x, y = M + int(px * .8), M + (al - ic) // 2; papel[y:y + ic, x:x + ic] = papel[y:y + ic, x:x + ic] * (1 - m) + np.asarray(q, np.float32)[..., :3] * m
    m = np.asarray(im, np.float32) / 255; luz = np.linspace(1.02, .975, papel.shape[0])[:, None, None]; g = r.uniform(-1.1, 1.1); RG = cv2.getRotationMatrix2D((im.size[0] / 2, im.size[1] / 2), g, 1); w2, h2 = im.size[0] // S, im.size[1] // S
    z = lambda a: cv2.resize(cv2.warpAffine(a, RG, im.size, flags=cv2.INTER_CUBIC), (w2, h2), interpolation=cv2.INTER_AREA)
    p, m = z((papel * luz).astype(np.float32)), z(m); s1, s2 = cv2.GaussianBlur(m, (0, 0), 3), cv2.GaussianBlur(m, (0, 0), 13); _t[k] = (p, m, s1, s2); return _t[k]
def pega(o, tr, cx, cy):
    p, m, s1, s2 = tr; h, w = m.shape; x, y = int(cx - w / 2), int(cy - h / 2)
    def zona(dx, dy): X, Y = x + dx, y + dy; a, b, c, d = max(0, X), max(0, Y), min(W, X + w), min(H, Y + h); return (slice(b, d), slice(a, c)), (slice(b - Y, d - Y), slice(a - X, c - X))
    for s, dx, dy, f in ((s2, 10, 14, .30), (s1, 3, 4, .32)): A, B = zona(dx, dy); o[A] *= (1 - f * np.clip(s[B], 0, 1))[..., None]
    A, B = zona(0, 0); q = np.clip(m[B], 0, 1)[..., None]; o[A] = o[A] * (1 - q) + p[B] * q
def D(t0, t1, L, y=380, tam=82, v=()):                                       # un letrero: sus tiras y cuándo entra cada una
    return (t0, t1, L, y, tam, v)
R = [D(0, C['b'], [(0, 'Montserrat es un montón'), (0, 'de piedras de río')], 400, 98),
     D(C['b'], C['c'], [(C['b'], 'Soy la audioguía de Nomad'), (en('n2', 'hoy') - .05, 'Hoy paramos aquí'), (en('n2', 'muy') - .05, 'muy cerca de Barcelona')], 1150, 88),
     D(C['c'], en('n4') - .1, [(C['c'], 'Hace 40 millones de años'), (en('n3', 'esta') - .05, 'esta montaña no existía')], 380, 88),
     D(en('n4') - .1, en('n5') - .1, [(en('n4') - .1, 'Había otras, ahí'), (en('n4', 'Donde') - .05, 'Donde hoy está el mar')], 380, 88),
     D(en('n5') - .1, en('n5', 'Y') - .06, [(en('n5') - .1, 'De esas montañas'), (en('n5', 'bajaba') - .05, 'bajaba un río'), (en('n5', 'que') - .05, 'que arrastraba piedras')], 340, 88),
     D(en('n5', 'Y') - .06, en('n6') - .1, [(en('n5', 'Y') - .06, 'Y las iba dejando aquí'), (en('n5', 'unas') - .05, 'unas encima de otras')], 380, 88),
     D(en('n6') - .1, en('n6', 'Hasta') - .06, [(en('n6') - .1, 'Así, durante'), (en('n6', 'millones') - .05, 'millones de años')], 380, 88),
     D(en('n6', 'Hasta') - .06, en('n7') - .1, [(en('n6', 'Hasta') - .06, 'Hasta que se pegaron'), (en('n6', 'como') - .05, 'como el cemento')], 380, 88),
     D(en('n7') - .1, C['e2'], [(en('n7') - .1, 'Y ese montón de piedras')], 400, 92), D(C['e2'], C['f'], [(C['e2'], 'es Montserrat')], 400, 120),
     D(C['f'], en('n8', 'Del') - .08, [(C['f'], 'Cuando vayas'), (en('n8', 'compruébalo') - .05, 'compruébalo')], 380, 92),
     D(en('n8', 'Del') - .08, C['g'], [(en('n8', 'Del') - .08, 'Del monasterio sale'), (en('n8', 'un') - .05, 'un paseo fácil'), (en('n8', 'pegado') - .05, 'pegado a la pared')], 340, 88),
     D(C['g'], C['h'], [(C['g'], 'Acércate'), (en('n8', 'y') - .05, 'y verás las piedras')], 380, 96),
     D(en('n9', 'tú') - .06, en('n9', '¿Qué') - .06, [(en('n9', 'tú') - .06, 'Tú paseas'), (en('n9', 'y') - .05, 'y yo te cuento lo que ves')], 425, 78), D(en('n9', '¿Qué') - .06, 99, [(en('n9', '¿Qué') - .06, '¿Qué sitio'), (en('n9', 'te', 2) - .04, 'te cuento ahora?')], 425, 78)]
# lo que se queda en su sitio mientras cambian los demás: (desde, hasta, x, y, texto, tamaño, verde, con el icono)
FIJOS = [(T['suben'] + 1.3, T['cerca'], 575, 1330, 'montañas de antes', 66, True, False), (en('n8', 'un') - .05, C['g'], 540, 1370, 'Camino de los Degotalls', 74, True, False), (C['h'] + .10, 99, 540, 295, 'Así son las guías de Nomad', 88, True, True)]
for i in range(len(R) - 1): R[i] = (R[i][0], min(R[i][1], R[i + 1][0]), *R[i][2:])      # uno se va cuando entra el siguiente
def letreros(o, t):
    for a, b, L, y, tam, v in R:
        if not a <= t < b: continue
        for i, (ti, txt) in enumerate(L):
            q = math.floor((t - ti) * 12 + 1e-6)
            if t < ti: continue
            ic = 'audioguía de Nomad' in txt; tt = tam if i == 0 or len(txt) < 24 else int(tam * .74); pega(o, tira(txt, tt, i in v, ic), W / 2 + (9 if i % 2 else -9), y + i * tam * 1.42 + (16 if q == 0 and ti > .05 else 0))
    for a, b, x, y, txt, tam, v, ic in FIJOS:
        if a <= t < b: pega(o, tira(txt, tam, v, ic), x, y + (14 if t - a < .08 else 0))
_v = {}
def video(f, t, corte, vel=1.0):
    """Un fotograma del vídeo f en el segundo t: (centro x, centro y, ancho) en tantos por uno del ancho."""
    k = (f, corte[3:], vel)
    if k not in _v: _v[k] = {}
    fps = 30; n = int(round(t * fps)); c = _v.setdefault(('cap', f), cv2.VideoCapture(f'{AQ}/baja/real/{f}.mp4')); F = c.get(cv2.CAP_PROP_FPS); q = int(round(t * F)); p = int(c.get(cv2.CAP_PROP_POS_FRAMES))
    if not 0 <= q - p < 90: c.set(cv2.CAP_PROP_POS_FRAMES, q); p = q
    while p < q: c.grab(); p += 1
    ok, im = c.read(); assert ok, (f, t); return recorta(im[..., ::-1], corte)
def recorta(im, c, giro=0):
    h, w = im.shape[:2]; a = c[2] * w; s = W / a; M = np.array([[s, 0, W / 2 - c[0] * w * s], [0, s, H / 2 - c[1] * h * s]], np.float32)
    if s < .75: im = cv2.GaussianBlur(im, (0, 0), .45 / s)
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
_f = {}
def foto(f, c):
    if f not in _f: _f[f] = cv2.imread(f'{AQ}/baja/real/{f}.jpg')[..., ::-1]
    return recorta(_f[f], c)
def mesa(t, a, b, z0, z1, cx=.5, cy=.5):
    h = Q['L'][min(len(Q['L']) - 1, max(math.floor(a * 10) + 1 if t * 10 < math.floor(a * 10) + 1 else 0, math.floor(t * 10 + 1e-6)))]; d = AQ + ('/baja/t' if ALTO == 1920 else f'/baja/t{ALTO}')
    if h not in _f:
        for k in [k for k in _f if len(k) == 12]: del _f[k]
        _f[h] = cv2.imread(f'{d}/{h}.png')[..., ::-1]
    z = z0 + (z1 - z0) * (t - a) / (b - a); s = int(t * 10); r = np.random.RandomState(s); return recorta(_f[h], (cx + r.normal(0, .0004), cy + r.normal(0, .0003), 1 / z)) * (1 + r.normal(0, .006))
def fondo(t):
    k = max((n for n in C if n != 'fin' and C[n] <= t + 1e-6), key=lambda n: C[n]); a = C[k]; O = sorted(C.values()); b = O[O.index(a) + 1]; u = (t - a) / (b - a)
    if k == 'a': return video('mon', .4 + t, (.40 + .03 * u, .5, .305), 1)
    if k == 'b': return video('funi', 28.6 + (t - a) * 1.7, (.5, .5, 1))
    if k == 'e2': return foto('17807935-g', (.42 + .03 * u, .42, .34 - .035 * u))
    if k == 'f' and t < en('n8', 'Del') - .08: return video('funi', 46 + (t - a), (.42, .44, .80 - .03 * u))
    if k == 'f': return foto('29570821-g', (.5, .5, .74 - .03 * (t - en('n8', 'Del'))))
    if k == 'g':
        P = [(a - .01, .5, .49, .665), (en('n8', 'Acércate') + .12, .74, .38, .36), (en('n8', 'verás') - .14, .865, .335, .165)]; q = [p for p in P if p[0] <= t]; i = len(q) - 1; p = P[i]; o = P[max(0, i - 1)]; w = sua((t - p[0]) / .30) if i else 1; m = lambda j: o[j] + (p[j] - o[j]) * w
        z = m(3); f = foto('29570821-g', (m(1), m(2), z * (1 - .03 * (t - p[0])))); c = min(1, max(0, 1 - (z - .165) / .5)); return np.clip(f + .55 * c * (f - cv2.GaussianBlur(f, (0, 0), 14)) + .5 * c * (f - cv2.GaussianBlur(f, (0, 0), 3)), 0, 255)      # más contraste cuanto más cerca: se tienen que ver los cantos
    if k == 'c': w = sua((t - a - .2) / (T['suben'] + .3 - a)); z = 1.42 - .42 * w; return mesa(t, a, b, z, z, .5 - .10 * (1 - w), .5 - .13 * (1 - w))      # empieza cerca del alfiler y se aleja para que quepan las montañas
    if k == 'h': w = sua((t - T['suena']) / 1.2); z = 1.0 + .02 * u + .14 * w; return mesa(t, a, b, z, z, .5, .5 + .035 * w)
    return mesa(t, a, b, 1.0, 1.05)
_g = [cv2.GaussianBlur(np.random.RandomState(i).normal(0, 1, (H, W)).astype(np.float32), (0, 0), .75) for i in range(5)]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VI = (1 - .16 * np.clip(((xx / W - .5) ** 2 * 1.1 + (yy / H - .5) ** 2) * 2.2 - .12, 0, 1))[..., None]
def cuadro(n):
    t = n / FPS; o = fondo(t); k = max((q for q in C if q != 'fin' and C[q] <= t + 1e-6), key=lambda q: C[q])
    if k in ('a', 'b', 'e2', 'f', 'g'): o = o * np.array([1.015, 1.0, .955], np.float32); m = o.mean(-1, keepdims=True); o = m + (o - m) * .92          # el mismo tono cálido que la mesa
    else: o = o / 255; m = o.mean(-1, keepdims=True); o = m + (o - m) * 1.30; o = np.clip(o, 0, 1) ** 1.12; o = 255 * (o + .10 * (o - .5) * (4 * o * (1 - o)) + .035 * 4 * o * (1 - o))      # un punto más de color y de contraste
    o = o * VI; g = _g[(n // 2) % 5]; l = o.mean(-1) / 255; o = o + (g * (2.6 + 3.2 * (1 - np.abs(2 * l - 1))))[..., None]; letreros(o, t); return np.clip(o, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    if sys.argv[1] == 'ver':
        ALTO = int(sys.argv[4]) if len(sys.argv) > 4 else 1920; S = [float(x) for x in sys.argv[2].split(',')]; o = np.full((640, len(S) * 370 - 10, 3), 255, np.uint8)
        for i, t in enumerate(S): o[:, i * 370:i * 370 + 360] = cv2.resize(cuadro(round(t * FPS)), (360, 640), interpolation=cv2.INTER_AREA)
        cv2.imwrite(sys.argv[3], o[..., ::-1], [1, 93])
    else:
        i, n = int(sys.argv[1]), int(sys.argv[2]); ALTO = int(sys.argv[3]) if len(sys.argv) > 3 else 1920; os.makedirs(AQ + '/f', exist_ok=True); N = round(C['fin'] * FPS)
        for q in range(N * i // n, N * (i + 1) // n): cv2.imwrite(f'{AQ}/f/{q:04d}.jpg', cuadro(q)[..., ::-1], [1, 95])
