"""Música y efectos hechos por código. La percusión es papel y cartón; los golpes de la torre salen de la simulación.
Escribe tmp/musica.wav, tmp/efectos.wav, tmp/mezcla.wav y tmp/mezcla_voz.wav (con hueco para la voz)."""
import numpy as np, json, os, math
from scipy.signal import lfilter, butter, sosfilt, fftconvolve, resample_poly
from scipy.ndimage import maximum_filter1d
import soundfile as sf
AQUI = os.path.dirname(os.path.abspath(__file__)); G = json.load(open(f"{AQUI}/{os.environ.get('GUION', 'guion.json')}")); SR = 48000; DUR = G['fin']; N = int(DUR*SR); R = np.random.default_rng(7)
mus = np.zeros((N+SR*3, 2)); efe = np.zeros_like(mus); eco = np.zeros_like(mus)
def T(d): return np.arange(int(d*SR))/SR
def pon(bus, x, t, v=1., pan=0., rev=0.):
    i = int(round(t*SR)); 
    if i < 0: x = x[-i:]; i = 0
    x = x[:max(0, len(bus)-i)]; a = (pan+1)*math.pi/4; s = np.stack([x*math.cos(a), x*math.sin(a)], 1)*v*1.2; bus[i:i+len(x)] += s
    if rev: eco[i:i+len(x)] += s*rev
def banda(x, a, b, o=2): return sosfilt(butter(o, [a/(SR/2), min(.98, b/(SR/2))], 'band', output='sos'), x)
def bajo(x, f, o=2): return sosfilt(butter(o, f/(SR/2), 'low', output='sos'), x)
def ruido(d): return R.standard_normal(int(d*SR))
def f(n): return 440*2**((n-69)/12)
# ── instrumentos ──
def cuerda(n, d=1.2, br=.5, am=.996):
    """Cuerda pulsada (Karplus-Strong)."""
    P = SR/f(n); k = int(P); x = np.zeros(int(d*SR)); e = bajo(ruido(k/SR+.001)[:k], 900+7000*br); x[:k] = e/np.abs(e).max(); a = np.zeros(k+2); a[0] = 1; fr = P-k; a[k] = -am*(1-fr); a[k+1] = -am*fr; y = lfilter([1], a, x); y = bajo(y, 1200+6000*br); return y*np.exp(-T(d)*2.2/d)[:len(y)]*.6
def lamina(n, d=.9, duro=.5):
    """Lámina de madera, entre kalimba y marimba."""
    t = T(d); w = 2*np.pi*f(n)*t; y = np.sin(w)*np.exp(-t*5.2)+.34*duro*np.sin(3.93*w)*np.exp(-t*17)+.16*duro*np.sin(9.2*w)*np.exp(-t*34)+.10*np.sin(2*w)*np.exp(-t*8); y[:240] *= np.linspace(0, 1, 240)**.5; return y*.5
def colchon(ns, d, br=900):
    t = T(d); y = np.zeros(len(t))
    for n in ns:
        for de in (-.035, .0, .03): p = (f(n+de)*t+R.uniform()) % 1; y += (2*np.abs(2*p-1)-1)
    e = np.minimum(1, t/.35)*np.minimum(1, (d-t)/.5); return bajo(y, br)*e/len(ns)*.21
def bombo(): t = T(.28); return (np.sin(2*np.pi*(52*t+34*(1-np.exp(-t*34))/8))*np.exp(-t*15)+bajo(ruido(.28), 700)*np.exp(-t*60)*.9)*.95   # golpe en una caja de cartón
def palma():
    y = np.zeros(int(.22*SR))
    for d0, a in ((0, .6), (.011, .8), (.024, 1)): k = int(d0*SR); q = banda(ruido(.19), 900, 5200)*np.exp(-T(.19)*34); y[k:k+len(q)] += q[:len(y)-k]*a
    return y*.42
def roce(d=.06, a=3500, b=11000, v=.2): t = T(d); return banda(ruido(d), a, b)*np.sin(np.pi*np.minimum(1, t/d))**1.5*v
# ── papel ──
def hoja_cae(s=.5, tam=1.):
    """Una hoja o un libro que aterriza: chasquido, cuerpo y un poco de aire."""
    d = .20; t = T(d); y = banda(ruido(d), 500/tam, 6500/tam**.5)*np.exp(-t*(46/tam**.4))*.7+bajo(ruido(d), 260/tam**.3)*np.exp(-t*24)*2.4*tam*.7; return y*s*.5
