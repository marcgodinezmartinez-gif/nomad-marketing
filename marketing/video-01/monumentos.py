"""Edificios de papel que se levantan desde su recortable. Cada función devuelve (grupo, Pliegue).
Pliegue.abre(x) los pone entre tumbados (0) y en pie (1). La fachada mira hacia -Y."""
import math, random
from papel import *
LUZ = ('#FFC765', '#FFB84D', '#FFDD94')
def vent(i=0): return mat_luz(f'ventana{i % 3}', LUZ[i % 3])
class Pop(Pliegue):
    """Pliegue con piezas que además suben por dentro, como un desplegable."""
    def grupo(s, z0, desde, ini, dur, padre=None): g = vacio('sube', padre or s.g); s.sube.append((g, z0, desde, ini, dur)); return g
    def abre(s, x):
        for g, z0, de, ini, dur in s.sube:
            k = rebota(tramo(x, ini, ini+dur), 1.1); g.location.z = z0+de*(1-k)
            for h in g.children_recursive: h.hide_render = x <= ini
        super().abre(x)
        for g, z0, de, ini, dur in s.sube:
            if x <= ini:
                for h in g.children_recursive: h.hide_render = True
def muro(pl, pts, color, x=0, y=0, giro=0, z0=0, ini=0, dur=.45, cosas=(), padre=None, cerrado=90, grosor=.05):
    """Pared con bisagra en la base. cosas: [(x, z, puntos, color)] pegadas a la fachada."""
    h = vacio('bis', padre or pl.g, (x, y, z0)); a = math.radians(giro); h.rotation_euler = (0, 0, a); h['base'] = (0, 0, a); losa(pts, color, grosor, padre=h)
    for c in cosas: losa([(px+c[0], pz+c[1]) for px, pz in c[2]], c[3], c[4] if len(c) > 4 else .03, 'papel' if len(c) > 5 else 'tinta', padre=h, y=-.03-(c[4]/2 if len(c) > 4 else 0), bisel=0)
    pl.panel(h, 'X', cerrado, ini, dur); return h
def almenado(w, h, n=7, a=.16):
    p = [(-w/2, 0), (w/2, 0), (w/2, h)]; m = 2*n-1; q = w/m
    for i in range(m-1, -1, -1): z = h+(a if i % 2 == 0 else 0); p += [(-w/2+(i+1)*q, z), (-w/2+i*q, z)]
    return p[:2]+p[3:]
def con_arco(w, h, aw, ah, techo=None):
    """Muro con un arco abierto en la base; techo: puntos de arriba, de derecha a izquierda."""
    r = aw/2; n = 14; ar = [(r*math.cos(math.pi*i/n), ah-r+r*math.sin(math.pi*i/n)) for i in range(n+1)]
    return [(w/2, 0)]+(techo or [(w/2, h), (-w/2, h)])+[(-w/2, 0), (-r, 0)]+ar[::-1]+[(r, 0)]
def rejilla(cols, filas, dx, dz, z0, pts, m=0, marco=None):
    o = []
    for i in range(cols):
        for j in range(filas):
            x = (i-(cols-1)/2)*dx; z = z0+j*dz; o.append((x, z, pts, vent(m+i*2+j)))
    return o
def caja4(pl, w, d, fr, la, color, x=0, y=0, z0=0, ini=0, dur=.45, vf=(), vl=(), padre=None, dentro=None):
    """Cuatro paredes: fr y la son los puntos de la fachada y del lateral."""
    return [muro(pl, fr, color, x, y-d/2, 0, z0, ini, dur, vf, padre), muro(pl, la, color, x+w/2, y, 90, z0, ini+.05, dur, vl, padre), muro(pl, fr, color, x, y+d/2, 180, z0, ini+.1, dur, vf, padre), muro(pl, la, color, x-w/2, y, -90, z0, ini+.05, dur, vl, padre)]
def tapa(pl, w, d, z, color, x=0, y=0, ini=.4, dur=.3, padre=None):
    h = vacio('tapa', padre or pl.g, (x, y+d/2, z)); h['base'] = (0, 0, 0); o = losa(rect(w, d), color, .05, padre=h); o.rotation_euler.x = math.pi/2; o.location = (0, -d/2, 0); pl.panel(h, 'X', -100, ini, dur); return h
