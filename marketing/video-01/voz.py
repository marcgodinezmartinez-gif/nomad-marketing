"""Encaja una toma de voz con la imagen: la corta por frases y pone cada una en su segundo.
  python voz.py toma.wav toma.json [salida.wav]
`toma.json` son las palabras con sus tiempos: [[palabra, ini, fin], ...] (las da cualquier transcriptor).
Las frases y sus segundos salen de `voz` en guion.json; los tiempos reales se escriben ahí al terminar."""
import json, os, re, subprocess, sys, unicodedata
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
AQUI = os.path.dirname(os.path.abspath(__file__)); SR = 48000
def pl(s): return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()))
def borde(e, i, paso, lim):
    """Desde el borde de una palabra, busca el punto más callado antes de la vecina."""
    a, b = sorted((i, lim)); a = max(0, a); b = min(len(e)-1, max(a+1, b)); return a+int(np.argmin(e[a:b+1]))
def ritmo(y, v):
    """Un poco más deprisa sin cambiar el tono (`vel` en la frase, 1.07 es un 7 %)."""
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={v}', '-f', 'f32le', '-'], input=y.astype(np.float32).tobytes(), capture_output=True, check=True); return np.frombuffer(r.stdout, np.float32).astype(float)
if __name__ == '__main__':
    x, sr = sf.read(sys.argv[1]); x = x if x.ndim == 1 else x.mean(1); w = json.load(open(sys.argv[2])); G = json.load(open(f"{AQUI}/{os.environ.get('GUION', 'guion.json')}")); n = sr//200; e = np.convolve(np.sqrt(np.convolve(x**2, np.ones(n)/n, 'same'))[::n], np.ones(5)/5, 'same')
    sal = np.zeros(int(G['fin']*SR)); k = 0
    for f in G['voz']:
        N = len(re.findall(r'\w+', f.get('dicho', f['texto']))); p = w[k:k+N]; ini, fin = p[0][1], p[-1][2]
        # el transcriptor adelanta el principio de las palabras: se busca el silencio también dentro de la siguiente, o se come la ese final
        dentro = lambda q: q[1]+.75*(q[2]-q[1]); a = borde(e, int((w[k-1][2] if k else max(0, ini-.30))*200), 1, int((dentro(p[0]) if k else ini)*200)); b = borde(e, int(fin*200), 1, int(min(fin+.45, dentro(w[k+N]) if k+N < len(w) else fin+.45)*200))
        y = x[a*n:b*n].copy()
        for i0, i1, db in f.get('realce', []):   # segundos de la toma: una ese floja que la música taparía
            m = np.zeros(len(y)); m[max(0, int(i0*sr)-a*n):int(i1*sr)-a*n] = 1; q = int(.012*sr); m = np.convolve(m, np.ones(q)/q, 'same'); y *= 10**(db*m/20)
        q = int(.012*sr); y[:q] *= np.linspace(0, 1, q); y[-q*3:] *= np.linspace(1, 0, q*3); y = resample_poly(y, SR, sr); v = f.get('vel', 1); y = ritmo(y, v) if v != 1 else y; i = int(f['ini']*SR)-int((ini-a/200)/v*SR); i = max(0, i); y = y[:len(sal)-i]; sal[i:i+len(y)] += y
        f['fin'] = round(f['ini']+(fin-ini)/v, 2); print(f"{f['ini']:6.2f} {f['fin']:6.2f}  {' '.join(z[0] for z in p)}"); k += N
    v = np.abs(sal) > .02; sal *= 10**(-18.5/20)/np.sqrt((sal[v]**2).mean())   # mismo nivel sea cual sea la toma
    sf.write(sys.argv[3] if len(sys.argv) > 3 else f'{AQUI}/tmp/voz.wav', sal, SR); json.dump(G, open(f"{AQUI}/{os.environ.get('GUION', 'guion.json')}", 'w'), ensure_ascii=False, indent=1)
    sig = [(a['texto'], round(b['ini']-a['fin'], 2)) for a, b in zip(G['voz'], G['voz'][1:])]; print('se pisan:', [s for s in sig if s[1] < .08])
