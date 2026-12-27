"""Junta el vídeo: París, el móvil (en 2D, con la pantalla de la app puesta en perspectiva), la calle y los rótulos.
Uso: python monta.py <alto de los fotogramas 3D: 640 o 1920> <i> <n>  ->  tmp/v/NNNN.jpg, 30 por segundo
     python monta.py ver 1.7,3.4,...                                 ->  tmp/ver.jpg"""
import sys, os, json, glob, math
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ+'/../video-01'); import rotulos as R, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
G = json.load(open(AQ+'/guion.json')); W, H = 1080, 1920; C1, C2 = G['cortes']; T = f'{AQ}/tmp'; corta = lambda x: max(0., min(1., x)); suave = lambda x: corta(x)**2*(3-2*corta(x)); sale = lambda x: 1-(1-corta(x))**3
def abre(p): return Image.open(p).convert('RGB')
_f = {}
def tres(esc, k, alto):
    """Un fotograma 3D. Si sólo se pintó una franja, el resto sale del último entero."""
    d = f'{T}/f-{esc}'+('' if alto == 1920 else f'-{alto}'); ks = sorted(int(os.path.basename(x)[:4]) for x in glob.glob(d+'/*.jpg')) if (esc, alto) not in _f else _f[esc, alto]; _f[esc, alto] = ks; k = max(ks[0], min(ks[-1], k)); im = abre(f'{d}/{k:04d}.jpg')
    if esc == 'paris': base, y0, y1 = (0, .48, .90) if k > 0 else (None, 0, 0)
    else: base, y0, y1 = (None, 0, 0) if k <= 300 or 330 <= k < 345 else (300, .40, .94) if k < 312 else (330, .48, .94) if k < 330 else (344, .48, .94)      # 330: con el bocadillo y sin la carta; 344: con sus hilos
    if base is not None:
        b = abre(f'{d}/{base:04d}.jpg'); m = Image.new('L', im.size, 0); a, z = round(im.size[1]*y0), round(im.size[1]*y1); g = max(2, im.size[1]//80); ImageDraw.Draw(m).rectangle((0, a+g if a else 0, im.size[0], z-g), fill=255); m = m.filter(ImageFilter.GaussianBlur(g/3)); im = Image.composite(im, b, m)
    if esc == 'calle' and k > 300:      # desde ahí sólo se pintó hasta el 94 % del alto: el borde de abajo, del último entero (salía negro)
        y = round(im.size[1]*.932); im.paste(abre(f'{d}/0300.jpg').crop((0, y, im.size[0], im.size[1])), (0, y))
    return im if im.size == (W, H) else im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 50, 2))
def acerca(im, z, cx=.5, cy=.55):
    if z <= 1.0005: return im
    w, h = W/z, H/z; x, y = (W-w)*cx, (H-h)*cy; return im.resize((W, H), Image.BICUBIC, box=(x, y, x+w, y+h))
# ── la pantalla ──
PW, PH = 804, 1748
def barra(im, claro=True):
    """La barra de arriba del teléfono: hora, isla y batería. En la grabación ya viene."""
    d = ImageDraw.Draw(im); c = (255, 255, 255) if claro else (20, 18, 15); s = PW/393; f = ImageFont.truetype(R.SANS, int(16.5*s)); d.rounded_rectangle((134*s, 11*s, 259*s, 47*s), 18*s, fill=(0, 0, 0)); d.text((52*s, 19*s), '09:41', font=f, fill=c)
    for i in range(4): d.rounded_rectangle((300*s+i*5*s, (33-3-i*2.6)*s, 303.4*s+i*5*s, 33*s), .8*s, fill=c)
    d.rounded_rectangle((330*s, 22*s, 355*s, 34*s), 3.6*s, outline=c, width=2); d.rounded_rectangle((332.2*s, 24.2*s, 352.8*s, 31.8*s), 2*s, fill=c); d.rounded_rectangle((356.4*s, 26*s, 357.8*s, 30*s), .6*s, fill=c); return im
CREA = {k: barra(abre(f'{AQ}/baja/crear-{k}.png').resize((PW, PH), Image.LANCZOS)) for k in ('0', '1', '2', 'paris')}
def graba(d, u): n = len(glob.glob(f'{AQ}/baja/{d}/*.jpg')); return abre(f'{AQ}/baja/{d}/{1+max(0, min(n-1, int(u*30))):03d}.jpg').resize((PW, PH), Image.LANCZOS)
ESC, PUL, TOCA, PLAN, VIE = G['pantalla']      # escribe, sale París, toca «Generar ya», el plan, el viernes
JUE = lambda t: .70+1.9*max(0, t-PLAN-.30)
def pantalla(t):
    if t < ESC: return CREA['0']
    if t < PUL: return CREA['1' if t < ESC+.13 else '2']
    if t < PLAN:
        im = Image.blend(CREA['2'], CREA['paris'], corta((t-PUL)/.14))
        if TOCA <= t: s = PW/393; o = im.copy(); ImageDraw.Draw(o).rounded_rectangle((20*s, 792*s, 182*s, 840*s), 24*s, fill=(14, 118, 110)); im = Image.blend(im, o, .30*corta((t-TOCA)/.06))
        return im
    if t < VIE:
        a = graba('jue', JUE(t)); u = sale((t-PLAN)/.26)
        if u < 1: b = CREA['paris'].copy(); b.paste(a, (0, round(PH*(1-u)))); return b
        return a
    a, u = graba('vie', .60+1.9*max(0, t-VIE-.10)), sale((t-VIE)/.22)
    if u < 1:      # cambia el día: se mueve la lista, no la cabecera
        b = graba('jue', JUE(VIE)); o = a.copy(); y = round(PH*.298); o.paste(b.crop((0, y, PW, PH)), (-round(PW*u), y)); o.paste(a.crop((0, y, PW, PH)), (round(PW*(1-u)), y)); z = round(PH*.895); o.paste(a.crop((0, z, PW, PH)), (0, z)); return o
    return a