def banderin(pl, x, y, z, color='coral', padre=None, ini=.7, alto=.6):
    h = vacio('mastil', padre or pl.g, (x, y, z)); h['base'] = (0, 0, 0); losa(rect(.035, alto, cz=alto/2), 'oro', .035, padre=h, bisel=0); losa([(0, alto-.02), (.42, alto-.12), (0, alto-.26)], color, .02, padre=h, bisel=0); pl.panel(h, 'Y', 80, ini, .3)

def torre_londres():
    g = vacio('torre'); p = Pop(g); v = [(px, pz) for px, pz in arco(.2, .42)]
    f = rejilla(5, 2, .52, .82, .72, v)+[(0, 0, arco(.46, .55), 'tinta')]
    caja4(p, 3.2, 2.4, almenado(3.2, 2.5, 8), almenado(2.4, 2.5, 6), 'piedra', ini=0, dur=.42, vf=f, vl=rejilla(3, 2, .6, .82, .72, v, 1)); tapa(p, 3.1, 2.3, 2.38, 'arena', ini=.32)
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        s = vacio('torreta', g, (sx*1.6, sy*1.2, 0)); corona(p, 8, .40, 3.2, 'piedra', ini=.10+.05*i, dur=.42, padre=s, ventanas=[(0, 2.62, arco(.1, .26), vent(i))])
        t = p.grupo(3.2, -1.2, .42+.05*i, .32, s); corona(p, 8, .43, .62, 'plomo', ini=.42+.05*i, dur=.36, padre=t, perfil='cupula', segs=5); bola(.07, 'oro', t, (0, 0, .72)); banderin(p, 0, 0, .72, ('coral', 'menta', 'mostaza', 'coral')[i], t, .72, .55)
    # muralla baja y un guardián de rojo
    muro(p, almenado(1.7, .85, 4, .12), 'arena', 2.05, -2.05, 0, ini=.05, dur=.35)
    h = vacio('guardia', g, (.95, -1.75, 0)); h['base'] = (0, 0, 0); losa([(-.16, .22), (.16, .22), (.11, .66), (-.11, .66)], 'teja', .05, padre=h); losa(disco(.09, 18, cz=.75), 'pielA', .05, padre=h); losa(rect(.24, .1, .02, 0, .85), 'tinta', .06, padre=h); losa(rect(.18, .24, 0, 0, .12), 'tinta', .04, padre=h); p.panel(h, 'X', 90, .55, .3)
    return g, p

def puente(largo=5.2):
    """Tower Bridge visto a lo largo: se pasa por dentro de los dos arcos."""
    g = vacio('puente'); p = Pop(g); W = 3.7; H = 4.5; v = arco(.2, .46); vl = rejilla(1, 3, .5, .95, 1.2, v)
    for k, y in enumerate((0, largo)):
        i0 = .05+.13*k; f = [(x, z, v, vent(k+j)) for j, (x, z) in enumerate(((-1.45, 1.2), (1.45, 1.2), (-1.45, 2.2), (1.45, 2.2), (-1.35, 3.4), (-.45, 3.4), (.45, 3.4), (1.35, 3.4)))]+[(0, 4.14, rect(W-.1, .1), 'oro'), (0, 3.12, rect(W-.1, .08), 'oro')]
        caja4(p, W, 1.3, con_arco(W, H, 2.35, 2.95), rect(1.3, H, cz=H/2), 'piedra', 0, y, ini=i0, dur=.4, vf=f, vl=vl)
        t = p.grupo(H, -1.6, i0+.33, .34); t.location.y = y; corona(p, 4, 1.02, 1.9, 'plomo', ini=i0+.33, dur=.34, perfil='cono', padre=t); t.scale = (1.45, .62, 1)
        for sx in (-1, 1):
            for sy in (-1, 1):
                s = vacio('esq', g, (sx*W/2, y+sy*.65, 0)); corona(p, 6, .23, H+.35, 'piedra', ini=i0+.06, dur=.4, padre=s); c = p.grupo(H+.35, -1, i0+.36, .3, s); corona(p, 6, .25, .85, 'plomo', ini=i0+.36, dur=.3, perfil='cono', padre=c); bola(.06, 'oro', c, (0, 0, .9))
    for sx in (-1, 1):   # pasarelas altas y barandillas
        h = muro(p, rect(largo-1.3, .55, cz=.27), '#3FA7B8', sx*1.05, largo/2, 90*sx, 3.35, .5, .3, [((i-4)*.42, .27, rect(.05, .5), 'papel') for i in range(9)])
        muro(p, rect(largo-1.3, .42, cz=.21), '#3FA7B8', sx*1.72, largo/2, 90*sx, 0, .2, .3, [((i-4)*.42, .21, rect(.05, .4), 'papel') for i in range(9)])
        n = 12; ca = []; cb = []   # las cadenas de los lados
        for i in range(n+1): u = i/n; z = .5+2.9*(1-u)**2; ca.append((-3.4*u, z)); cb.append((-3.4*u, z-.16))
        for y, gi in ((-.65, 90), (largo+.65, -90)): muro(p, ca+cb[::-1], '#3FA7B8', sx*1.72, y, gi, 0, .55, .3, [(-3.4*u, .0, rect(.04, .5+2.9*(1-u)**2, cz=(.5+2.9*(1-u)**2)/2), '#3FA7B8') for u in (.2, .4, .6, .8)])
    return g, p

