from escena import *
M=Mezcla(FIN,[f'{AQ}/baja']); V=f'{AQ}/baja/audioguia-tramo-1.mp3'; M.rotulador(A,B,D,E)
for a in (.55,.78,1.01,1.24): M.pon(1430,a+.02,.10)                       # un disparo por cada cámara
M.pon(2380,3.2,.26); M.pon(1530,3.36,.24)
M.pon(1530,G0-.04,.40); M.pon(2380,G1-.05,.34)                            # el giro
M.pon(386,11.18,.24); M.pon(2380,12.58,.26); M.pon(1530,14.78,.34)
for a in (16.40,16.80): M.pon(2378,a,.34)                                 # las tijeras
M.pon(2380,17.9,.22); M.pon(386,18.2,.16); M.pon(1530,22.58,.34); M.pon(386,24.0,.28)
M.voz(V,1.0,6.56,TV,.50); M.voz(V,8.34,10.56,9.3,.50)                     # la audioguía de la app, tal cual suena
M.guarda(f'{AQ}/mezcla.wav')
