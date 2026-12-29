# La portada, a 2160×3840:  $B portada.py foto [alto]   (Blender, 5 min)   y después   GRANDE=1 $PY portada.py   -> salida/parada-valencia-portada.jpg
import sys, os
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); import camara as C
F = AQ + '/baja/portada.png'; Q = 4.60; ojo, mira = C.fuera(Q); ojo = [ojo[0] - .12, ojo[1] - .35, ojo[2] + .25]; mira = [.02, mira[1] + .92, .25]; C.fuera = lambda t: (ojo, mira)      # el grupo asomado al móvil, con sitio arriba para el título
if sys.argv[1:2] == ['foto']:
    import escena, mesa; a = int((sys.argv[2:] or [3840])[0]); escena.monta(Q); mesa.rinde(F, a, 12); escena.mascara(F[:-4] + '-m.png', a)
else:
    import numpy as np, cv2, compone as c
    L = [cv2.imread(f) for f in (F, F[:-4] + '-m.png')]; n = f'{round(Q * 1000):05d}'; c._m[n] = (cv2.resize(L[0][..., ::-1], (c.W, c.H), interpolation=cv2.INTER_CUBIC).astype(np.float32), np.clip(cv2.resize(L[1][..., 1], (c.W, c.H)).astype(np.float32) / 250, 0, 1))
    a, m = c._m[n]; o = c.grada(a); c.brillo = lambda t, u: np.ones_like(u) * 1.2; o = o + (c.cala(c.sala(C.MESA + Q)) - o) * m[..., None]; o += cv2.GaussianBlur(np.random.RandomState(1).normal(0, 1, o.shape[:2]).astype(np.float32), (0, 0), 1.1)[..., None] * 3.5
    c.K.W, c.K.H = c.W, c.H
    for i, x in enumerate(('La pared que promete', 'la vida eterna')): c.K.pega(o, c.K.tira(x, 232), 1080 + (22 if i else -22), 668 + i * 318)
    cv2.imwrite(AQ + '/../../../salida/parada-valencia-portada.jpg', np.clip(o, 0, 255).astype(np.uint8)[..., ::-1], [1, 92])