P = json.load(open(T+'/movil/pantalla.json')); ESQ, BASE, PUNTA = P[:4], P[4], P[5]; MANO, PULGAR = (Image.open(f'{T}/movil/{n}.png').convert('RGBA') for n in ('mano', 'pulgar')); FONDO = abre(T+'/movil/fondo.jpg')
def coef(dst, src):
    A = [r for (x, y), (u, v) in zip(dst, src) for r in ([x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -v*x, -v*y])]; return np.linalg.solve(np.array(A, float), np.array([c for p in src for c in p], float))
K = coef(ESQ, [(0, 0), (PW, 0), (PW, PH), (0, PH)]); _m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(_m).rounded_rectangle((0, 0, PW-1, PH-1), int(PW*.150), fill=255); MASC = _m.transform((W, H), Image.PERSPECTIVE, K, Image.BICUBIC)
def movil(t):
    """La mano entera, en su capa. El pulgar gira por su base para tocar «Generar ya»."""
    o = MANO.copy(); p = pantalla(t).transform((W, H), Image.PERSPECTIVE, K, Image.BICUBIC); o.paste(p, (0, 0), MASC)
    q = suave((t-TOCA+.22)/.20)*(1-suave((t-TOCA-.12)/.28)); d = PULGAR.rotate(-30*q, Image.BICUBIC, center=tuple(BASE)); s = d.getchannel('A').filter(ImageFilter.GaussianBlur(11)).point(lambda v: int(v*.34)); n = Image.new('RGBA', (W, H), (10, 25, 24, 0)); n.putalpha(s); so = Image.new('RGBA', (W, H), (0, 0, 0, 0)); so.paste(n, (10, 16)); al = np.minimum(np.asarray(so.getchannel('A')), np.asarray(o.getchannel('A'))); so.putalpha(Image.fromarray(al)); o.alpha_composite(so); o.alpha_composite(d); return o
def cuadro(k, alto):
    t = k/30; im = None
    if t < C1+.30: im = acerca(tres('paris', k, alto), 1+.035*suave(t/2.8), .45, .60)
    if t >= C1-.05 and t < C2+.18:
        f = acerca(FONDO, 1.035+.02*(t-C1)/4, .45, .60); im = f if im is None else Image.blend(im, f, suave((t-C1+.05)/.30)); u = sale((t-C1+.02)/.50); s = 1-corta((t-C2+.32)/.34)**2
        m = movil(t); z = 1+.035*(t-C1)/4; w, h = round(W*z), round(H*z); m = m.resize((w, h), Image.BICUBIC).rotate(-7*(1-u)+.5*math.sin(1.5*t), Image.BICUBIC, center=(w*.55, h)); y = round((1-u)*1500+(1-s)*900+5+4*math.sin(2.1*t)); b = im.convert('RGBA'); c = Image.new('RGBA', (W, H), (0, 0, 0, 0)); c.paste(m, (-(w-W)//2, y-(h-H)//2)); b.alpha_composite(c); im = b.convert('RGB')
    if t >= C2-.20:
        u = sale((t-C2+.20)/.36); n = acerca(tres('calle', k, alto), 1+.03*suave((t-9)/5), .5, .62)
        if u >= 1: im = n
        else:      # la calle entra como una cartulina que se desliza encima
            x = round(W*(1-u)); so = Image.new('L', (W, H), 0); ImageDraw.Draw(so).rectangle((max(0, x-26), 0, W, H), fill=130); im.paste((6, 26, 24), (0, 0), so.filter(ImageFilter.GaussianBlur(18))); im.paste(n, (x, 0)); r = np.random.default_rng(4); pts = [(x-9+r.uniform(-3, 3), y) for y in range(0, H+60, 60)]; ImageDraw.Draw(im).polygon(pts+[(x+1, H), (x+1, 0)], fill='#FFFDF9')
    return R.pinta(im.convert('RGBA'), t, G).convert('RGB')
if __name__ == '__main__':
    if sys.argv[1] == 'ver':
        alto = int((sys.argv[3:] or [640])[0]); L = [float(x) for x in sys.argv[2].split(',')]; o = Image.new('RGB', (len(L)*300, 533)); [o.paste(cuadro(round(t*30), alto).resize((296, 526), Image.LANCZOS), (i*300, 0)) for i, t in enumerate(L)]; o.save(T+'/ver.jpg', quality=90)
    else:
        alto, i, n = map(int, sys.argv[1:4]); os.makedirs(T+'/v', exist_ok=True)
        for k in range(round(G['fin']*30))[i::n]: cuadro(k, alto).save(f'{T}/v/{k:04d}.jpg', quality=95, subsampling=0)
