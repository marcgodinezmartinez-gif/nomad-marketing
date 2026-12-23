"""Caras de cuadro que hablan: se deforma la pintura (mandíbula, párpados, mirada). Sin generar imagen."""
import numpy as np, cv2, os
A=os.path.dirname(os.path.abspath(__file__))
def suave(x): x=np.clip(x,0,1); return x*x*(3-2*x)
class Cara:
    # boca: centro, medio ancho, giro (grados), curva (px que sube/baja el labio en las comisuras), barbilla (px bajo la boca)
    def __init__(s,f,caja,boca,ojos,dentro=(18,14,40),diente=(150,190,205),alto=1000):
        im=cv2.imread(f'{A}/orig/{f}.jpg'); x0,y0,x1,y1=caja; s.k=alto/(y1-y0)
        s.im=cv2.resize(im[y0:y1,x0:x1],(round((x1-x0)*s.k),alto),interpolation=cv2.INTER_CUBIC); s.h,s.w=s.im.shape[:2]
        t=lambda p:((p[0]-x0)*s.k,(p[1]-y0)*s.k); b=dict(boca); b['c']=t(b['c'])
        for q in ('a','menton','grosor','ancho_cara'): b[q]=b[q]*s.k
        b['curva']=b.get('curva',0)*s.k; s.b=b; s.oj=[dict(o,c=t(o['c']),a=o['a']*s.k,h=o['h']*s.k) for o in ojos]
        s.X,s.Y=np.meshgrid(np.arange(s.w,dtype=np.float32),np.arange(s.h,dtype=np.float32)); s.dentro=np.array(dentro,np.float32); s.diente=np.array(diente,np.float32)
        r=np.random.RandomState(3); s.grano=cv2.GaussianBlur(r.normal(0,1,(s.h,s.w)).astype(np.float32),(0,0),1.2)*9
    def pose(s,abre=0,mira=0,parp=0,ceja=0):
        """abre: 0..1 · mira: -1 izquierda, 1 derecha · parp: 0 abierto, 1 cerrado"""
        b=s.b; th=np.radians(b['giro']); c,se=np.cos(th),np.sin(th); X,Y=s.X,s.Y
        U=(X-b['c'][0])*c+(Y-b['c'][1])*se; V=-(X-b['c'][0])*se+(Y-b['c'][1])*c
        t=U/b['a']; linea=b['curva']*np.clip(t*t,0,1.6); V=V-linea; ap=abre*b['max']*b['a']
        # anchura de la abertura: se estrecha al abrir mucho, como una boca de verdad
        an=1-.18*abre; w=np.sqrt(np.clip(1-(t/an)**2,0,1)); quij=suave(1-np.abs(U)/b['ancho_cara'])
        w=w*(1-suave((V)/(b['grosor']*1.3)))+np.maximum(w,quij)*suave(V/(b['grosor']*1.3)); w0=np.sqrt(np.clip(1-(t/an)**2,0,1))
        cae=np.where(V>b['menton'],suave(1-(V-b['menton'])/(b['menton']*.9)),1)
        D=np.where(V>0,ap*w*cae,-ap*.16*w0*suave(1+V/(b['grosor']*1.6)))
        gap=(V>0)&(V<ap*w0)
        MX=X+D*se; MY=Y-D*c
        for o in s.oj:
            ex=(X-o['c'][0])*np.cos(np.radians(o['g']))+(Y-o['c'][1])*np.sin(np.radians(o['g'])); ey=-(X-o['c'][0])*np.sin(np.radians(o['g']))+(Y-o['c'][1])*np.cos(np.radians(o['g'])); q=ex/o['a']
            arco=o['h']*np.sqrt(np.clip(1-q*q,0,1)); d=(ex/o['a'])**2+(ey/(o['h']*1.05))**2
            if mira: MX=MX-mira*o['a']*o.get('m',.33)*suave((1.15-d)/.9)
            if parp:
                borde=-arco+2*arco*parp*.93; en=(np.abs(q)<1)&(ey<borde)&(ey>-arco-o['h']*1.1); f=(ey+arco+o['h']*1.1)/np.maximum(borde+arco+o['h']*1.1,1e-3)
                MY=np.where(en,Y+(-arco-o['h']*1.1+f*o['h']*1.1)-ey,MY); MX=np.where(en,X,MX)
        r=cv2.remap(s.im,MX.astype(np.float32),MY.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        if ap>1:
            p=V/np.maximum(ap*w0,1e-3); col=np.broadcast_to(s.dentro,r.shape).copy()+s.grano[...,None]*.5
            dien=suave((.30-p)/.10)*suave((ap-b['a']*.10)/(b['a']*.12)+.2)*suave((1-np.abs(t)/an)/.25)*b.get('dientes',.8); col=col*(1-dien[...,None])+(s.diente+s.grano[...,None]*.7)*dien[...,None]
            leng=suave((p-.62)/.2)*.45; col=col*(1-leng[...,None])+np.array(b.get('lengua',(60,60,120)),np.float32)*leng[...,None]
            m=cv2.GaussianBlur(gap.astype(np.float32),(0,0),1.6)[...,None]; r=r*(1-m)+col*m
        for o in s.oj:
            if parp>.15:
                ex=(X-o['c'][0]); g=np.radians(o['g']); e2=ex*np.cos(g)+(Y-o['c'][1])*np.sin(g); ey=-ex*np.sin(g)+(Y-o['c'][1])*np.cos(g); arco=o['h']*np.sqrt(np.clip(1-(e2/o['a'])**2,0,1)); L=np.exp(-((ey-(-arco+2*arco*parp*.93))/(2.2*s.k/1.6))**2)*(np.abs(e2)<o['a'])*.6*min(1,parp*1.5); r*=(1-L[...,None])
        return np.clip(r,0,255).astype(np.uint8)
class Grito:
    """La boca del Grito ya está abierta: se agranda y tiembla."""
    def __init__(s,caja,alto=1000):
        im=cv2.imread(f'{A}/orig/grito.jpg'); x0,y0,x1,y1=caja; s.k=alto/(y1-y0); s.im=cv2.resize(im[y0:y1,x0:x1],(round((x1-x0)*s.k),alto),interpolation=cv2.INTER_CUBIC); s.h,s.w=s.im.shape[:2]; s.c=((610-x0)*s.k,(953-y0)*s.k); s.o=[((582-x0)*s.k,(866-y0)*s.k),((646-x0)*s.k,(864-y0)*s.k)]
        s.X,s.Y=np.meshgrid(np.arange(s.w,dtype=np.float32),np.arange(s.h,dtype=np.float32))
    def pose(s,abre=0,mira=0,parp=0,**_):
        X,Y=s.X,s.Y; dx,dy=X-s.c[0],Y-s.c[1]; a=.55*abre-.40*(1-min(1,abre*2.2)); R=np.sqrt((dx/(58*s.k))**2+(dy/(78*s.k))**2); f=suave(1.25-R)
        MX=X-dx*f*np.clip(a*.75,-.6,.42); MY=Y-dy*f*np.clip(a,-1.1,.5)
        if a<0: MY=Y+dy*f*(-a)*1.3; MX=X+dx*f*(-a)*.15
        for ox,oy in s.o:
            q=np.sqrt(((X-ox)/(34*s.k))**2+((Y-oy)/(36*s.k))**2); g=suave(1.2-q); MX=MX-(X-ox)*g*.30*abre-mira*7*s.k*g; MY=MY-(Y-oy)*g*.34*abre+(Y-oy)*g*2.2*parp
        return cv2.remap(s.im,MX.astype(np.float32),MY.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def crea(alto=1000):
    return {
     'gioconda':Cara('gioconda',(270,60,970,760),dict(c=(573,596),a=52,giro=-1,curva=-9,menton=78,grosor=24,ancho_cara=88,max=.62,lengua=(50,62,120)),[dict(c=(519,441),a=30,h=11,g=0),dict(c=(647,438),a=33,h=12,g=0)],dentro=(14,16,38),diente=(120,175,200),alto=alto),
     'perla':Cara('perla',(190,190,890,890),dict(c=(376,593),a=37,giro=17,curva=-2,menton=52,grosor=20,ancho_cara=62,max=.62,lengua=(70,66,150)),[dict(c=(334,427),a=21,h=14,g=8,m=.3),dict(c=(441,446),a=33,h=17,g=13,m=.3)],dentro=(26,20,52),diente=(190,200,212),alto=alto),
     'venus':Cara('venus',(230,90,730,590),dict(c=(533,379),a=23,giro=-3,curva=0,menton=44,grosor=13,ancho_cara=40,max=.62,dientes=0,lengua=(40,60,88)),[dict(c=(504,280),a=24,h=8,g=-15)],dentro=(16,26,44),alto=alto),
     'grito':Grito((330,740,890,1300),alto=alto),
     'novia':Cara('cana',(166,1868,466,2168),dict(c=(322,1995.5),a=10.5,giro=1,curva=-.4,menton=17,grosor=6,ancho_cara=20,max=.66,lengua=(60,62,140)),[dict(c=(305,1964.5),a=9,h=4.6,g=2),dict(c=(337,1963.5),a=8,h=4.4,g=0)],dentro=(20,18,48),diente=(170,195,210),alto=alto)}
if __name__=='__main__':
    C=crea(); F=[]
    for n,c in C.items():
        F.append(np.vstack([cv2.resize(c.pose(**p),(500,500)) for p in (dict(),dict(abre=.45,mira=.8),dict(abre=1,parp=1))]))
    cv2.imwrite(f'{A}/caras.jpg',np.hstack(F))