def arruga(d, n, a=1200, b=8000, v=.3):
    y = np.zeros(int(d*SR)+2000)
    for _ in range(n): k = int(R.beta(1.3, 2.2)*d*SR); m = int(R.uniform(60, 700)); y[k:k+m] += ruido(m/SR+.001)[:m]*np.exp(-np.linspace(0, 6, m))*R.uniform(.2, 1)**2
    return banda(y, a, b)*v
def pliegue(d=.5, sube=True, v=.4, tam=1.):
    """Cartulina que se levanta: aleteo que se acelera y un golpecito al quedar en pie."""
    t = T(d); fr = np.linspace(14, 46, len(t)) if sube else np.linspace(40, 12, len(t)); am = (.5+.5*np.sin(2*np.pi*np.cumsum(fr)/SR))**3; y = banda(ruido(d), 420/tam, 4200/tam)*am*np.sin(np.pi*t/d)**.7*v; q = hoja_cae(.9, tam); z = np.zeros(len(y)+len(q)); z[:len(y)] = y; z[int(len(y)*.88):int(len(y)*.88)+len(q)] += q*v*2; return z
def aire(d, v=.4, a=300, b=5200, pico=.7):
    t = T(d); x = ruido(d); u = t/d; en = np.where(u < pico, (u/pico)**2, ((1-u)/(1-pico))**1.4); lo = sosfilt(butter(2, a*3/(SR/2), 'low', output='sos'), x); hi = banda(x, a*2, b); return (lo*(1-en)+hi*en)*en*v
def pop(n=74, v=.4): t = T(.13); return np.sin(2*np.pi*(f(n)*t+90*t*t*6))*np.exp(-t*32)*v+banda(ruido(.13), 1500, 7000)*np.exp(-t*110)*v*.7
def campana(n, d=3.2, v=.2): t = T(d); return sum(a*np.sin(2*np.pi*f(n)*r*t)*np.exp(-t*k) for r, a, k in ((.5, .5, 1.1), (1, 1, 1.4), (1.19, .5, 1.9), (1.5, .35, 2.4), (2, .55, 2.6), (2.67, .2, 4), (3.01, .16, 5)))*v
def bocina(): t = T(.16); y = sum(np.sign(np.sin(2*np.pi*h*t)) for h in (392, 494)); return bajo(y, 2200)*np.minimum(1, np.minimum(t/.01, (.16-t)/.03))*.10

