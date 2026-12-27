# Baja lo que hay encima de la mesa: el mapa del IGN, las piedras, la madera y la luz.
#   python bajar.py            (todo a baja/, que no se versiona)
# Mapa: © Instituto Geográfico Nacional (IGN), CC BY 4.0. El crédito va en el pie del reel.
# Piedras, madera y luz: Poly Haven, CC0. Vídeos y foto: Pexels.
import concurrent.futures as cf, io, json, math, os, time, urllib.request
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'baja'); os.makedirs(D, exist_ok=True)
N, O, S, E, Z = 42.35, .75, 40.55, 3.15, 11            # lo que cubre la hoja
def pide(u):
    for k in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read()
        except Exception as e: err = e; time.sleep(1 + 2 * k)
    raise SystemExit(f'{u}: {err}')
def guarda(u, f):
    f = os.path.join(D, f); os.makedirs(os.path.dirname(f), exist_ok=True)
    if not os.path.exists(f): open(f, 'wb').write(pide(u))
def tesela(la, lo): n = 2 ** Z; return (lo + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(la))) / math.pi) / 2 * n
def mapa():
    f = os.path.join(D, 'mapa.png')
    if os.path.exists(f): return
    (x0, y0), (x1, y1) = tesela(N, O), tesela(S, E); X, Y = range(int(x0), int(x1) + 1), range(int(y0), int(y1) + 1)
    u = 'https://www.ign.es/wmts/mapa-raster?layer=MTN&style=default&tilematrixset=GoogleMapsCompatible&Service=WMTS&Request=GetTile&Version=1.0.0&Format=image/jpeg&TileMatrix=%d&TileCol=%d&TileRow=%d'
    L = Image.new('RGB', (256 * len(X), 256 * len(Y)))
    with cf.ThreadPoolExecutor(6) as ex:
        P = [(x, y) for x in X for y in Y]
        for (x, y), b in zip(P, ex.map(lambda p: pide(u % (Z, *p)), P)): L.paste(Image.open(io.BytesIO(b)).convert('RGB'), ((x - X[0]) * 256, (y - Y[0]) * 256))
    L.crop((int((x0 - X[0]) * 256), int((y0 - Y[0]) * 256), int((x1 - X[0]) * 256), int((y1 - Y[0]) * 256))).save(f); print('mapa', L.size)
def ficha(n): return json.loads(pide('https://api.polyhaven.com/files/' + n))
def textura(n, r='2k'):
    d = ficha(n)
    for k, s in (('Diffuse', 'diff'), ('Rough', 'rough'), ('nor_gl', 'nor')):
        if k in d: guarda(d[k][r]['jpg']['url'], f'{n}/{s}.jpg')
def luz(n, r='2k'): guarda(ficha(n)['hdri'][r]['hdr']['url'], f'luz/{n}.hdr')
def modelo(n, r='2k'):
    g = ficha(n)['gltf'][r]['gltf']; guarda(g['url'], f'{n}/{n}.gltf')
    for p, v in g['include'].items(): guarda(v['url'], f'{n}/{p}')
px = lambda n: f'https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg'
REAL = [('https://videos.pexels.com/video-files/32403545/13823065_1080_1920_60fps.mp4', 'real/funi.mp4'), ('https://videos.pexels.com/video-files/9306312/9306312-uhd_2560_1440_30fps.mp4', 'real/mon.mp4'), (px(29570821), 'real/29570821-g.jpg'), (px(17807935), 'real/17807935-g.jpg')]
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(6) as ex:
        for f in [ex.submit(guarda, *r) for r in REAL] + [ex.submit(mapa)] + [ex.submit(textura, n) for n in ('wood_table',)] + [ex.submit(luz, n) for n in ('small_empty_room_1',)] \
               + [ex.submit(modelo, n) for n in ('namaqualand_stones_01', 'namaqualand_rocks_01')]: f.result()
