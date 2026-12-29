# Baja lo que hay encima de la mesa de Valencia: el callejero del IGN y la foto de la Lonja. La madera, la luz y los móviles son los de ../montserrat/baja.
#   python bajar.py            (todo a baja/, que no se versiona)
# Mapa: © Instituto Geográfico Nacional (IGN), CC BY 4.0. El crédito va en el texto del reel. Fotos: Pexels.
import concurrent.futures as cf, io, math, os, time, urllib.request
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'baja'); os.makedirs(D + '/real', exist_ok=True)
LA0, LO0 = 39.47443, -0.37842; U = 40.0; HX, HY = 13.0, 14.0            # la Lonja es el 0,0 · 1 = 40 metros · media hoja, en esas unidades
k = lambda la: 1 / math.cos(math.radians(la))
def pide(u):
    for q in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read()
        except Exception as e: err = e; time.sleep(1 + 2 * q)
    raise SystemExit(f'{u}: {err}')
def mapa(nombre, capa, base, Z):
    f = f'{D}/{nombre}.png'
    if os.path.exists(f): return
    n = 2 ** Z * 256; X = lambda lo: (lo + 180) / 360 * n; Y = lambda la: (1 - math.asinh(math.tan(math.radians(la))) / math.pi) / 2 * n
    m = 40075016.686 / n * math.cos(math.radians(LA0)); cx, cy = X(LO0), Y(LA0); a, b, c, d = cx - HX * U / m, cy - HY * U / m, cx + HX * U / m, cy + HY * U / m
    P = [(x, y) for x in range(int(a // 256), int(c // 256) + 1) for y in range(int(b // 256), int(d // 256) + 1)]; x0, y0 = P[0]; L = Image.new('RGB', (256 * (P[-1][0] - x0 + 1), 256 * (P[-1][1] - y0 + 1)), 'white')
    u = f'https://www.ign.es/wmts/{base}?layer={capa}&style=default&tilematrixset=GoogleMapsCompatible&Service=WMTS&Request=GetTile&Version=1.0.0&Format=image/jpeg&TileMatrix={Z}&TileCol=%d&TileRow=%d'
    with cf.ThreadPoolExecutor(6) as ex:
        for (x, y), t in zip(P, ex.map(lambda p: pide(u % p), P)): L.paste(Image.open(io.BytesIO(t)).convert('RGB'), ((x - x0) * 256, (y - y0) * 256))
    L.crop((round(a - x0 * 256), round(b - y0 * 256), round(c - x0 * 256), round(d - y0 * 256))).save(f); print(nombre, len(P), 'teselas', L.size)
def foto(n, f):
    f = f'{D}/real/{f}'
    if not os.path.exists(f): open(f, 'wb').write(pide(f'https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg'))
if __name__ == '__main__':
    foto(18115964, 'lonja.jpg'); mapa('mapa-ign', 'IGNBaseTodo', 'ign-base', 19)
