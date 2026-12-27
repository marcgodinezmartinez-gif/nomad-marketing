"""Música y efectos por código, con los instrumentos del vídeo 01, y la voz de Kore. 120 pulsos por minuto: los cortes caen en el pulso.
Escribe tmp/mezcla.wav."""
import os, json, sys; AQ = os.path.dirname(os.path.abspath(__file__)); f1 = f'{AQ}/../video-01/sonido.py'; src = open(f1).read(); os.environ['GUION'] = '../video-02/guion.json'
exec(compile(src[:src.index('# ═══ MÚSICA')].replace('os.path.abspath(__file__)', repr(os.path.abspath(f1))), f1, 'exec'))
# Sol mayor: Sol, Re/Fa#, mi menor, Do… un compás son 2 s. Empieza a contratiempo para que el corte del segundo 2,5 caiga en un compás
AC = [(-1.5, (43, 55, 59, 62, 66)), (.5, (38, 54, 57, 62, 66)), (2.5, (43, 55, 59, 62, 67)), (4.5, (36, 55, 59, 60, 64)), (6.5, (43, 55, 59, 62, 66)), (8.5, (40, 52, 55, 59, 66)), (10.5, (36, 55, 59, 60, 64))]
ME = [(0, 0, 0, 0, 0, 0, 74, 78), (81, 0, 78, 0, 74, 0, 76, 78), (79, 0, 83, 0, 86, 83, 0, 79), (84, 0, 83, 0, 79, 76, 0, 78), (79, 0, 83, 0, 88, 86, 0, 83), (79, 0, 76, 0, 83, 81, 0, 79), (76, 0, 79, 0, 84, 83, 0, 78)]
for b, ((t0, ac), me) in enumerate(zip(AC, ME)):
    for k in range(8):
        t = t0+k*.25
        if t < 0: continue
        if me[k]: pon(mus, lamina(me[k], 1., .6), t, .46, .25*math.sin(k*1.3), .38); pon(mus, lamina(me[k]-12, .8, .3), t, .16, -.3, .2)
        if k in (0, 3, 6): pon(mus, cuerda(ac[0], .6, .25), t, .85 if k == 0 else .62, 0, .04)
        if k % 2 == 1: [pon(mus, cuerda(n, .35, .55, .990), t+.006*j, .20, -.45+.3*j, .15) for j, n in enumerate(ac[1:])]
        pon(mus, roce(.055 if k % 2 else .035, 4200, 12500, .30), t, .60 if k % 2 else .38, .35); pon(mus, roce(.03, 5000, 13000, .2), t+.125, .28, .35)
        if b and (k in (0, 4) or (k == 7 and b % 2)): pon(mus, bombo(), t, .60 if k != 7 else .34)
        if b and k in (2, 6): pon(mus, palma(), t, .72, -.08, .22)
    pon(mus, colchon(ac[1:], 2.25, 1000), max(0, t0), .40, 0, .25)