def mercado():
    g = vacio('mercado'); p = Pop(g); W = 4.6; D = 2.6
    for k in range(3):   # tres naves con arco de cristal
        x = (k-1)*1.55; r = .74; ar = [(r*math.cos(math.pi*i/16), 1.75+r*math.sin(math.pi*i/16)) for i in range(17)]; pts = [(-.78, 0), (-.62, 0), (-.62, 1.5), (.62, 1.5), (.62, 0), (.78, 0), (.78, 1.75)]+ar[1:-1]+[(-.78, 1.75)]
        cr = [(.62*math.cos(math.pi*i/12), 1.72+.6*math.sin(math.pi*i/12)) for i in range(13)]
        for y, gi, i0 in ((-D/2, 0, .04*k), (D/2, 180, .1+.04*k)): muro(p, pts, 'verde', x, y, gi, 0, i0, .42, [(0, 0, cr, vent(k)), (0, 0, rect(.05, .62, cz=2.0), 'verde', .05), (0, 0, rect(1.3, .06, cz=1.74), 'verde', .05)]+[(s*.33, 0, [(-.02, 1.75), (.02, 1.75), (.02+s*.0, 2.2), (-.02, 2.2)], 'verde', .05) for s in (-1, 1)])
        me = vacio('boveda', g, (x, 0, 1.75)); me['base'] = (0, 0, 0)
        for i in range(8):
            a = math.pi*(i+.5)/8; o = losa(rect(2*r*math.tan(math.pi/16)+.01, D), 'cielo' if i % 2 else 'papel', .04, padre=me); o.rotation_euler = (math.pi/2, 0, 0); o.rotation_euler = Euler((math.pi/2, a-math.pi/2, 0), 'XYZ'); o.location = (r*math.cos(a), 0, r*math.sin(a)); o.rotation_mode = 'XYZ'; o.matrix_local = Matrix.Translation((r*math.cos(a), 0, r*math.sin(a))) @ Matrix.Rotation(math.pi/2-a, 4, 'Y') @ Matrix.Rotation(math.pi/2, 4, 'X')
        p.panel(me, 'Y', 0, .40+.04*k, .3, True)
    s = muro(p, rect(3.9, .46, .1, 0, .23), 'tinta', 0, -D/2-.12, 0, 1.36, .5, .35); letras('BOROUGH MARKET', .34, 'papel', F_SANS_B, s, (0, -.05, .23))
    for k, (x, c) in enumerate(((-1.7, 'coral'), (0, 'mostaza'), (1.7, 'menta'))):   # puestos con toldo de rayas
        h = vacio('puesto', g, (x, -D/2-.85, 0)); h['base'] = (0, 0, 0); losa(rect(1.15, .42, .03, 0, .21), 'kraft', .5, padre=h)
        for sx in (-1, 1): losa(rect(.05, 1.0, 0, sx*.54, .5), 'papel', .05, padre=h, y=-.22)
        for j in range(6): o = losa([((j-3)*.21, 0), ((j-2)*.21, 0), ((j-2)*.21, .56), ((j-3)*.21, .56)], c if j % 2 == 0 else 'papel', .03, padre=h, y=-.42, bisel=0); o.location.z = .92; o.rotation_euler.x = math.radians(-58)
        r = random.Random(k)
        for j in range(11): bola(.075, r.choice(('coral', 'mostaza', 'verde', 'teja', 'menta')), h, (-.45+.09*j, -.12+.12*(j % 2), .47))
        p.panel(h, 'X', 85, .45+.08*k, .35)
    return g, p

