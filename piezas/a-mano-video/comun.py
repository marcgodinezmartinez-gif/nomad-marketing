"""Lo que comparten los vídeos a mano: el tiempo a saltos, la cámara, el paso de hoja, la mezcla y el render."""
import sys, subprocess
from taller import *
import taller
FPS=30; RGB=lambda f: cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2RGB); AMANO=os.path.dirname(os.path.abspath(taller.__file__))
_t=lambda t,n=15: math.floor(t*n+1e-6)/n                       # lo dibujado va a 15 por segundo
def pr(t,a,b): return min(1.,max(0.,(_t(t)-a)/(b-a)))
def paso(t,a,b,n=12): u=min(1.,max(0.,(math.floor(t*n+1e-6)/n-a)/(b-a))); return 1-(1-u)**3   # las piezas, a saltos
def tiembla(t,sem,a): r=np.random.RandomState(int(math.floor(t*12+1e-6))*31+sem); return r.normal(0,a)
def camara(P,t):
    """P: (segundo, x, y, aumento, giro). Se mueve suave entre una y otra."""
    if t<=P[0][0]: return P[0][1:]
    for i in range(len(P)-1):
        if P[i][0]<=t<P[i+1][0]: u=float(suave((t-P[i][0])/(P[i+1][0]-P[i][0]))); a,b=P[i][1:],P[i+1][1:]; z=math.exp(math.log(a[2])*(1-u)+math.log(b[2])*u); v=u if abs(a[2]-b[2])<1e-6 else (1/z-1/a[2])/(1/b[2]-1/a[2]); return a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v,z,a[3]+(b[3]-a[3])*u
    return P[-1][1:]
def mesa(P,t,giro=0,pulso=1.5): c=camara(P,t); a=pulso/c[2]**.5; return Mesa(c[0]+a*(math.sin(t*1.9)+.6*math.sin(t*3.1+1)),c[1]+a*(math.sin(t*1.4+2)+.6*math.sin(t*2.7)),c[2],c[3]+.12*math.sin(t*1.1)+giro)
def escribe(M,L,t):
    """L: nombre -> (tinta, empieza, acaba[, se va])."""
    q=int(t*7.5)
    for v in L.values():
        if t>=v[1]-.001 and (len(v)<4 or t<v[3]): M.tinta(v[0],pr(t,v[1],v[2]),q)