CI = 12.5
for j, n in enumerate((43, 55, 62, 67, 71, 74)): pon(mus, cuerda(n, 2.4, .45, .9985), CI+.012*j, .60 if j == 0 else .32, -.4+.16*j, .4)
pon(mus, colchon((55, 59, 62, 67), 2.2, 1000), CI, .5, 0, .5)
for t, n in ((0, 79), (.25, 83), (.5, 86), (1., 91)): pon(mus, lamina(n, 1.6, .35), CI+t, .44, .15, .8)
# ── efectos ──
rueda = lambda d: bajo(ruido(d), 900)*(.5+.5*np.abs(np.sin(2*np.pi*9*T(d))))*np.minimum(1, np.minimum(T(d)/.1, (d-T(d))/.2))*.16
C1, C2 = G['cortes']; ESC, PUL, TOCA, PLAN, VIE = G['pantalla']
pon(efe, rueda(.9), 0, .8, -.4); pon(efe, hoja_cae(.45, .7), .55, .6, -.2); pon(efe, hoja_cae(.35, .6), .95, .5, -.2); pon(efe, hoja_cae(.5, .9), 1.0, .5, -.3, .1)
pon(efe, pop(76, .3), 1.12, .5, .3, .1); pon(efe, aire(.35, .22, 600, 6000), 1.65, .5, .4)
pon(efe, aire(.42, .55, 300, 5200, .8), C1-.08, .8, 0, .1); pon(efe, hoja_cae(.8, 1.3), C1+.34, .7)
for k, t in enumerate((ESC, ESC+.13)): pon(efe, pop(84+2*k, .16), t, .5, .1)
pon(efe, pop(79, .3), PUL, .6, 0, .3); pon(efe, pop(70, .4), TOCA, .7, -.1, .1); pon(efe, aire(.34, .30, 700, 7500), PLAN-.02, .6); pon(efe, aire(.30, .30, 900, 8000), VIE-.02, .6, .2); pon(efe, pop(81, .3), VIE, .5, .1, .2)
pon(efe, aire(.42, .75, 240, 5600, .82), C2-.28, .9, .3, .1); pon(efe, hoja_cae(1.1, 2.0), C2+.10, .8, 0, .2)
pon(efe, rueda(9.4-C2), C2, .8, -.3)
for k in range(5): pon(efe, hoja_cae(.34, .6), 9.0-k/(2*.93), .55, .05*(-1)**k)
pon(efe, hoja_cae(.6, .9), 9.38, .55, -.3, .1)
for t, n in ((6.72, 72), (6.82, 76), (9.0, 74), (9.78, 78), (10.98, 81)): pon(efe, hoja_cae(.5, .8), t+.06, .5); pon(efe, pop(n, .28), t+.05, .5, 0, .15)
pon(efe, pop(83, .5), 10.07, .7, .2, .25); pon(efe, aire(.48, .5, 400, 7000, .6), 10.98, .7, .3, .2); pon(efe, hoja_cae(.7, 1.0), 11.46, .7, .3, .2); pon(efe, campana(79, 2.0, .10), 11.5, .6, .3, .5)
# ── mezcla ──
k = int(1.3*SR); ir = np.stack([bajo(R.standard_normal(k), 5200)*np.exp(-np.arange(k)/SR*5.2) for _ in range(2)], 1); ir /= np.sqrt((ir**2).sum(0)); sala = np.stack([fftconvolve(eco[:, c], ir[:, c])[:len(eco)] for c in range(2)], 1)*.55
vo = np.zeros(len(mus)); hueco = np.zeros(len(mus)); tt = np.arange(len(mus))/SR
for v in G['voz']:
    x, sr = sf.read(f"{AQ}/voz/{v['id']}.wav"); x = x if x.ndim == 1 else x.mean(1); x = resample_poly(x, SR, sr); e = np.abs(x) > .012*np.abs(x).max(); a = max(0, int(np.argmax(e))-int(.02*SR)); z = len(x)-int(np.argmax(e[::-1]))+int(.10*SR); x = x[a:z]; x = sosfilt(butter(2, 85/(SR/2), 'high', output='sos'), x); x /= np.sqrt((x[np.abs(x) > .05*np.abs(x).max()]**2).mean()); x *= .115; x[:240] *= np.linspace(0, 1, 240); x[-1200:] *= np.linspace(1, 0, 1200)
    i = int(v['ini']*SR); vo[i:i+len(x)] += x; f_ = v['ini']+len(x)/SR; print(v['id'], v['ini'], '->', round(f_, 2)); hueco = np.maximum(hueco, np.clip((tt-(v['ini']-.18))/.18, 0, 1)*np.clip((f_+.25-tt)/.25, 0, 1))
def comprime(x, um=.16, r=3.): e = np.sqrt(np.maximum(1e-9, lfilter([1-.9992], [1, -.9992], x**2))); return x*np.minimum(1, (np.maximum(e, 1e-5)/um)**(1/r-1))
vo = comprime(vo)*1.5
y = mus*(1-.60*hueco[:, None])*.62+efe*(1-.35*hueco[:, None])*.75+sala*(1-.60*hueco[:, None])*.62+vo[:, None]; y = y[:N]; a = int((DUR-.35)*SR); y[a:] *= (np.linspace(1, 0, N-a)**1.5)[:, None]
p = np.abs(resample_poly(y, 4, 1, axis=0)).max(1); p = p[:len(p)//4*4].reshape(-1, 4).max(1); m = int(.004*SR); g = np.minimum(1, .80/np.maximum(maximum_filter1d(p, 2*m+1), 1e-6)); ven = np.hanning(2*m+1); ven /= ven.sum(); y = y*np.convolve(np.pad(g, (m, m), 'edge'), ven, 'valid')[:, None]
os.makedirs(AQ+'/tmp', exist_ok=True); sf.write(AQ+'/tmp/mezcla.wav', y, SR); q = hueco[:N] > .9; print('voz sobre lo demás, dB:', round(20*np.log10(np.sqrt((vo[:N][q]**2).mean())/np.sqrt(((y-vo[:N, None])[q]**2).mean())), 1), 'pico', np.abs(y).max().round(2))
