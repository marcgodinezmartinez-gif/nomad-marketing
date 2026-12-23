from escena import *
M=Mezcla(FIN,[f'{AQ}/baja']); M.rotulador(A,A2,{k:v for k,v in B.items() if k!='r2'},B1,B2,D,E)
M.pon(386,4.12,.16); M.pon(2380,3.92,.26); M.pon(1530,5.98,.34); M.pon(2380,7.33,.22)
for i in range(6): M.pon(386,10.16+i*.1,.05+.02*(i%3))                     # el templo, a trozos
M.pon(2380,10.92,.24); M.pon(1530,11.16,.16); M.pon(386,11.45,.12)
for i in range(20): M.pon(M.trozo(3194,.05,i*.07),12.0+i*.075,.09)         # la línea de puntos
for i in range(15): M.pon(M.trozo(386,.09),14.2+i*.055,.10+.03*(i%4))      # y otra vez entero
M.pon(2380,16.07,.26); M.pon(386,16.3,.14); M.pon(1530,17.93,.34); M.pon(1530,22.08,.34); M.pon(386,24.48,.28)
M.guarda(f'{AQ}/mezcla.wav')