def pasa(M0,M1,u,t,sem):
    """Una hoja nueva entra a saltos por encima de la anterior."""
    x=W*(1-u)*1.06; y=(1-u)*90; g=(1-u)*4.5+tiembla(t,sem,.25); G=cv2.getRotationMatrix2D((W/2,H/2),-g,1); G[:,2]+=(x,y); a=cv2.warpAffine(np.ones((H,W),np.float32),G,(W,H)); s=cv2.GaussianBlur(cv2.resize(a,(W//4,H//4)),(0,0),9); s=cv2.resize(s,(W,H)); M0.o=M0.o*(1-.45*s*(1-a))[...,None]; n=cv2.warpAffine(M1.o,G,(W,H),borderMode=cv2.BORDER_REFLECT); M0.o=M0.o*(1-a[...,None])+n*a[...,None]; return M0
def cae(M,p,t,a,x,y,g=0,sem=1,desde=(0,-60),dg=9,d=.2):
    """Una pieza que alguien deja caer en la mesa."""
    if t<a: return
    u=paso(t,a,a+d); M.pieza(p,x+(1-u)*desde[0],y+(1-u)*desde[1],g+(1-u)*dg+(tiembla(t,sem,.4) if u<1 else 0),alza=1-u,esc=1+.10*(1-u))
def etiqueta(w,h,sem=8,tono=(252,250,244)): S=2; a=np.zeros((h*S,w*S,4),np.float32); a[...,:3]=np.array(tono)+ruido(h*S,w*S,1.5,sem)[...,None]*1.6; a[3:-3,3:-3,3]=255; return Pieza(np.clip(a,0,255),w,6,5)
def pegatina(w=250):
    IC=cv2.cvtColor(cv2.imread(R+'banco/marca/icono-app.png',cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA); q=IC.shape[0]; b=int(q*.07); o=np.zeros((q+2*b,q+2*b,4),np.uint8); im=Image.new('L',(q+2*b,q+2*b)); ImageDraw.Draw(im).rounded_rectangle((0,0,q+2*b-1,q+2*b-1),int(q*.29),fill=255); o[...,:3]=(252,250,245); o[...,3]=np.asarray(im); mk=Image.new('L',(q,q)); ImageDraw.Draw(mk).rounded_rectangle((0,0,q-1,q-1),int(q*.225),fill=255); a=(np.asarray(mk).astype(float)/255*IC[...,3]/255)[...,None]; o[b:b+q,b:b+q,:3]=(o[b:b+q,b:b+q,:3]*(1-a)+IC[...,:3]*a).astype(np.uint8); return Pieza(o,w,8,6)
def render(cuadro,aqui):
    q=sys.argv[1]; d=sys.argv[2] if len(sys.argv)>2 else f'{aqui}/f'; os.makedirs(d,exist_ok=True); cv2.setNumThreads(1)
    for k in (range(round(float(q.split(':')[0])*FPS),round(float(q.split(':')[1])*FPS)) if ':' in q else [round(float(z)*FPS) for z in q.split(',')]): cv2.imwrite(f'{d}/{k:04d}.jpg',cv2.cvtColor(cuadro(k),cv2.COLOR_RGB2BGR),[1,95])
class Mezcla:
    """Los sonidos son grabaciones de Mixkit (`baja/<número>.mp3`)."""
    SR=48000
    def __init__(s,fin,dirs): s.N=int(fin*s.SR); s.x=np.zeros(s.N,np.float32); s.dirs=dirs; s.A={}; s.r=np.random.RandomState(2); s.n=0
    def lee(s,f): r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(s.SR),'-f','f32le','-'],capture_output=True,check=True); return np.frombuffer(r.stdout,np.float32).copy()
    def son(s,i):
        if i not in s.A: y=s.lee(next(f'{d}/{i}.mp3' for d in s.dirs if os.path.exists(f'{d}/{i}.mp3'))); v=np.where(np.abs(y)>.012*np.abs(y).max())[0]; y=y[v[0]:v[-1]]; s.A[i]=y/np.percentile(np.abs(y),99.5)
        return s.A[i]
    def pon(s,y,a,g):
        if isinstance(y,int): y=s.son(y)
        i=int(a*s.SR); y=y[max(0,-i):]; i=max(0,i); y=y[:max(0,s.N-i)]; s.x[i:i+len(y)]+=y*g
    def trozo(s,i,d,o=0): y=s.son(i); o=int(o*s.SR)%max(1,len(y)-int(.12*s.SR)); y=np.tile(y,3)[o:o+int(d*s.SR)].copy(); q=int(.012*s.SR); y[:q]*=np.linspace(0,1,q); y[-q*3:]*=np.linspace(1,0,q*3); return y
    def rotulador(s,*L,g=1.):
        for D in L:
            for v in D.values(): d=v[2]-v[1]; s.n+=1; f=(2368 if d>.55 else 2369) if s.n%2 else 3194; s.pon(s.trozo(f,d,s.r.uniform(0,1.2)),v[1],(.17 if f!=3194 else .10)*g)
    def voz(s,f,ini,fin,a,g): y=s.lee(f)[int(ini*s.SR):int(fin*s.SR)]; q=int(.02*s.SR); y[:q]*=np.linspace(0,1,q); y[-q:]*=np.linspace(1,0,q); s.pon(y/np.percentile(np.abs(y),99.5),a,g)
    def guarda(s,f):
        import soundfile as sf
        r=np.random.RandomState(5).normal(0,1,s.N); F=np.fft.rfft(r); fr=np.fft.rfftfreq(s.N,1/s.SR); r=np.fft.irfft(F/(1+(fr/300)**1.2),s.N); x=s.x+(r/np.abs(r).max()*.006).astype(np.float32); x=np.tanh(x*1.3)/1.3; sf.write(f,x/np.abs(x).max()*.8,s.SR)   # el aire del cuarto
