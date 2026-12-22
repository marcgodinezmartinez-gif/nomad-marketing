"""Rótulos: tiras de papel con el texto nítido, encima del 3D. Lee los textos y los tiempos de guion.json."""
import json, math, os, sys, glob, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from concurrent.futures import ProcessPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__)); FU = os.environ.get('NOMAD_FUENTES', '/home/user/NOMAD/mobile/node_modules/@expo-google-fonts')
SERIF, ITAL, SANS = (f'{FU}/{p}' for p in ('instrument-serif/400Regular/InstrumentSerif_400Regular.ttf', 'instrument-serif/400Regular_Italic/InstrumentSerif_400Regular_Italic.ttf', 'instrument-sans/600SemiBold/InstrumentSans_600SemiBold.ttf'))
COL = dict(papel=('#FFFDF9', '#14120F'), menta=('#5EEAD4', '#083634'), mostaza=('#EDB02F', '#14120F'), noche=('#083634', '#FFFDF9'), verde=('#0F766E', '#FFFDF9')); W, H = 1080, 1920
def corta(x): return max(0., min(1., x))
def rebota(x, s=1.9): x = corta(x); return 1+(s+1)*(x-1)**3+s*(x-1)**2
def tira(txt, tam, color='papel', fuente=SERIF, semilla=0, px=.38, py=.11):
    """Una tira de papel recortada a mano: bordes que no son del todo rectos, canto claro, sombra y fibra."""
    k = 2; f = ImageFont.truetype(fuente, tam*k); b = f.getbbox(txt); asc, des = f.getmetrics(); w = b[2]-b[0]+int(2*px*tam*k); h = int((asc+des)*.86+2*py*tam*k); m = 40*k; r = random.Random(semilla or txt)
    im = Image.new('RGBA', (w+2*m, h+2*m), (0, 0, 0, 0)); j = lambda: r.uniform(-3.2, 3.2)*k; n = max(3, w//(170*k))
    P = [(m+w*i/n, m+j()) for i in range(n+1)]+[(m+w+j(), m+h*.5)]+[(m+w-w*i/n, m+h+j()) for i in range(n+1)]+[(m+j(), m+h*.5)]
    so = Image.new('L', im.size, 0); ImageDraw.Draw(so).polygon([(x+5*k, y+11*k) for x, y in P], fill=120); so = so.filter(ImageFilter.GaussianBlur(9*k)); im.paste((3, 25, 24, 255), (0, 0), so); im.putalpha(so)
    ma = Image.new('L', im.size, 0); ImageDraw.Draw(ma).polygon(P, fill=255); fo = Image.new('RGBA', im.size, COL[color][0]); rn = np.random.default_rng(3); g = Image.fromarray((128+rn.normal(0, 26, (im.size[1]//2, im.size[0]//2))).clip(0, 255).astype(np.uint8)).resize(im.size).filter(ImageFilter.GaussianBlur(1.2))
    a = np.asarray(fo).astype(np.float32); a[..., :3] *= 1+(np.asarray(g).astype(np.float32)[..., None]-128)/128*.05; fo = Image.fromarray(a.clip(0, 255).astype(np.uint8)); im.paste(fo, (0, 0), ma)
    d = ImageDraw.Draw(im); d.line(P[:n+1], fill=(255, 255, 255, 150), width=2*k)
    d.text((m+px*tam*k-b[0], m+h/2-(asc+des)/2-(asc*.02)), txt, font=f, fill=COL[color][1]); return im.resize((im.size[0]//k, im.size[1]//k), Image.LANCZOS)
_c = {}
def pieza(l):
    k = json.dumps(l, sort_keys=True)
    if k not in _c: _c[k] = tira(l['texto'], l.get('tam', 96), l.get('color', 'papel'), dict(serif=SERIF, italica=ITAL, sans=SANS)[l.get('fuente', 'serif')], l.get('semilla', 0))
    return _c[k]
def pinta(im, t, guion):
    for r in guion['rotulos']:
        for i, l in enumerate(r['lineas']):
            a = r['ini']+.10*i; b = r['fin']
            if not a <= t < b: continue
            td = math.floor(t*15+1e-6)/15; e = rebota(min(1, (td-a+1/15)/.30)) if a > .05 else 1.; s = 1-corta((td-(b-.20))/.20)**2; p = pieza(l); q = random.Random(int(td*7.5)*31+i); an = l.get('giro', 0)+q.uniform(-.35, .35)+(1-e)*9*(1 if i % 2 else -1)
            z = p.rotate(an, Image.BICUBIC, expand=True); esc = .62+.38*e
            if s < 1: esc *= .8+.2*s
            if abs(esc-1) > .004: z = z.resize((max(1, int(z.size[0]*esc)), max(1, int(z.size[1]*esc))), Image.BICUBIC)
            if s < 1 or e < .5: al = z.getchannel('A').point(lambda v: int(v*min(1, s, e*2.2 if e > 0 else 0))); z.putalpha(al)
            im.alpha_composite(z, (int(l.get('x', 540)-z.size[0]/2), max(0, int(l['y']-z.size[1]/2-(1-e)*40))))
    return im
def cuadro(args):
    ruta, k, sal, con = args; im = Image.open(ruta).convert('RGB')
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    im = im.convert('RGBA')
    if con: im = pinta(im, k/30, GUION)
    im.convert('RGB').save(sal, quality=95, subsampling=0); return k
GUION = json.load(open(f"{AQUI}/{os.environ.get('GUION', 'guion.json')}"))
if __name__ == '__main__':
    ent, sal = sys.argv[1], sys.argv[2]; os.makedirs(sal, exist_ok=True); f = sorted(glob.glob(f'{ent}/*.jpg'))
    with ProcessPoolExecutor() as ex: n = len(list(ex.map(cuadro, [(x, int(os.path.basename(x)[:4]), f'{sal}/{os.path.basename(x)}', '--sin' not in sys.argv) for x in f], chunksize=8)))
    print(n, 'fotogramas con rótulos')
