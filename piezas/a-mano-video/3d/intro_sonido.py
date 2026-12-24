"""El sonido de la intro: dos notas de caja de música y la tapa que se abre. Sale mezcla-intro.wav."""
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(AQ,'..'))
import numpy as np
from comun import Mezcla
M=Mezcla(1.6,[f'{AQ}/baja/s']); SR=M.SR
def nota(f,d=1.1):
    t=np.arange(int(d*SR))/SR; y=sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*c) for k,a,c in ((1,1,4.2),(2,.38,7),(3.98,.20,13),(6.1,.07,22))); y[:int(.003*SR)]*=np.linspace(0,1,int(.003*SR)); return (y/np.abs(y).max()).astype(np.float32)
for f,a,g in ((587.33,.03,.17),(880.0,.23,.19),(1174.66,.23,.06)): M.pon(nota(f),a,g)
[M.pon(2358,.02+i*.06,.05) for i in range(5)]; M.pon(1103,.70,.30); M.pon(1489,.76,.24)
M.guarda(f'{AQ}/mezcla-intro.wav')
