"""Personas adultas de papel recortado, de perfil y a tamaño real: una unidad es un metro. Encima de la biblioteca del vídeo 01.
Miran hacia +X. Cada pieza es una cartulina; las articulaciones son vacíos que giran, y pose() las coloca."""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'video-01'))
from papel import *

def curva(P, paso=7):
    """Curva cerrada que pasa por los puntos (Catmull-Rom). Un punto con un 1 detrás es una esquina."""
    n = len(P); o = []
    for i in range(n):
        a, b, c, d = P[i-1], P[i], P[(i+1) % n], P[(i+2) % n]
        if len(b) > 2: a = b
        if len(c) > 2: d = c
        for k in range(paso):
            u = k/paso; o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*u+(2*a[j]-5*b[j]+4*c[j]-d[j])*u*u+(3*b[j]-a[j]-3*c[j]+d[j])*u**3) for j in (0, 1)))
    return o
def pz(P, color, y=0, padre=None, g=.012, canto='papel', liso=True): return losa(curva(P) if liso else P, color, g, canto, y=y, bisel=.0022, padre=padre)
def manga(l, a, b): return curva([(-a/2, .03), (0, .055), (a/2, .03), (b/2, -l), (0, -l-.02), (-b/2, -l)])
def gira(o, g): o.rotation_euler.y = -math.radians(g)          # grados hacia delante