def san_pablo():
    g = vacio('sanpablo'); p = Pop(g); v = arco(.26, .6); W = 3.7; D = 2.7; H = 2.05
    caja4(p, W, D, rect(W, H, cz=H/2), rect(D, H, cz=H/2), 'piedra', ini=0, dur=.38, vf=[(s*1.25, .5, v, vent(1)) for s in (-1, 1)]+[(0, H-.12, rect(W+.04, .1), 'arena', .06)], vl=rejilla(4, 1, .6, 1, .55, v)); tapa(p, W, D, H-.02, 'arena', ini=.28)
    h = vacio('portico', g, (0, -D/2-.42, 0)); h['base'] = (0, 0, 0); losa(rect(2.2, .14, cz=.07), 'arena', .55, padre=h)
    for i in range(6): losa(rect(.13, 1.25, cx=(i-2.5)*.37, cz=.76), 'papel', .13, padre=h, y=-.12)
    losa(rect(2.2, .16, cz=1.46), 'piedra', .5, padre=h); losa([(-1.16, 1.54), (1.16, 1.54), (0, 2.12)], 'piedra', .5, padre=h); losa(disco(.15, 24, cz=1.74), 'oro', .05, padre=h, y=-.27); losa(arco(.42, .95), 'tinta', .03, padre=h, y=.18).location.z = .14; p.panel(h, 'X', 88, .16, .36)
    for sx in (-1, 1):   # las dos torres de la fachada
        s = vacio('torre', g, (sx*1.5, -D/2-.1, 0)); corona(p, 8, .40, 2.75, 'piedra', ini=.12, dur=.38, padre=s, ventanas=[(0, 1.95, arco(.13, .5), vent(2))]); t = p.grupo(2.75, -1.1, .42, .34, s); corona(p, 8, .30, .5, 'piedra', ini=.42, dur=.3, padre=t, ventanas=[(0, .1, arco(.1, .3), vent(0))]); corona(p, 8, .34, .5, 'plomo', z0=.5, ini=.46, dur=.3, perfil='cupula', padre=t, segs=5); bola(.08, 'oro', t, (0, 0, 1.06))
    T = p.grupo(H, -2.2, .36, .5); T.location.y = .15   # el tambor y la cúpula suben por dentro
    corona(p, 18, 1.16, 1.15, 'piedra', ini=.36, dur=.36, padre=T, ventanas=[(0, .28, arco(.17, .66), vent(1))]); corona(p, 18, 1.26, .10, 'arena', z0=1.1, ini=.4, dur=.3, padre=T)
    corona(p, 18, 1.12, 1.38, 'plomo', z0=1.2, ini=.44, dur=.46, perfil='cupula', padre=T, segs=9); L = p.grupo(2.5, -1.5, .56, .3, T); corona(p, 8, .2, .5, 'piedra', ini=.62, dur=.3, padre=L, ventanas=[(0, .1, arco(.07, .3), vent(0))]); corona(p, 8, .22, .24, 'oro', z0=.5, ini=.66, dur=.3, padre=L, perfil='cupula', segs=4); bola(.09, 'oro', L, (0, 0, .84)); losa(rect(.05, .42, cz=1.1), 'oro', .05, padre=L); losa(rect(.24, .05, cz=1.17), 'oro', .05, padre=L)
    return g, p

