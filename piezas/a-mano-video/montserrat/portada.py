# La portada, a 2160×3840:  $B portada.py foto   (Blender, 5 min)   y después   $PY portada.py   -> salida/parada-montserrat-portada.jpg
import sys, os, json
AQ = os.path.dirname(os.path.abspath(__file__)); F = AQ + '/baja/portada.png'
if sys.argv[1:] == ['foto']:
    import anima, mesa; e = anima.estado(anima.T['barro'] + 1.5); e['vista'] = dict(mesa.VISTAS['cerca'], d=8.6, mira=(.15, -.1, .75)); mesa.monta(e); mesa.rinde(F, 3840, 12)
else:
    import numpy as np, cv2, compone as c
    c.W, c.H = 2160, 3840; o = cv2.imread(F)[..., ::-1].astype(np.float32) / 255; m = o.mean(-1, keepdims=True); o = np.clip(m + (o - m) * 1.20, 0, 1); o = 255 * (o + .10 * (o - .5) * (4 * o * (1 - o)) + .035 * 4 * o * (1 - o)); o += cv2.GaussianBlur(np.random.RandomState(1).normal(0, 1, o.shape[:2]).astype(np.float32), (0, 0), 1.1)[..., None] * 3.5
    for i, x in enumerate(('Montserrat es un montón', 'de piedras de río')): c.pega(o, c.tira(x, 216), 1080 + (18 if i else -18), 800 + i * 306)
    cv2.imwrite(AQ + '/../../../salida/parada-montserrat-portada.jpg', np.clip(o, 0, 255).astype(np.uint8)[..., ::-1], [1, 92])
