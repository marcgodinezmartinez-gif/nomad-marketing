import wave, numpy as np, subprocess, os
A=os.path.dirname(os.path.abspath(__file__)); FPS=30; SR=48000
# (toma, personaje, comienzo, velocidad, subtítulos: [(texto, desde qué parte de la frase)])
V=[('a1','grito',0,1.0,[('¡Que abren en\ncinco minutos!',0)]),
   ('b1','gioconda',1.62,1.10,[('Tú llevas gritando\ndesde 1893.',0)]),
   ('c1','perla',4.52,1.0,[('¿Y yo qué hago?',0)]),
   ('b2','gioconda',6.18,1.0,[('Tú, a mirar hacia atrás.',0),('Como siempre.',.64)]),
   ('d1','venus',8.30,1.0,[('Yo os echaría\nuna mano…',0)]),
   ('e2','novia',11.45,1.0,[('Perdonad.',0),('Que es mi boda, y aquí\nno me mira nadie.',.27)]),
   ('b3','gioconda',15.20,1.0,[('Normal.',0),('Estáis enfrente de mí.',.36)]),
   ('a2','grito',17.10,1.0,[('¡Que uno\nse ha girado!',0)]),
   ('f4','novia',20.86,1.0,[('¡Por fin!',0)]),('f1','coro',20.90,1.0,[]),('f2','coro',20.94,1.0,[]),('f3','coro',20.83,1.0,[]),
   ('b4c','gioconda',22.42,1.0,[('Claro. Ese lleva\nla guía de Nomad.',0)])]
FIN=26.4
# (desde, hasta, plano)
P=[(0,1.55,'rejilla'),(1.55,4.45,'gioconda'),(4.45,6.12,'perla'),(6.12,7.42,'gioconda'),(7.42,8.22,'perla'),(8.22,10.2,'venus'),(10.2,11.4,'rejilla'),(11.4,15.1,'novia'),(15.1,17.0,'gioconda'),(17.0,18.45,'grito'),(18.45,21.3,'sala'),(21.3,22.3,'novia'),(22.3,24.5,'gioconda'),(24.5,FIN,'fin')]
_c={}
def toma(k,vel=1.0):
    if (k,vel) in _c: return _c[k,vel]
    w=wave.open(f'{A}/voz/{k}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; sr=w.getframerate(); n=sr//50; e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same')); v=np.where(e>.012)[0]; x=x[max(0,v[0]-int(.02*sr)):v[-1]+int(.06*sr)]
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',f'atempo={vel},aresample={SR}','-f','f32le','-'],input=x.tobytes(),capture_output=True,check=True); y=np.frombuffer(r.stdout,np.float32).copy(); q=int(.008*SR); y[:q]*=np.linspace(0,1,q); y[-q*3:]*=np.linspace(1,0,q*3); a=np.abs(y)>.03; y*=.16/np.sqrt((y[a]**2).mean()); _c[k,vel]=y; return y
def bocas():
    N=round(FIN*FPS); B={}
    for k,p,t,v,_ in V:
        y=toma(k,v); n=SR//FPS; e=np.array([np.sqrt((y[max(0,i*n-n//2):i*n+n]**2).mean()) for i in range(len(y)//n)]); e=np.clip((e/np.percentile(e,92)),0,1.15)**.85; e[e<.12]=0; i0=round(t*FPS); b=B.setdefault(p,np.zeros(N+60)); b[i0:i0+len(e)]=np.maximum(b[i0:i0+len(e)],e)
    B['grito'][:4]=np.maximum(B['grito'][:4],.75)
    for b in B.values():
        for i in range(1,len(b)): b[i]=max(b[i],b[i-1]*.55)
        b[:]=np.convolve(b,[.2,.6,.2],'same')
    return B
if __name__=='__main__':
    for k,p,t,v,_ in V: print(k,p,t,'a',round(t+len(toma(k,v))/SR,2))