def tate():
    g = vacio('tate'); p = Pop(g); W = 5.0; D = 1.9; H = 2.5; v = rect(.17, 1.35, cz=.67)
    f = rejilla(12, 1, .38, 1, .55, v)+[(0, H-.1, rect(W+.02, .1), '#B4583F', .06)]; caja4(p, W, D, rect(W, H, cz=H/2), rect(D, H, cz=H/2), 'ladrillo', ini=0, dur=.38, vf=f, vl=rejilla(4, 1, .4, 1, .55, v)); tapa(p, W, D, H-.02, '#7E3A2B', ini=.28)
    T = p.grupo(H, -1, .36, .34); caja4(p, W-.5, D-.7, rect(W-.5, .5, cz=.25), rect(D-.7, .5, cz=.25), mat_luz('lucernario', '#BFF5EA', '#CFE9E3'), ini=.36, dur=.3, padre=T); tapa(p, W-.5, D-.7, .5, 'papel', ini=.5, padre=T)
    C2 = p.grupo(0, -4.2, .22, .56); hc = 5.9   # la chimenea sube como un telescopio
    cc = vacio('chimenea', C2, (0, -D/2-.12, 0))
    losa(rect(.98, hc, cz=hc/2), 'ladrillo', .98, 'ladrillo', padre=cc)
    for i in range(4): losa(rect(.07, hc-1.5, cx=(i-1.5)*.24, cz=(hc-1.5)/2+.8), '#7E3A2B', .03, padre=cc, y=-.5, bisel=0)
    losa(rect(1.06, .5, cz=hc-.3), '#B4583F', 1.06, padre=cc); losa(rect(.9, .14, cz=hc+.02), mat_luz('faro', '#5EEAD4', '#7FA5A0'), .9, padre=cc)
    h = muro(p, rect(3.3, .42, .06, 0, .21), 'papel', 0, -D/2-.75, 0, .02, .55, .3); letras('TATE MODERN', .36, 'tinta', F_SANS_B, h, (0, -.05, .21)); return g, p

PAREDES = ['mostaza', 'coral', 'arena', '#D98E73', 'cielo', '#F0B9A0', 'piedra', '#8CC7BA', 'ladrillo']; TEJADOS = ['teja', '#4B6B66', 'ladrillo', '#7E3A2B', 'verde']
def casa(k, w=1.3, d=1.2, h=1.7, tienda=False):
    """Casita con tejado a dos aguas. k decide colores y detalles."""
    r = random.Random(k); g = vacio(f'casa{k}'); p = Pop(g); c = r.choice(PAREDES); al = .5*w*r.uniform(.8, 1.15); v = rect(.2, .3, .02) if r.random() < .6 else arco(.2, .34); z1 = .95 if tienda else .55; nf = max(1, int((h-z1)/.52)); nc = max(2, int(w/.45))
    fr = [(-w/2, 0), (w/2, 0), (w/2, h), (0, h+al), (-w/2, h)]; f = rejilla(nc, nf, w/nc*.92, .52, z1+.06, v, k)+[(0, h+al*.32, disco(.1, 16), vent(k))]
    if tienda: q = ('coral', 'verde', 'menta', 'mostaza')[k % 4]; f += [(0, .06, rect(w*.8, .5, .02, 0, .25), vent(k+1)), (0, .72, rect(w*.96, .15), 'tinta', .05)]
    else: f += [(0, 0, arco(.24, .42), 'tinta')]
    pa = caja4(p, w, d, fr, rect(d, h, cz=h/2), c, ini=0, dur=.5, vf=f, vl=rejilla(2, nf, .5, .52, z1+.06, v, k+1))
    l = math.hypot(w/2, al)+.10; ang = math.degrees(math.atan2(w/2, al))
    for sx in (-1, 1):
        e = vacio('alero', g, (0, 0, h+al+.03)); e['base'] = (0, 0, math.radians(90*sx)); e.rotation_euler = e['base']; o = losa(rect(d+.16, l, cz=-l/2), r.choice(TEJADOS) if sx < 0 else g.get('t', 'teja'), .05, padre=e, y=0); g['t'] = o.data.materials[0].name.split('-')[0]; o.rotation_euler.x = math.radians(-(ang)); p.panel(e, 'X', -70, .45, .4)
    if tienda:
        t = vacio('toldo', g, (0, -d/2-.02, .68)); t['base'] = (0, 0, 0); n = 7
        for j in range(n): o = losa([(-w*.48+w*.96*j/n, 0), (-w*.48+w*.96*(j+1)/n, 0), (-w*.48+w*.96*(j+1)/n, -.42), (-w*.48+w*.96*j/n, -.42)], q if j % 2 == 0 else 'papel', .025, padre=t, bisel=0); o.rotation_euler.x = math.radians(-52)
        p.panel(t, 'X', 50, .55, .3)
    if r.random() < .5:
        s = p.grupo(h+al*.4, -.7, .6, .3); losa(rect(.18, .55, cx=w*.27, cz=.25), 'ladrillo', .18, padre=s)
    return g, p