PASO = math.radians(22)
class Adulto:
    def __init__(s, piel='pielA', abrigo='mostaza', pantalon='noche', bota='coral', pelo='tinta', peinado='mono', bufanda=None, gafas=False, barba=None, gorra=None, largo=.60, mochila=None, alto=1.70, mira=1, sombra='#D9962A', recto=False):
        e = s.e = alto/1.70; s.zancada = 4*.78*math.sin(PASO)*e; s.r = vacio('adulto'); s.r.scale = (e*mira, e, e); c = s.c = vacio('cuerpo', s.r); s.pi = []; s.br = []
        for y in (.055, .012):                                                        # la pierna de detrás y la de delante
            h = vacio('cadera', c, (-.01, y, .88)); pz([(-.085, .06), (.075, .06), (.062, -.40), (-.058, -.40)], pantalon, 0, h); k = vacio('rodilla', h, (0, -.004, -.40)); pz([(-.058, .03), (.062, .03), (.050, -.38), (-.046, -.38)], pantalon, 0, k)
            t = vacio('tobillo', k, (0, -.003, -.38)); pz([(-.05, .07, 1), (.054, .07, 1), (.066, -.01), (.13, -.035), (.185, -.065), (.188, -.10, 1), (-.062, -.10, 1), (-.058, -.02)], bota, 0, t, .014); s.pi.append((h, k, t))
        s.t = t = vacio('tronco', c, (0, 0, .92))
        def brazo(y, tono):
            h = vacio('hombro', t, (-.012, y, .45)); losa(manga(.27, .108, .092), tono, .012, padre=h, bisel=.0022); k = vacio('codo', h, (0, -.006, -.27)); m = vacio('muneca', k, (0, .004, -.235))
            pz([(-.026, .03), (.024, .03), (.034, -.03), (.030, -.088), (.004, -.104), (-.024, -.082), (-.03, -.02)], piel, 0, m); pz([(.016, .0), (.042, -.018), (.046, -.050), (.032, -.056), (.018, -.03)], piel, -.006, m); losa(manga(.235, .092, .074), tono, .012, padre=k, bisel=.0022, y=-.003); return h, k, m
        s.br.append(brazo(.075, sombra)); z = largo-.92
        if mochila: pz([(-.10, .47), (-.20, .50), (-.29, .42), (-.31, .20), (-.28, .06), (-.10, .05)], mochila, .02, t, .05); pz([(-.20, .30), (-.33, .28), (-.33, .10), (-.20, .08)], 'menta', -.01, t, .03)
        if recto: pz([(.055, .51), (.108, .44), (.142, .33), (.146, .20), (.142, .06), (.146, z, 1), (-.132, z-.005, 1), (-.126, .06), (-.118, .22), (-.118, .36), (-.066, .51)], abrigo, -.012, t, .014)
        else: pz([(.055, .51), (.10, .44), (.142, .33), (.140, .22), (.118, .10), (.150, z+.12), (.172, z, 1), (-.172, z-.01, 1), (-.158, z+.16), (-.095, .12), (-.112, .28), (-.108, .40), (-.062, .51)], abrigo, -.012, t, .014)
        pz([(.122, .36), (.128, .22), (.124, .10), (.126, z+.02), (.118, z+.02), (.116, .10), (.120, .22), (.114, .36)] if recto else [(.122, .36), (.128, .22), (.108, .10), (.146, z+.02), (.138, z+.02), (.099, .10), (.118, .22), (.112, .36)], 'tinta', -.0205, t, .003, 'tinta'); pz([(-.03, .02, 1), (.05, .03, 1), (.052, .015, 1), (-.028, .005, 1)], 'tinta', -.0205, t, .003, 'tinta')
        s.k = k = vacio('cabeza', t, (.0, -.002, .53))                                # gira por la nuca
        pz([(.046, -.05), (.052, .005), (.078, .012), (.108, .020), (.117, .036), (.107, .050), (.119, .062), (.109, .070), (.121, .080), (.113, .093), (.146, .104), (.140, .117), (.114, .142), (.117, .162), (.106, .198), (.066, .226), (0, .236), (-.07, .18), (-.062, .06), (-.048, -.05)], piel, 0, k, .012)
        if barba: pz([(.112, .092), (.126, .078), (.110, .068), (.124, .040), (.112, .008), (.070, -.012), (.020, .020), (-.004, .090), (.016, .110), (.040, .070), (.078, .072)], barba, -.009, k, .006)
        losa(disco(.0065, 14, cx=.089, cz=.137), 'tinta', .003, 'tinta', padre=k, y=-.0085, bisel=0); pz([(.070, .163), (.092, .171), (.108, .163), (.106, .158), (.091, .165), (.072, .157)], pelo, -.0085, k, .003, pelo); losa(disco(.015, 18, cx=.066, cz=.088), 'coral', .002, 'coral', padre=k, y=-.0075, bisel=0)
        if not barba: pz([(.119, .0712), (.100, .066), (.090, .070), (.100, .0705)], 'teja', -.0085, k, .003, 'teja')
        P = dict(mono=[(.112, .176), (.105, .222), (.050, .262), (-.03, .262), (-.098, .205), (-.106, .125), (-.080, .055), (-.045, .060), (-.012, .110), (.012, .150), (.050, .168), (.085, .200)],
                 corto=[(.114, .186), (.116, .232), (.055, .268), (-.03, .262), (-.094, .205), (-.098, .130), (-.074, .070), (-.050, .078), (-.030, .125), (-.004, .145), (.010, .185), (.070, .200)],
                 rizo=[(.118, .180), (.140, .232), (.105, .285), (.045, .318), (-.03, .322), (-.100, .292), (-.150, .235), (-.168, .160), (-.155, .085), (-.115, .030), (-.062, .025), (-.030, .075), (-.004, .130), (.040, .165), (.080, .196)],
                 melena=[(.114, .180), (.108, .228), (.050, .266), (-.03, .264), (-.100, .205), (-.118, .120), (-.130, .0), (-.120, -.075), (-.060, -.085), (-.010, -.050), (.004, .040), (-.002, .110), (.025, .155), (.075, .190)])[peinado]
        if peinado == 'mono': losa(disco(.056, 26, cx=-.080, cz=.285), pelo, .012, padre=k, y=.004, bisel=.0022)
        if peinado != 'melena': losa(disco(.021, 18, rx=.015, cx=-.006, cz=.105), piel, .006, padre=k, y=-.011, bisel=.001)
        pz(P, pelo, -.010 if peinado != 'melena' else -.013, k, .010, pelo)
        if gorra: pz([(-.108, .165), (-.090, .235), (-.02, .275), (.06, .262), (.110, .215), (.118, .180), (.02, .176)], gorra, -.018, k, .012); pz([(.098, .200), (.176, .186), (.182, .174), (.090, .176)], gorra, -.022, k, .010)
        if gafas:
            a, b = disco(.0265, 26, rx=.018, cx=.093, cz=.134), disco(.0215, 26, rx=.0135, cx=.093, cz=.134)
            for i in range(26): j = (i+1) % 26; losa([a[i], a[j], b[j], b[i]], 'tinta', .003, 'tinta', padre=k, y=-.013, bisel=0)
            losa([(.076, .140), (.076, .134), (-.004, .122), (-.004, .128)], 'tinta', .003, 'tinta', padre=k, y=-.0165, bisel=0)
        if bufanda: pz([(-.078, .50), (-.070, .565), (.0, .580), (.082, .555), (.096, .500), (.040, .468), (-.040, .470)], bufanda, -.022, t, .016); s.cola = vacio('cola', t, (-.055, -.012, .52)); pz([(.0, .02), (-.05, .0), (-.105, -.13), (-.15, -.30, 1), (-.075, -.33, 1), (-.02, -.14), (.03, -.02)], bufanda, 0, s.cola, .012)
        s.br.append(brazo(-.040, abrigo)); s.pose()
    def pose(s, piernas=((-3, 0), (4, -2)), brazos=((6, 8), (-4, 10)), tronco=0, cabeza=0, x=None, y=None):
        """piernas: (cadera, rodilla) de la de detrás y la de delante; brazos: (hombro, codo) igual. Grados hacia delante."""
        zs = []
        for (h, k, t), (a, b) in zip(s.pi, piernas): gira(h, a); gira(k, b); gira(t, -(a+b) if abs(a+b) < 14 else -(a+b)*.55); zs.append(.40*math.cos(math.radians(a))+.38*math.cos(math.radians(a+b))+.10)
        s.c.location.z = max(zs)-.88
        for (h, k, _), (a, b) in zip(s.br, brazos): gira(h, a-tronco); gira(k, b)
        gira(s.t, tronco); gira(s.k, cabeza)
        if x is not None: s.r.location.x = x
        if y is not None: s.r.location.y = y
        return s
    def anda(s, f, carga=False):
        """Un paso: f de 0 a 1 es la zancada entera (dos pasos). El pie de apoyo no resbala si el cuerpo avanza f*s.zancada."""
        def pierna(u):
            u %= 1
            if u < .5: return math.degrees(math.asin(math.sin(PASO)*(1-4*u))), -4*math.sin(2*math.pi*u)
            v = 2*u-1; return math.degrees(PASO)*(2*suave(v)-1), -58*math.sin(math.pi*v**.85)**1.1
        q = math.cos(2*math.pi*f); return s.pose((pierna(f+.5), pierna(f)), ((20*q, 16), (-20*q, 18) if not carga else (-30, 4)), tronco=-2.5, cabeza=2)
    def para(s, u, carga=False, brazo=(-4, 8), otro=(-4, 8), cabeza=0):
        """Del último paso (f entero) a quedarse de pie. Devuelve lo que avanza el cuerpo."""
        v = 1-(1-corta(u))**2; g = math.degrees(PASO); m = lambda a, b: a+(b-a)*v; s.pose(((m(-g, -4), -42*math.sin(math.pi*corta(u))), (m(g, 3), -2*v)), ((m(20, brazo[0]), m(16, brazo[1])), (m(-30 if carga else -20, otro[0]), m(4 if carga else 18, otro[1]))), m(-2.5, 0), m(2, cabeza)); return .78*(math.sin(PASO)-math.sin(math.radians(m(g, 3))))*s.e
