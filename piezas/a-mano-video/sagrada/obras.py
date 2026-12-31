# Las fotos, en orden. Lo leen compone.py y sonido.py (con exec: usa sus tiempos).   cuándo sube · foto · centro x · suelo · escala · lo que tarda
_n = en('v5', "There's") + .05; _p = (A26 + .02 - _n) / 5
OBRA = [(0, '1883', 540, 1590, 1.02, .3), (_n, '1892', 660, 1600, .62, .30), (_n + _p * 1.25, '1897', 560, 1580, 1.0, .28), (_n + _p * 2.5, '1908', 600, 1600, .86, .28), (_n + _p * 3.75, '1917', 470, 1590, .90, .28), (A26 + .02, '1929', 548, 1590, .86, .34), (A19 + .02, '2017', 560, 1610, 1.20, .36)]
FICHA = (262, 862)
AÑOS = {'1892': '1892', '1897': '1897', '1908': '1908', '1917': '1917'}      # mientras no contestan, el rótulo del año corre con las fotos
def año(t): i = max(k for k, q in enumerate(OBRA) if q[0] <= t + 1e-6); return AÑOS.get(OBRA[i][1], '1885')
TINTAS = {'1883': lambda: tinta('1883', (.0, .05, 1, 1), 18, 205, .9, 60, 1), '1892': lambda: tinta('1892', (.0, .0, 1, .94), 40, 176, 1.0, 120, 2), '1897': lambda: tinta('1897', (.0, .0, 1, .97), 10, 236, .9, 50, 3),
          '1908': lambda: tinta('1908', (.01, .0, .99, .95), 30, 205, .9, 70, 4), '1917': lambda: tinta('1917', (.01, .01, .99, .67), 12, 172, .62, 70, 5), '1929': lambda: tinta('1929', (.01, .0, .99, .955), 15, 176, .9, 100, 6), '2017': lambda: color('f-sagrada-estanque', (.0, .125, .845, .60), 100, 7)}