# ═══ MÚSICA: 120 pulsos por minuto. Un compás son 2 s y cada monumento cae en el primer pulso ═══
B = .5
for k, n in enumerate((40, 47, 41, 48)): pon(mus, cuerda(n, .5, .35), k*.25, .55, -.2+.13*k, .15)   # la torre se tambalea
for k in range(4): pon(mus, roce(.03, 2500, 9000, .3), .125+.25*k, .7, .3)
for k, (t, n) in enumerate(((2.2, 52), (2.62, 55), (3.04, 58), (3.44, 61))): pon(mus, cuerda(n-12, .5, .4), t, .6, 0, .2); pon(mus, lamina(n+12, .4), t, .3, .3*(-1)**k, .3)
pon(mus, cuerda(33, 1.4, .3), 4.45, .95, 0, .25); pon(mus, cuerda(34, 1.4, .3), 4.47, .5, 0, .2)
for t, n in ((6.5, 74), (6.75, 79), (7.0, 83), (7.25, 86), (7.5, 81), (7.75, 86), (8.0, 90)): pon(mus, lamina(n, 1.1, .4), t, .42, (n-80)/14, .5)   # sale la cinta
pon(mus, colchon((55, 62, 67), 2.9, 700), 6.5, .5, 0, .3)
for k in range(8): pon(mus, roce(.04, 4000, 12000, .22), 8+k*.125, .3+.09*k, .3*(-1)**k)
AC = [(9, (43, 55, 59, 62, 66)), (11, (42, 54, 57, 62, 66)), (13, (40, 52, 55, 59, 66)), (15, (36, 55, 59, 60, 64)), (17, (45, 57, 60, 64, 67)), (19, (38, 54, 57, 60, 66))]   # Sol, Re/Fa#, mi menor, Do, la menor, Re
MEL = [(74, 0, 79, 0, 83, 81, 0, 79), (81, 0, 78, 0, 81, 74, 0, 78), (79, 0, 83, 0, 88, 86, 0, 83), (84, 0, 83, 0, 79, 76, 0, 79), (81, 0, 84, 0, 88, 86, 0, 84), (83, 0, 81, 0, 78, 0, 81, 86)]
for b, ((t0, ac), me) in enumerate(zip(AC, MEL)):
    ini = .5 if b == 0 else 0   # el primer compás entra con el corte
    for k in range(8):
        t = t0+k*.25
        if t < 9.24 and b == 0: continue
        if me[k]: pon(mus, lamina(me[k], 1., .6), t, .50, .25*math.sin(k*1.3), .38); pon(mus, lamina(me[k]-12, .8, .3), t, .18, -.3, .2)
        if k in (0, 3, 6): pon(mus, cuerda(ac[0], .6, .25), t, .85 if k == 0 else .62, 0, .04)
        if k % 2 == 1: [pon(mus, cuerda(n, .35, .55, .990), t+.006*j, .20, -.45+.3*j, .15) for j, n in enumerate(ac[1:])]
        pon(mus, roce(.055 if k % 2 else .035, 4200, 12500, .30), t, .62 if k % 2 else .40, .35); pon(mus, roce(.03, 5000, 13000, .2), t+.125, .3, .35)
        if k in (0, 4) or (k == 7 and b % 2): pon(mus, bombo(), t, .62 if k != 7 else .36)
        if k in (2, 6): pon(mus, palma(), t, .80, -.08, .22)
    pon(mus, colchon(ac[1:], 2.25, 1000), t0+ini, .42, 0, .25)
# la noche: se quedan la cuerda, las láminas y un roce suave
for t0, ac, me in ((21, (43, 55, 59, 62, 69), ((0, 83), (.75, 81), (1.0, 79), (1.75, 74))), (23, (36, 52, 55, 59, 64), ((0, 79), (.75, 76), (1.0, 78), (1.5, 79)))):
    pon(mus, colchon(ac[1:], 2.5, 900), t0-.45, .62, 0, .5); pon(mus, cuerda(ac[0], 1.6, .2), t0, .8, 0, .1); pon(mus, cuerda(ac[0]+7, 1.2, .2), t0+1, .5, 0, .1)
    for d, n in me: pon(mus, lamina(n, 1.5, .25), t0+d, .46, .2, .75)
    for k in range(4): pon(mus, roce(.09, 3500, 9000, .2), t0+.25+k*.5, .45, .3, .1); 
    for k in range(2): pon(mus, bombo(), t0+k, .34)
for t, n in ((25.0, 74), (25.25, 78), (25.5, 81), (25.75, 84), (26.0, 86)): pon(mus, lamina(n, .9, .4), t, .36, .2, .5)
pon(mus, colchon((54, 57, 60, 62), 1.5, 900), 24.9, .5, 0, .3); pon(mus, cuerda(38, 1.4, .2), 25, .7, 0, .1)
CI = 26.27   # el libro se cierra
for j, n in enumerate((43, 55, 62, 67, 71, 74)): pon(mus, cuerda(n, 2.8, .45, .9985), CI+.012*j, .62 if j == 0 else .34, -.4+.16*j, .4)
pon(mus, colchon((55, 59, 62, 67), 3.0, 1000), CI, .55, 0, .5)
for t, n in ((0, 79), (.23, 83), (.48, 86), (.98, 91)): pon(mus, lamina(n, 1.8, .35), CI+t, .48, .15, .8)

