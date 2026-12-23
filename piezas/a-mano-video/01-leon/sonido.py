import numpy as np, soundfile as sf, subprocess, glob
import escena as E
SR=48000; N=int(E.FIN*SR); x=np.zeros(N,np.float32)
def carga(i): r=subprocess.run(['ffmpeg','-v','error','-i',f'{E.AQ}/baja/{i}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True); y=np.frombuffer(r.stdout,np.float32).copy(); v=np.where(np.abs(y)>.012*np.abs(y).max())[0]; y=y[v[0]:v[-1]]; return y/np.percentile(np.abs(y),99.5)
A={i:carga(i) for i in (3194,2369,2368,1530,2380,2385,2384,386,3102,1101,375)}
def pon(y,a,g): i=int(a*SR); y=y[max(0,-i):]; i=max(0,i); y=y[:N-i]; x[i:i+len(y)]+=y*g
def corta(i,d,o=0): y=A[i]; o=int(o*SR)%max(1,len(y)-int(.12*SR)); y=np.tile(y,3)[o:o+int(d*SR)].copy(); q=int(.012*SR); y[:q]*=np.linspace(0,1,q); y[-q*3:]*=np.linspace(1,0,q*3); return y
r=np.random.RandomState(2); n=0
for D,larga in ((E.A,1),(E.B,1),(E.D,1)):
    for k,(tin,a,b) in D.items():
        d=b-a; n+=1; fuente=(2368 if d>.55 else 2369) if n%2 else 3194; pon(corta(fuente,d,r.uniform(0,1.2)),a,(.17 if fuente!=3194 else .10)*(1.15 if k in('cara','c1','c2','c3','s') else 1))
pon(A[1530],6.10,.34); pon(A[2380],6.36,.26); pon(A[386],6.72,.16); pon(corta(3102,.22,.3),6.84,.13); pon(corta(3102,.2,1.1),6.97,.12)
pon(A[2384],11.34,.20); pon(A[386],11.78,.26); pon(A[2380],11.98,.18); pon(A[1530],13.48,.34); pon(A[386],15.24,.30)
c=A[375][int(6*SR):int(6*SR)+int(6.2*SR)].copy(); t=np.arange(len(c))/SR; c*=np.minimum(1,t/.05)*np.where(t<5.40,1,.18)*np.clip((6.2-t)/.3,0,1); pon(c,0,.085)
f=np.random.RandomState(5).normal(0,1,N); F=np.fft.rfft(f); fr=np.fft.rfftfreq(N,1/SR); f=np.fft.irfft(F/(1+(fr/300)**1.2),N); x+=(f/np.abs(f).max()*.006).astype(np.float32)   # el aire del cuarto
x=np.tanh(x*1.3)/1.3; sf.write(f'{E.AQ}/mezcla.wav',x/np.abs(x).max()*.8,SR)