def arbol(k):
    r = random.Random(k); g = vacio('arbol'); p = Pop(g); c = r.choice(('verde', '#3E9A86', '#7DB79A', '#2E8577')); h = vacio('a', g); h['base'] = (0, 0, r.uniform(-.4, .4)); losa(rect(.08, .5, cz=.25), 'kraft', .06, padre=h)
    for gi in (0, 90): o = losa(disco(.38, 20, cz=.82, rx=.3) if k % 2 else [(-.34, .4), (.34, .4), (0, 1.35)], c, .04, padre=h); o.rotation_euler.z = math.radians(gi)
    p.panel(h, 'X', 90, 0, .6); return g, p

def autobus():
    g = vacio('bus'); W = .95; L = 2.3; H = 1.62
    losa(rect(L, H, .12, 0, H/2+.14), 'coral', W, 'coral', padre=g).rotation_euler.z = math.pi/2
    for lado in (-1, 1):
        for z in (.62, 1.28): o = losa(rect(L*.86, .34, .05), vent(0), .02, 'tinta', padre=g, bisel=0); o.rotation_euler.z = math.pi/2; o.location = (lado*(W/2+.01), 0, z)
        for y in (-.7, .7): o = losa(disco(.2, 24), 'tinta', .08, padre=g); o.rotation_euler.z = math.pi/2; o.location = (lado*W/2, y, .2); q = losa(disco(.08, 18), 'papel', .1, padre=g, bisel=0); q.rotation_euler.z = math.pi/2; q.location = (lado*W/2, y, .2)
    for s in (-1, 1):
        for z in (.62, 1.28): losa(rect(W*.8, .36, .05, 0, z), vent(1), .02, 'tinta', padre=g, y=s*(L/2+.01), bisel=0)
        losa(rect(W*.7, .17, .03, 0, .95), 'papel', .02, padre=g, y=s*(L/2+.015), bisel=0); letras('LONDRES', .13, 'tinta', F_SANS_B, g, (0, s*(L/2+.03), .95)).rotation_euler.z = 0 if s < 0 else math.pi
        for x in (-.3, .3): losa(disco(.07, 16, cx=x, cz=.34), 'oro', .03, padre=g, y=s*(L/2+.02), bisel=0)
    return g
def cabina():
    g = vacio('cabina'); p = Pop(g); caja4(p, .5, .5, rect(.5, 1.25, cz=.62), rect(.5, 1.25, cz=.62), 'coral', ini=0, dur=.5, vf=[((i-.5)*.17, .3+j*.21, rect(.13, .17), vent(i+j)) for i in range(2) for j in range(4)], vl=[((i-.5)*.17, .3+j*.21, rect(.13, .17), vent(i+j)) for i in range(2) for j in range(4)]); tapa(p, .56, .56, 1.27, 'coral'); return g, p
def farol(color='coral', r=.2):
    """Farolillo de papel plegado, con su luz por dentro."""
    g = vacio('farol'); n = 12; m = mat_luz(f'farol-{color}', C.get(color, color), C.get(color, color)); me = bpy.data.meshes.new('farol'); vs = []; fs = []; K = 7
    for k in range(K+1):
        a = math.pi*k/K; rr = r*(.32+.68*math.sin(a)); z = -r*1.0*math.cos(a)*.9
        for i in range(n): b = 2*math.pi*i/n; q = rr*(1+.06*(i % 2)); vs.append((q*math.cos(b), q*math.sin(b), z))
    for k in range(K):
        for i in range(n): fs.append((k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i))
    me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new('farol', me); bpy.context.collection.objects.link(o); o.parent = g
    for z in (-1, 1): losa(rect(r*.75, .05, cz=z*r*.93), 'oro', r*.75, 'oro', padre=g, bisel=0)
    losa(rect(.03, .2, cz=-r*1.4), 'oro', .03, padre=g, bisel=0); return g
