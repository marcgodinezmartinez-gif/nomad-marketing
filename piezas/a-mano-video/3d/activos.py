"""Prepara lo que se pega en el mundo 3D: papeles, recortes con su contorno, el mapa y las piedras. Deja todo en act/."""
import sys, os, json, math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
from comun import *; AQ=os.path.dirname(os.path.abspath(__file__)); O=f'{AQ}/act/'; os.makedirs(O,exist_ok=True); J={}
def guarda(n,im,q=93): cv2.imwrite(O+n,cv2.cvtColor(np.clip(im,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR),[1,q])
def grano(f,n,c):
    t=cv2.cvtColor(cv2.imread(f'{AQ}/../tex/{f}.jpg'),cv2.COLOR_BGR2GRAY).astype(np.float32); t=t/cv2.GaussianBlur(t,(0,0),60); m=cv2.medianBlur(np.clip(t*128,0,255).astype(np.uint8),9)/128.; d=t-m; t=np.where(np.abs(d)>3.2*d.std(),m,t); t=np.clip(t,1-2.6*t.std(),1+2.6*t.std()); guarda(n,np.repeat(np.clip(238+(t-1)*255*c,0,255)[...,None],3,2))
grano('Paper001','papel.jpg',2.6); grano('Paper006','carton.jpg',1.7)
def recorta(n,im,P,borde=14,sem=1,eps=.0016):
    """Imagen + polígono a tijera (en píxeles). El borde blanco sale de dilatar el recorte."""
    h,w=im.shape[:2]; m=np.zeros((h+2*borde*2,w+2*borde*2),np.uint8); pad=borde*2; cv2.fillPoly(m,[(np.array(P,float)+pad).round().astype(np.int32)] if not isinstance(P,np.ndarray) else [P],255,cv2.LINE_AA) if not (isinstance(P,np.ndarray) and P.ndim==2 and P.shape==(h,w)) else m.__setitem__((slice(pad,pad+h),slice(pad,pad+w)),P)
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(borde*2+1,)*2); d=cv2.dilate(m,k); c=max(cv2.findContours(d,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); c=cv2.approxPolyDP(c,eps*max(h,w),True)[:,0].astype(float)
    I=np.pad(im.astype(np.float32),((pad,pad),(pad,pad),(0,0)),mode='edge'); a=cv2.GaussianBlur(m,(0,0),1)[...,None]/255.; guarda(n+'.jpg',I*a+np.array((252,250,244))*(1-a)); H_,W_=m.shape; J[n]={'w':W_,'h':H_,'p':[[round(x,1),round(H_-y,1)] for x,y in c]}
def debod():
    f=RGB(R+'banco/fotos/post/f-debod-nubes.jpg').astype(np.float32)/255; f=np.clip(f**.60*np.array((1.40,1.27,1.05)),0,1); l=f.mean(2,keepdims=True); f=np.clip(l+(f-l)*.80,0,1)*255; guarda('templo.jpg',f,95)
    pi=cv2.GaussianBlur(f[350:452,296:796],(0,0),2.4); pi=pi*.6+pi.mean((0,1))*.4; guarda('piedra.jpg',np.clip(pi*1.10+ruido(102,500,1.6,4)[...,None]*5+ruido(102,500,14,5)[...,None]*4,0,255)); X=lambda *v:list(v); B=[]
    fila=lambda y0,y1,xs,z:[B.append([xs[i],y0,xs[i+1],y1,z]) for i in range(len(xs)-1)]
    fila(172,218,X(238,400,560,712,846),1.16); fila(218,300,X(288,478,602,800),1.0); fila(300,346,X(290,430,560,690,800),1.04); fila(346,456,X(292,452,640,798),1.0)
    ys=X(456,508,562,630,692,750,810,880,955,1020)
    for i in range(len(ys)-1): fila(ys[i],ys[i+1],X(287,362,437) if i%2 else X(287,437),1.0); fila(ys[i],ys[i+1],X(650,734,806) if i%3==1 else X(650,806),1.0)
    J['bloques']=B
    s=2.0; te=RGB(R+'banco/fotos/historia/f-madrid.jpg'); recorta('telefonica',te,[(x*s,y*s) for x,y in [(0,350),(60,262),(108,245),(190,280),(205,200),(238,158),(246,95),(256,158),(290,170),(318,200),(325,240),(352,245),(366,310),(378,345),(395,340),(408,360),(422,380),(424,405),(465,432),(470,470),(482,520),(515,520),(538,545),(538,846),(2,846)]])
    ci=RGB(R+'banco/fotos/historia/f-madrid-torre.jpg').astype(np.float32); ci=np.clip((ci/255)**.86*np.array((1.06,1.02,.96)),0,1)*255; recorta('cibeles',ci,[(x*s,y*s) for x,y in [(3,665),(15,605),(30,600),(60,600),(76,612),(80,660),(72,700),(76,780),(126,780),(126,722),(205,715),(212,660),(222,655),(230,712),(243,710),(243,626),(268,620),(272,596),(283,600),(282,500),(298,428),(330,450),(335,410),(342,425),(358,425),(385,480),(388,612),(425,645),(425,705),(485,700),(500,735),(512,765),(512,700),(505,620),(510,575),(528,560),(538,590),(538,956),(3,956)]])
    c=RGB(R+'banco/capturas/tourdebod-900.webp'); guarda('app-debod.jpg',c,95)
    from shapely.geometry import shape,box; from shapely.ops import unary_union
    V=box(-12.5,18,38,48.5); G=unary_union([shape(g['geometry']).buffer(0).intersection(V) for g in json.load(open(f'{AQ}/baja/land.geojson'))['features'] if shape(g['geometry']).buffer(0).intersects(V)]).buffer(.10).buffer(-.06).simplify(.07); K=.30; q=lambda x,y:[round((x-13)*K,3),round((y-35)*K*1.23,3)]
    def pol(G): return [{'f':[q(*p) for p in g.exterior.coords[:-1]],'h':[[q(*p) for p in h.coords[:-1]] for h in g.interiors if h.length>1.2]} for g in getattr(G,'geoms',[G]) if g.area>.06]
    J['mapa']=pol(G); J['fondo1']=pol(G.buffer(.55).simplify(.1)); J['fondo2']=pol(G.buffer(1.25).simplify(.16))
def icono(): im=cv2.cvtColor(cv2.imread(R+'banco/marca/icono-app.png',cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA); cv2.imwrite(O+'icono.png',cv2.cvtColor(cv2.resize(im,(320,320),interpolation=cv2.INTER_AREA),cv2.COLOR_RGBA2BGRA))
icono(); debod()
if os.path.exists(f'{AQ}/louvre_piezas.py'): import louvre_piezas; louvre_piezas.haz(recorta,guarda,J)
import shutil; [shutil.copy(f'{AQ}/portada/{f}',O+f) for f in os.listdir(f'{AQ}/portada') if f[-3:] in ('jpg','png','ttf')]; shutil.copy(CAV,O+'caveat.ttf'); json.dump(J,open(O+'piezas.json','w'),separators=(',',':')); print({k:(len(v.get('p',v)) if isinstance(v,dict) else len(v)) for k,v in J.items()}, os.path.getsize(O+'piezas.json'))
