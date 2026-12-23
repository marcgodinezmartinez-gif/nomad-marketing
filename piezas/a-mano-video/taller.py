"""El taller: papel, recortes, cinta y rotulador. La letra se escribe trazo a trazo siguiendo su esqueleto."""
import numpy as np, cv2, os, math
from PIL import Image, ImageDraw, ImageFont, features
from skimage.morphology import skeletonize
from scipy.ndimage import distance_transform_edt, gaussian_filter
AQ=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(AQ,'../../'); W,H=1080,1920
CAV=R+'banco/fuentes/caveat/Caveat_700Bold.ttf'; NEGRO,ROJO,BLANCO,MENTA=(24,22,22),(206,48,40),(252,251,247),(92,192,166)
def suave(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def ruido(h,w,s,sem): r=np.random.RandomState(sem); q=max(1,int(s/3)); g=gaussian_filter(r.normal(0,1,(h//q+3,w//q+3)),s/q); g/=g.std()+1e-9; return cv2.resize(g.astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
# ---------- el recorrido de la pluma
def recorre(sk,y0,x0):
    """Orden en que una mano pasaría por el esqueleto de una letra: sigue recto en los cruces y levanta lo menos posible."""
    ys,xs=np.nonzero(sk); P=set(zip(ys.tolist(),xs.tolist()))
    if not P: return []
    ve=lambda p:[(p[0]+a,p[1]+b) for a in(-1,0,1) for b in(-1,0,1) if (a or b) and (p[0]+a,p[1]+b) in P]
    pun=[p for p in P if len(ve(p))==1]; ini=min(pun or P,key=lambda p:p[1]*1.0+p[0]*.55); vis={ini}; cam=[(ini,0.)]; d=(0,1); cur=ini; pila=[ini]; T=0.
    while len(vis)<len(P):
        op=[q for q in ve(cur) if q not in vis]
        if op:
            q=max(op,key=lambda q:((q[0]-cur[0])*d[0]+(q[1]-cur[1])*d[1])/math.hypot(q[0]-cur[0],q[1]-cur[1])); s=math.hypot(q[0]-cur[0],q[1]-cur[1]); d=(d[0]*.72+(q[0]-cur[0])*.28,d[1]*.72+(q[1]-cur[1])*.28); T+=s; vis.add(q); cam.append((q,T)); cur=q; pila.append(q)
        else:
            k=len(pila)-1
            while k>=0 and not [q for q in ve(pila[k]) if q not in vis]: k-=1
            if k<0: q=min((p for p in P if p not in vis),key=lambda p:(p[0]-cur[0])**2+(p[1]-cur[1])**2); vis.add(q); T+=6; cam.append((q,T)); cur=q; pila=[q]
            else: T+=.22*(len(pila)-k); cur=pila[k]; pila=pila[:k+1]; d=(0,.01)
    return [(y0+p[0],x0+p[1],t) for p,t in cam]
class Tinta:
    """Un trazo con su tiempo: `alfa` es la tinta y `T` cuándo llega la punta a cada punto (0..1)."""
    def __init__(s,alfa,T,x,y,S,col,sem=1,borde=.55):
        h,w=alfa.shape; g=ruido(h,w,2.2*max(1,S/2),sem); f=ruido(h,w,9*S,sem+1); a=cv2.GaussianBlur(alfa.astype(np.float32),(0,0),.9*max(1,S/2)); a=suave((a+g*.055-.5+.22)/.44); a*=np.clip(.965+.035*g+.02*f,.8,1); s.a=a.astype(np.float32); s.T=T.astype(np.float32); s.x,s.y,s.S,s.col=x,y,S,np.array(col,np.float32)
        s.v=[]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
        for q in range(3): dx,dy=ruido(h,w,16*S,sem+10+q)*borde*S,ruido(h,w,16*S,sem+20+q)*borde*S; s.v.append((cv2.remap(s.a,X+dx,Y+dy,cv2.INTER_LINEAR),cv2.remap(s.T,X+dx,Y+dy,cv2.INTER_NEAREST)))
    def ve(s,p,q=0):
        if p<=0: return None
        a,T=s.v[q%3]; return a if p>=1 else a*np.clip((p-T)/.006+.5,0,1)
def texto(t,tam,x,y,S,col,giro=0,sem=1,inter=.92,onda=1.0,centro=False):
    """`x,y`: esquina de arriba en el mundo. `tam`: cuerpo en el mundo. `S`: píxeles por unidad."""
    f=ImageFont.truetype(CAV,round(tam*S)); m=int(tam*S*.5); L=t.split('\n'); anc=[f.getlength(l,features=['calt','liga']) for l in L]; w=int(max(anc))+2*m; lh=tam*S*inter; h=int(lh*len(L)+tam*S*.55)+2*m; A=np.zeros((h,w),np.float32); T=np.full((h,w),9.,np.float32); tot=0.; puntos=[]
    r=np.random.RandomState(sem)
    for i,l in enumerate(L):
        im=Image.new('L',(w,h)); ImageDraw.Draw(im).text((m+((max(anc)-anc[i])/2 if centro else 0),m+i*lh),l,font=f,fill=255,features=['calt','liga']); a=np.asarray(im).astype(np.float32)/255
        X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); on=ruido(1,w,tam*S*1.1,sem*7+i)[0]*tam*S*.022*onda; an=ruido(1,w,tam*S*.9,sem*9+i)[0]*tam*S*.03*onda; es=1+ruido(1,w,tam*S*.8,sem*11+i)[0]*.035*onda; cy=m+i*lh+tam*S*.75; a=cv2.remap(a,X+an[None]*(cy-Y)/(tam*S),(cy+(Y-cy-on[None])/es[None]).astype(np.float32),cv2.INTER_LINEAR)
        b=(a>.45).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(b,connectivity=8); c=[k for k in range(1,n) if st[k,4]>4*S]; c.sort(key=lambda k:st[k,0]); pal=[]; fin=-1e9
        for k in c:
            if st[k,0]-fin>tam*S*.17: pal.append([])
            pal[-1].append(k); fin=max(fin,st[k,0]+st[k,2])
        for p in pal:
            g=[k for k in p if st[k,3]>tam*S*.24]; pe=[k for k in p if k not in g]
            for k in g+pe:
                x0,y0,ww,hh=st[k,:4]; z=(lab[y0:y0+hh,x0:x0+ww]==k); sk=skeletonize(np.pad(z,1))[1:-1,1:-1]
                if not sk.any(): sk=np.zeros_like(z); sk[hh//2,ww//2]=1
                for py,px,tt in recorre(sk,y0,x0): puntos.append((py,px,tot+tt,i))
                tot=puntos[-1][2]+tam*S*(.10 if k in g else .16)
            tot+=tam*S*.22
        A=np.maximum(A,a)
    Q=np.array([(p[0],p[1],p[2]) for p in puntos]); M=np.ones((h,w),bool); V=np.zeros((h,w),np.float32); M[Q[:,0].astype(int),Q[:,1].astype(int)]=False; V[Q[:,0].astype(int),Q[:,1].astype(int)]=Q[:,2]/Q[:,2].max(); ix=distance_transform_edt(M,return_distances=False,return_indices=True); T=V[ix[0],ix[1]]
    if giro:
        c,sn=abs(math.cos(math.radians(giro))),abs(math.sin(math.radians(giro))); W2,H2=int(w*c+h*sn),int(w*sn+h*c); G=cv2.getRotationMatrix2D((w/2,h/2),giro,1); G[:,2]+=((W2-w)/2,(H2-h)/2); o=G@np.array([m,m,1]); A=cv2.warpAffine(A,G,(W2,H2)); T=cv2.warpAffine(T,G,(W2,H2),flags=cv2.INTER_NEAREST,borderValue=9); return Tinta(A,T,x-o[0]/S,y-o[1]/S,S,col,sem)
    return Tinta(A,T,x-m/S,y-m/S,S,col,sem)
def trazos(L,g,S,col,sem=1,pausa=30):
    """L: lista de trazos, cada uno una lista de puntos (mundo). `g`: grosor en el mundo. Presión variable."""
    P=np.concatenate([np.array(l,float) for l in L]); x0,y0=P.min(0)-g*2; x1,y1=P.max(0)+g*2; h,w=int((y1-y0)*S*2)+2,int((x1-x0)*S*2)+2; A=np.zeros((h,w),np.uint8); T=np.full((h,w),9.,np.float32); r=np.random.RandomState(sem); D=[]; tot=0
    for l in L:
        l=np.array(l,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(l,axis=0).T))]; n=max(8,int(d[-1]*S/3)); u=np.linspace(0,d[-1],n); q=np.c_[np.interp(u,d,l[:,0]),np.interp(u,d,l[:,1])]; pr=np.interp(np.arange(n),np.linspace(0,n,7),r.uniform(.84,1.14,7))*(.72+.28*suave(np.arange(n)/6))*(.6+.4*suave((n-1-np.arange(n))/7)); D.append((q,pr,tot+u)); tot+=d[-1]+pausa
    fin=D[-1][2][-1]
    for q,pr,u in D:
        for i in range(len(q)-1):
            a=((q[i]-(x0,y0))*S*2*16).round().astype(int); b=((q[i+1]-(x0,y0))*S*2*16).round().astype(int); m=np.zeros(1); gr=max(1,round(g*S*2*pr[i])); c0=np.minimum(a,b)//16-gr-3; c1=np.maximum(a,b)//16+gr+3; c0=np.maximum(c0,0); z=np.zeros((min(h,c1[1])-c0[1],min(w,c1[0])-c0[0]),np.uint8)
            if z.size==0: continue
            cv2.line(z,tuple(int(v) for v in a-c0*16),tuple(int(v) for v in b-c0*16),255,gr,cv2.LINE_AA,4); s=np.s_[c0[1]:c0[1]+z.shape[0],c0[0]:c0[0]+z.shape[1]]; T[s]=np.where((z>40)&(T[s]>5),u[i]/fin,T[s]); A[s]=np.maximum(A[s],z)
    a=cv2.resize(A,(w//2,h//2),interpolation=cv2.INTER_AREA).astype(np.float32)/255; T=T[::2,::2][:h//2,:w//2]; k=np.ones((3,3)); T=np.where(T>5,cv2.erode(T,k,iterations=2),T); return Tinta(a,T,x0,y0,S,col,sem)
def circulo(x,y,a,b,g,S,col,sem=1,v=1.13):
    r=np.random.RandomState(sem); p=[]; j=np.interp(np.linspace(0,1,60),np.linspace(0,1,9),r.normal(0,.022,9))
    for i in range(60): t=i/59*v*2*math.pi-2.05; k=.965+.075*i/59+j[i]; p.append((x+a*k*math.cos(t),y+b*k*math.sin(t)))
    return trazos([p],g,S,col,sem)
def flecha(p0,c,p1,g,S,col,sem=1,cab=26):
    u=np.linspace(0,1,24)[:,None]; q=(1-u)**2*np.array(p0)+2*u*(1-u)*np.array(c)+u*u*np.array(p1); an=math.atan2(p1[1]-c[1],p1[0]-c[0]); f=lambda s,l:(p1[0]-l*math.cos(an+s),p1[1]-l*math.sin(an+s)); return trazos([q,[f(.6,cab),p1,f(-.52,cab*1.08)]],g,S,col,sem,8)
# ---------- piezas de papel
class Pieza:
    """Imagen RGBA con su sombra. `w`: ancho en el mundo; se coloca por el centro."""
    def __init__(s,rgba,w,sombra=9,alto=7):
        s.k=w/rgba.shape[1]; s.w,s.h=w,rgba.shape[0]*s.k; im=rgba.astype(np.float32)/255; im[...,:3]*=im[...,3:]; s.p=[im]
        while min(s.p[-1].shape[:2])>160: q=s.p[-1]; s.p.append(cv2.resize(q,(q.shape[1]//2,q.shape[0]//2),interpolation=cv2.INTER_AREA))
        s.so=None
        if sombra:
            e=.25/ (1 if w>500 else .5); pad=int(sombra*4*e)+4; a=cv2.resize(rgba[...,3].astype(np.float32)/255,(max(2,int(s.w*e)),max(2,int(s.h*e))),interpolation=cv2.INTER_AREA); a=np.pad(a,pad); s.so=(cv2.GaussianBlur(a,(0,0),sombra*e)*.42+cv2.GaussianBlur(a,(0,0),max(.8,sombra*e*.25))*.22,e,pad,alto)
class Mesa:
    """Un lienzo de salida y una cámara: centro en el mundo, aumento y giro."""
    def __init__(s,cx,cy,z,g=0): s.C=(cx,cy,z,g); s.o=np.zeros((H,W,3),np.float32); c,n=math.cos(math.radians(g))*z,math.sin(math.radians(g))*z; s.M=np.array([[c,n,W/2-c*cx-n*cy],[-n,c,H/2+n*cx-c*cy]])
    def base(s,tex,esc):
        z=s.C[2]*esc; n=0
        while z<.5 and n<len(tex)-1: z*=2; n+=1
        t=tex[n]; M=s.M@np.array([[esc*2**n,0,0],[0,esc*2**n,0],[0,0,1]]); s.o=cv2.warpAffine(t,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    def _af(s,x,y,g,k,w,h): c,n=math.cos(math.radians(g))*k,math.sin(math.radians(g))*k; A=np.array([[c,-n,x-c*w/2+n*h/2],[n,c,y-n*w/2-c*h/2],[0,0,1]]); return s.M@A
    def pieza(s,p,x,y,g=0,alza=0,alfa=1,esc=1):
        if p.so:
            a,e,pad,al=p.so; d=al+alza*26; M=s._af(x+d*.62,y+d,g,esc/e,a.shape[1],a.shape[0]); q=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR)*alfa*(1-.35*alza); s.o*=(1-q[...,None])
        z=s.C[2]*p.k*esc; n=0
        while z<.6 and n<len(p.p)-1: z*=2; n+=1
        im=p.p[n]; M=s._af(x,y,g,p.k*esc*p.p[0].shape[1]/im.shape[1],im.shape[1],im.shape[0]); q=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR if z<1.6 else cv2.INTER_CUBIC)*alfa; s.o=s.o*(1-q[...,3:])+q[...,:3]
    def tinta(s,t,p,q=0,dx=0,dy=0):
        a=t.ve(p,q)
        if a is None: return
        e=1/t.S; M=s.M@np.array([[e,0,t.x+dx],[0,e,t.y+dy],[0,0,1]]); a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if s.C[2]*e<.8 else cv2.INTER_LINEAR)[...,None]; c=t.col/255
        if t.col.sum()>640: s.o=s.o*(1-.97*a)+c*.97*a
        else: s.o=s.o*(1-a)+(s.o*.16+c*.84)*c**.0*a*(.93+.07*s.o)+0  # la tinta deja ver un poco el papel
    def fin(s,k,luz=1):
        global _V,_G
        try: _V
        except NameError:
            Y,X=np.mgrid[0:H,0:W].astype(np.float32); _V=(1.045-.17*np.sqrt(((X-W*.30)/W)**2*.75+((Y-H*.28)/H)**2))[...,None]; _G=[np.random.RandomState(q).normal(0,.0105,(H,W,1)).astype(np.float32) for q in range(6)]
        r=np.random.RandomState(k//3); o=s.o*_V*(1+r.normal(0,.0045))*luz; return (np.clip(o+_G[k%6],0,1)*255).astype(np.uint8)
def textura(f,tinte,cont=1.0,tam=1024):
    t=cv2.cvtColor(cv2.imread(f'{AQ}/tex/{f}.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32)/255; t=t/t.reshape(-1,3).mean(0); t=1+(t-1)*cont; m=np.vstack([np.hstack([t,t]),np.hstack([t,t])]); m=np.clip(m*np.array(tinte)/255,0,1.2).astype(np.float32); p=[m]
    while min(p[-1].shape[:2])>300: q=p[-1]; p.append(cv2.resize(q,(q.shape[1]//2,q.shape[0]//2),interpolation=cv2.INTER_AREA))
    return p
def impreso(im,w,borde=14,sem=1,papel=(253,251,246),gris=.0):
    """Una foto o captura impresa: papel alrededor, algo menos de contraste y la fibra por encima."""
    k=im.shape[1]/w; b=int(borde*k); h,q=im.shape[:2]; o=np.zeros((h+2*b,q+2*b,4),np.float32); o[...,:3]=papel; o[...,3]=255; i=im.astype(np.float32); o[b:b+h,b:b+q,:3]=i*.955+9; f=ruido(o.shape[0],o.shape[1],1.3*k,sem)*1.5+ruido(o.shape[0],o.shape[1],60*k,sem+3)*1.8; o[...,:3]=np.clip(o[...,:3]+f[...,None],0,255); return Pieza(o,w+2*borde)
def cinta(w,h,sem=1,col=(196,226,214),a=.80):
    r=np.random.RandomState(sem); S=3; im=Image.new('L',(int(w*S),int(h*S))); n=9; iz=[(r.uniform(0,5)*S,i*h*S/n) for i in range(n+1)]; de=[(w*S-r.uniform(0,5)*S,h*S-i*h*S/n) for i in range(n+1)]; ImageDraw.Draw(im).polygon(iz+de,fill=255); m=np.asarray(im).astype(np.float32)/255; hh,ww=m.shape; o=np.zeros((hh,ww,4),np.float32); f=ruido(hh,ww,2.4,sem)*2.2+cv2.resize(r.normal(0,3,(1,ww//5)).astype(np.float32),(ww,hh)); o[...,:3]=np.clip(np.array(col)+f[...,None],0,255); o[...,3]=m*255*a; return Pieza(o,w,3,2)
def recorte(im,mask,w,borde=13,sem=1):
    """Recortado a tijera: cortes rectos cortos y un filo blanco desigual."""
    k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r)); q=1/(w/im.shape[1]); b=int(borde*q*2)|1; P=int(borde*q*1.6)+4; im=np.pad(im,((P,P),(P,P),(0,0)),mode='edge'); mask=np.pad(mask,P); d=cv2.dilate(mask,k(b)); c=max(cv2.findContours(d,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); c=cv2.approxPolyDP(c,borde*q*.30,True).astype(float); r=np.random.RandomState(sem); c+=r.normal(0,borde*q*.10,c.shape); f=np.zeros_like(mask); cv2.fillPoly(f,[(c*16).round().astype(np.int32)],255,cv2.LINE_AA,4); a=cv2.GaussianBlur(mask,(0,0),1.0).astype(np.float32)[...,None]/255; o=np.zeros((*mask.shape,4),np.float32); o[...,:3]=np.array((252,250,245))*(1-a)+(im.astype(np.float32)*.97+5)*a+ruido(*mask.shape,1.4*q,sem)[...,None]*1.4; o[...,3]=f; o=np.clip(o,0,255); ys,xs=np.nonzero(f); o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]; e=o.shape[1]/im.shape[1]; return Pieza(o,w*e),(xs.min()-P,ys.min()-P)
