import numpy as np, wave
from guion import *
N=int(FIN*SR); x=np.zeros(N,np.float32); t=lambda d: np.arange(int(d*SR))/SR
def pon(y,a,g=1): i=int(a*SR); y=y[:N-i]; x[i:i+len(y)]+=y.astype(np.float32)*g
for k,p,a,v,_ in V:
    y=toma(k,v); g={'grito':1.12,'coro':.5}.get(p,1.0)
    pon(y,a,g)
    if p=='coro' or k=='f4':
        for q,(d,s) in enumerate([(.03,1.06),(.07,.93),(.10,1.13)]): z=np.interp(np.arange(0,len(y)-1,s),np.arange(len(y)),y); pon(z,a+d,.26)
r=np.random.RandomState(4)
def filtra(y,lo,hi): F=np.fft.rfft(y); f=np.fft.rfftfreq(len(y),1/SR); return np.fft.irfft(F*np.exp(-(np.maximum(lo-f,0)/lo*3)**2)*np.exp(-(np.maximum(f-hi,0)/hi*3)**2),len(y))
pon(filtra(r.normal(0,1,N),120,900)*.004,0)                                  # aire de sala
def nota(f,d,q): z=t(d); return (np.sin(2*np.pi*f*z)+.3*np.sin(4*np.pi*f*z))*np.exp(-z*q)*np.minimum(1,z/.004)
pon(nota(660,.35,11),11.34,.10); pon(nota(880,.45,9),11.43,.10)                # entra alguien en la llamada
for i in range(3):                                                             # el grillo del silencio
    z=t(.30); pon(np.sin(2*np.pi*4300*z)*(np.sin(2*np.pi*38*z)>.1)*np.sin(np.pi*z/.30),10.36+i*.36,.020)
pon(nota(1046,.5,9),18.66,.09); pon(nota(1568,.6,8),18.76,.08)                 # el aviso de la guía
z=t(.62); w=filtra(r.normal(0,1,len(z)),300,3800)*np.sin(np.pi*z/.62)**2; pon(w,20.17,.10)   # media vuelta
c=filtra(r.normal(0,1,int(1.6*SR)),400,3000); z=t(1.6); pon(c*np.minimum(1,z/.08)*np.exp(-np.maximum(z-.7,0)*4),20.85,.035)   # el jaleo
pon(filtra(r.normal(0,1,int(1.9*SR)),200,1400)*np.sin(np.pi*t(1.9)/1.9)*(1+.5*np.sin(2*np.pi*3*t(1.9))),18.45,.022)   # murmullo de la sala
z=t(.5); pon(nota(520,.22,14),24.46,.10); pon(nota(392,.35,11),24.60,.10)       # se cuelga
x=np.tanh(x*1.15)/1.15; x=x/np.abs(x).max()*.9; o=wave.open('mezcla.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32767).astype(np.int16).tobytes()); o.close()