# ═══ EFECTOS ═══
V = np.load(f'{AQUI}/tmp/fisica.npz'); go = V['golpes']; import_g = [.055]*200
for t in (.12, .42, .62, .80): pon(efe, arruga(.16, 14, 900, 6000, .5), t, .5+t*.4, .3*math.sin(t*9))
pon(efe, aire(.75, .55, 260, 4200, .8), .78, .8, 0, .1)
for t, s, k in go: pon(efe, hoja_cae(.35+.65*s, 1.7 if k in (0, 7, 15, 22) else 1.25 if k in (4, 11, 19) else R.uniform(.7, 1.05)), t, .62, float(R.uniform(-.7, .7)), .10)
pon(efe, hoja_cae(1.6, 3.0), 1.40, .95, 0, .25); pon(efe, arruga(1.25, 190, 700, 7500, .55), 1.28, .7, 0, .1)
for t, n, p in ((2.2, 70, -.3), (2.62, 73, .3), (3.04, 76, -.3), (3.44, 79, .3)): pon(efe, aire(.22, .3, 500, 5000, .8), t-.2, .5, p); pon(efe, pop(n, .5), t, .55, p, .15); pon(efe, hoja_cae(.8, 1.2), t, .55, p, .1)
pon(efe, aire(.34, .4, 200, 3000, .85), 4.13, .8); pon(efe, hoja_cae(1.5, 2.8), 4.45, .95, 0, .3); pon(efe, arruga(.4, 40, 700, 5000, .4), 4.6, .5)
pon(efe, aire(.5, .4, 400, 6000, .5), 6.12, .6, 0, .1); pon(efe, pop(66, .5), 6.42, .6, 0, .2); pon(efe, arruga(.3, 30, 900, 6000, .4), 6.38, .5)
pon(efe, aire(1.2, .30, 700, 7500, .5), 6.6, .55, -.2, .2); pon(efe, hoja_cae(.9, 1.3), 7.02, .7, 0, .15)
pon(efe, pop(81, .5), 8.2, .7, 0, .3); pon(efe, hoja_cae(.5, .8), 8.2, .7); pon(efe, aire(.85, .85, 260, 8000, .86), 8.5, .9, 0, .15); pon(efe, arruga(.75, 120, 900, 8500, .5), 8.55, .8)
pon(efe, hoja_cae(1.0, 2.0), 9.3, .8, 0, .2)
for k in range(4): pon(efe, pop(70+3*k, .3), 9.9+.07*k, .4, -.3+.2*k, .1)
# los monumentos se levantan
for t, d, tam, p in ((9.95, .5, 1.6, .35), (10.4, .4, 1., .3), (10.8, .55, 1.8, 0), (11.35, .35, 1.1, 0), (13.05, .45, 1.2, -.35), (13.5, .3, .9, -.3), (14.75, .5, 1.6, .35), (15.2, .6, 1.2, .3), (16.7, .5, 1.7, -.35), (16.95, .6, 2.0, -.3)): pon(efe, pliegue(d, True, .5, tam), t, .95, p, .15)
for k in range(18): pon(efe, roce(.02, 2000, 9000, .5)+lamina(72+k, .02, 1)[:int(.02*SR)]*.2, 15.35+.026*k, .55, .3, .2)   # los gajos de la cúpula
r2 = np.random.default_rng(5)
for t in np.sort(r2.uniform(9.9, 18.3, 34)): pon(efe, pliegue(.22, True, .16, .8), t, .7, float(r2.uniform(-.9, .9)), .05)
pon(efe, campana(67, 3, .16), 15.5, .5, .3, .5); pon(efe, campana(64, 3, .16), 16.0, .38, .3, .5)
t = T(1.9); mo = bajo(ruido(1.9), 240)*(.6+.4*np.sin(2*np.pi*23*t))*np.exp(-((t-1.0)/.42)**2)*1.1; pon(efe, mo, 11.8, .5, .45); pon(efe, bocina(), 12.0, .8, .25, .3); pon(efe, bocina(), 12.2, .8, .3, .3)
for k in range(44):   # pasos: van a corcheas, como la música
    pon(efe, hoja_cae(.32, .6), 9.5+k*.25, .30, .12*(-1)**k)