def mano(p, i=1): bpy.context.view_layer.update(); return p.br[i][2].matrix_world @ Vector((.004, 0, -.055))

class Maleta:
    """Maleta de cabina: 38 × 56 cm, ruedas y tirador hasta 1 m. pose(x, y, grados): de pie o inclinada para tirar de ella."""
    def __init__(s, color='coral'):
        s.r = vacio('maleta'); g = s.g = vacio('giro', s.r)
        for x in (-.05, .05): losa(rect(.012, .50, 0, x, .82), 'plomo', .012, padre=g, y=.01, bisel=0)
        losa(rect(.16, .035, .015, 0, 1.075), 'tinta', .03, padre=g, y=.0); losa(rect(.38, .56, .06, 0, .36), color, .10, padre=g)
        for x in (-.115, -.038, .038, .115): losa(rect(.020, .47, .01, x, .36), 'teja', .006, 'teja', padre=g, y=-.054, bisel=0)
        losa(rect(.13, .10, .015, .0, .47), 'papel', .006, padre=g, y=-.060, bisel=.001); losa(rect(.09, .012, 0, .0, .485), 'verde', .003, 'verde', padre=g, y=-.0645, bisel=0); losa(rect(.06, .012, 0, -.015, .455), 'gris', .003, 'gris', padre=g, y=-.0645, bisel=0)
        for x in (-.14, .14): losa(disco(.042, 20, cx=x, cz=.045), 'tinta', .03, padre=g, y=-.03); losa(disco(.016, 14, cx=x, cz=.045), 'papel', .008, padre=g, y=-.048, bisel=0)
    def pose(s, x, y, g=0):
        """x es el eje de la maleta de pie. Al inclinarla (g, hacia quien tira) rueda sobre las ruedas de su lado."""
        a = math.radians(g); s.r.location = (x, y, 0); gira(s.g, -g); s.g.location = (.14-(.14*math.cos(a)+.045*math.sin(a)), 0, .045-(.045*math.cos(a)-.14*math.sin(a))); return s
    def sigue(s, m, y, u, parada):
        """La lleva la mano m. u: 1 tirando de ella, 0 de pie en el sitio parada."""
        g = min(range(20, 65), key=lambda q: abs(1.03*math.cos(math.radians(q))+.14*math.sin(math.radians(q))+.045-m.z)); a = math.radians(g); return s.pose(parada+(m.x-1.03*math.sin(a)-.14*(1-math.cos(a))-parada)*u, y, g*u)