for k in range(5): pon(efe, lamina(88+2*k, .7, .2), 18.9+.12*k, .26, -.4+.2*k, .6); pon(efe, pop(76+k, .2), 18.6+.12*k, .3, -.4+.2*k)
for k in range(8): pon(efe, hoja_cae(.32, .6), 20.75+k*.5, .32, .05*(-1)**k)
gr = np.zeros(int(3.7*SR)); tt = T(3.7); gr = np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*31*tt) > .2)*(np.sin(2*np.pi*1.6*tt) > .1)*.010; pon(efe, gr, 20.5, .8, .6)   # grillos
pon(efe, pop(74, .5), 21.25, .7, .1, .2); pon(efe, pop(62, .3), 23.85, .4)
r3 = np.random.default_rng(9)
for t in np.sort(r3.uniform(24.1, 25.0, 22)): pon(efe, pliegue(.2, False, .3, float(r3.uniform(.8, 1.6))), t, .7, float(r3.uniform(-.8, .8)), .1)
pon(efe, aire(1.1, .5, 220, 4200, .5), 24.0, .6); pon(efe, aire(.72, .7, 200, 3600, .82), 25.62, .85); pon(efe, hoja_cae(1.9, 3.6), CI, 1.0, 0, .35); pon(efe, arruga(.35, 24, 700, 5000, .3), CI+.03, .5)
pon(efe, pop(79, .3), 26.7, .45, -.1, .2); pon(efe, pop(83, .3), 26.8, .45, .1, .2)

# ═══ MEZCLA ═══
k = int(1.3*SR); ir = np.stack([bajo(R.standard_normal(k), 5200)*np.exp(-np.arange(k)/SR*5.2) for _ in range(2)], 1); ir /= np.sqrt((ir**2).sum(0)); sala = np.stack([fftconvolve(eco[:, c], ir[:, c])[:len(eco)] for c in range(2)], 1)*.55
fin = np.ones(len(mus)); a = int((DUR-.45)*SR); fin[a:N] = np.linspace(1, 0, N-a)**1.5; fin[N:] = 0
def cierra(x): x = x*fin[:, None]; x = x[:N]; return x
def limita(x, techo=.74):
    """Limitador con anticipación: baja la ganancia antes del pico, no lo recorta."""
    x = np.stack([bajo(x[:, c], 15500, 4) for c in range(2)], 1); p = np.abs(resample_poly(x, 4, 1, axis=0)).max(1); p = p[:len(p)//4*4].reshape(-1, 4).max(1); m = int(.004*SR)   # picos reales, entre muestras
    g = np.minimum(1, techo/np.maximum(maximum_filter1d(p, 2*m+1), 1e-6)); ven = np.hanning(2*m+1); ven /= ven.sum(); g = np.convolve(np.pad(g, (m, m), 'edge'), ven, 'valid'); re = lfilter([1-.9996], [1, -.9996], 1-g); return x*np.minimum(g, 1-re*.6)[:, None]
def voz(t):
    """Cuánto baja la música para dejar sitio a la voz (0 a 1)."""
    y = np.zeros(len(t))
    for v in G['voz']: y = np.maximum(y, np.clip((t-(v['ini']-.18))/.18, 0, 1)*np.clip((v['fin']+.25-t)/.25, 0, 1))
    return y
tt = np.arange(len(mus))/SR; hueco = 1-.58*voz(tt); hueco_e = 1-.32*voz(tt); MU, EF = 1.0, 1.05; gan = 1.06
os.makedirs(f'{AQUI}/tmp', exist_ok=True)
sf.write(f'{AQUI}/tmp/mezcla.wav', limita(cierra((mus*MU+efe*EF+sala)*gan)), SR); sf.write(f'{AQUI}/tmp/mezcla_voz.wav', limita(cierra((mus*MU*hueco[:, None]+efe*EF*hueco_e[:, None]+sala*hueco[:, None])*gan)), SR)
eco_e = 0; sf.write(f'{AQUI}/tmp/efectos.wav', limita(cierra(efe*EF*1.45)), SR); sf.write(f'{AQUI}/tmp/musica.wav', limita(cierra(mus*MU*gan)), SR)
x = cierra((mus+efe+sala)*gan); print('pico antes del limitador', np.abs(x).max().round(2)); print('RMS por segundo (dB):', [int(20*np.log10(np.sqrt((x[i*SR:(i+1)*SR]**2).mean())+1e-9)) for i in range(int(DUR))])
