"""«¿En qué país está esto?»: el Templo de Debod, contado como un viaje. Y un tour a pie de la app que pasa por él."""
import sys, os, json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
from comun import *; from comun import _t; AQ=os.path.dirname(os.path.abspath(__file__))
FIN=26.2; CREMA=textura('Paper001',(247,242,232),1.5); KRAFT=textura('Paper006',(182,146,108),1.35); AZUL=(44,104,168); C=[cinta(180,54,q) for q in range(1,8)]
# --- 1: la adivinanza
_c=cv2.VideoCapture(f'{AQ}/baja/4146.mp4'); CL={}; PY=470; PH=800
def clip(t):
    k=min(int(t*12)*2,150)
    if k not in CL:
        if len(CL)>3: CL.clear()
        _c.set(1,k); im=cv2.cvtColor(_c.read()[1],cv2.COLOR_BGR2RGB)[130:866,270:1190]; CL[k]=impreso(np.clip(im.astype(np.float32)*1.08,0,255).astype(np.uint8),1000,15,2)
    return CL[k]
ET1=etiqueta(960,262,9)
A={'t':(texto('¿en qué país\nestá esto?',134,84,184,1.6,NEGRO,2,11,.84),-.62,.62),
 'o1':(texto('Egipto',110,76,1316,1.6,NEGRO,2,12),.95,1.25),'o2':(texto('Sudán',110,410,1306,1.6,NEGRO,-1,13),1.35,1.6),'o3':(texto('España',110,716,1312,1.6,NEGRO,2,14),1.7,2.0),
 'x1':(trazos([[(60,1436),(200,1385),(326,1350)],[(80,1350),(200,1393),(316,1440)]],9,1.6,ROJO,15),2.75,2.98),'x2':(trazos([[(394,1436),(520,1384),(640,1346)],[(414,1346),(520,1390),(634,1438)]],9,1.6,ROJO,16),3.05,3.28),'c3':(circulo(850,1382,178,80,9,1.6,ROJO,17),3.5,3.85)}
A2={'m':(texto('está en Madrid.',128,150,216,2,NEGRO,2,18),4.15,4.6),'q':(texto('¿y qué hace aquí?',112,200,322,2,ROJO,-1,19),4.85,5.35)}
K1=[(0,540,945,1.04,-.5),(2.4,540,945,1.0,0),(6.4,540,942,1.02,.2)]
def hoja1(t):
    M=mesa(K1,t); M.base(CREMA,.9); M.pieza(clip(t),540,PY+PH/2,-.7); M.pieza(C[0],78,PY+2,-38); M.pieza(C[1],1004,PY-2,34); escribe(M,A,t); cae(M,ET1,t,3.95,540,324,-1.2,6,(500,-160),14,.25); escribe(M,A2,t); return M
# --- 2: el viaje, sobre la costa de verdad (Natural Earth, dominio público)
Y0=590; KX,KY=21.05,26.3; g=lambda lo,la:(40+(lo+10.5)*KX,Y0+(47-la)*KY); ME=json.load(open(f'{AQ}/../mediterraneo.json'))
def linea(L,mi,q):
    r=[]
    for l in L:
        p=np.array([g(*c) for c in l if c[0]<36.6 and 20<c[1]<47.4])
        if len(p)>=mi: r.append(p[::q] if len(p)>3*q else p)
    return r
DE=g(32.9,23.95); AL=g(29.9,31.3); VA=g(-.3,39.5); MA=g(-3.7,40.4); TX,TY=DE[0]-16,DE[1]-84
TF=RGB(R+'banco/fotos/post/f-debod-nubes.jpg').astype(np.float32); TF=np.clip(255*(TF/255)**.58*np.array((1.30,1.10,.84)),0,255).astype(np.uint8); TM=cv2.imread(f'{AQ}/templo_mask.png',0); TEMPLO,_=recorte(TF,TM,300,15,3); TW=TEMPLO.w
def bloques():
    """El mismo recorte, en sillares: 5 filas de 3."""
    o=TEMPLO.p[0].copy(); a=o[...,3:]; o[...,:3]=np.where(a>0,o[...,:3]/np.maximum(a,1e-3),0); o=o*255; h,w=o.shape[:2]; r=np.random.RandomState(4); L=[]; fy=[0,.17,.34,.54,.76,1]
    for i in range(5):
        fx=[0,.31+r.uniform(-.05,.05),.68+r.uniform(-.05,.05),1]
        for j in range(3): x0,x1,y0,y1=int(fx[j]*w),int(fx[j+1]*w),int(fy[i]*h),int(fy[i+1]*h); L.append((Pieza(o[y0:y1,x0:x1],(x1-x0)*TW/w,3,2),((x0+x1)/2-w/2)*TW/w,((y0+y1)/2-h/2)*TW/w))
    return L
BL=bloques(); _r=np.random.RandomState(8); SU=[(bx*1.75+_r.uniform(-14,14),by*1.35+_r.uniform(-12,12),_r.uniform(-38,38)) for _,bx,by in BL]; MO=[((i%5-2)*15+(i//5)*7,-(i//5)*15,_r.uniform(-14,14)) for i in range(15)]
def barco():
    S=6; im=Image.new('RGBA',(150*S,110*S),(0,0,0,0)); d=ImageDraw.Draw(im); q=lambda P:[(x*S,y*S) for x,y in P]; d.polygon(q([(4,56),(75,70),(146,56),(118,104),(32,104)]),fill=(250,248,242,255)); d.polygon(q([(40,63),(75,6),(110,63),(75,70)]),fill=(236,232,222,255)); d.polygon(q([(75,6),(110,63),(75,70)]),fill=(250,248,242,255)); d.line(q([(4,56),(75,70),(146,56)]),fill=(206,200,188,255),width=S); o=np.asarray(im).astype(np.float32).copy(); o[...,:3]+=ruido(*o.shape[:2],4,3)[...,None]*2; return Pieza(np.clip(o,0,255),104,5,4)
BA=barco(); RU=np.array([g(*c) for c in [(29.6,31.7),(26,33.2),(22,34.4),(16,35.6),(12.4,36.6),(10.9,37.9),(8,38.3),(4.5,38.3),(2,38.6),(.2,39.35)]]); _d=np.r_[0,np.cumsum(np.hypot(*np.diff(RU,axis=0).T))]
def en(u): x=u*_d[-1]; return np.interp(x,_d,RU[:,0]),np.interp(x,_d,RU[:,1])
def rayas(f,n): return [[f((i+.12)/n),f((i+.72)/n)] for i in range(n)]
def olas():
    L=[]
    for i,y in enumerate((74,46,18,-10,-38)): xs=np.linspace(-104,100,40)*(1-.03*i); p=[(TX+x,TY+y+7*math.sin(x/11+i*1.3)) for x in xs]; L.append(p if i%2==0 else p[::-1])
    return L
B={'co':(trazos(linea(ME['costa'],7,2),3.6,2.3,NEGRO,31,0),6.35,7.05),'ni':(trazos(linea(ME['nilo'],4,1)[::-1],4.2,2.3,AZUL,32,0),7.0,7.35),
 'ol':(trazos(olas(),5,3,AZUL,35,20),9.2,9.95),
 'a3':(texto('así que lo desmontaron',54,632,1268,3.6,ROJO,2,36),10.0,10.7,11.35),
 'b':(texto('y cruzó el mar\nen barco',138,92,206,1.6,NEGRO,2,37,.86),11.75,12.45,13.62),'n1':(texto('Alejandría',54,664,1012,2.4,NEGRO,2,44),11.7,12.05,16.0),'r1':(trazos([[DE,(DE[0]-2,1060)],[(DE[0]-14,1036),(AL[0]+22,1006)]],5,2.3,ROJO,38),11.45,11.65),'r2':(trazos(rayas(en,20),5,2.3,ROJO,39,0),12.0,13.5),'r3':(trazos([[VA,((VA[0]*2+MA[0])/3,(VA[1]*2+MA[1])/3)],[((VA[0]+MA[0]*2)/3,(VA[1]+MA[1]*2)/3),MA]],5,2.3,ROJO,40),13.55,13.8),
 'p':(texto('2.300 piezas,\nuna a una',56,236,866,3.6,NEGRO,2,41,.9),14.35,15.0,15.75)}
B1={'a1':(texto('una presa en el Nilo',54,668,808,3.6,NEGRO,2,33),7.6,8.2),'a2':(texto('iba a dejarlo bajo el agua',50,662,862,3.6,AZUL,2,34),8.35,9.15)}; ET3=etiqueta(478,142,11)
B2={'g':(texto('fue un regalo de Egipto.',106,116,216,2,NEGRO,1.5,42),16.32,16.8),'n':(texto('y no fue el único…',112,200,318,2,ROJO,-1,43),16.88,17.3)}
K2=[(6.0,540,930,1,0),(6.95,540,930,1,0),(7.7,866,1098,2.0,.6),(10.9,866,1102,2.08,.3),(11.7,540,925,1.0,0),(13.4,520,925,1.03,0),(14.2,318,800,2.0,-.6),(15.3,318,802,2.06,-.4),(16.1,540,930,1.0,0),(19,540,930,1.02,.2)]
def piedras(M,t):
    if t<10.15: M.pieza(TEMPLO,TX,TY,1.2,esc=.62); return
    E_=.62; d=paso(t,10.15,10.75); j=paso(t,11.0,11.5); v=float(suave((_t(t,12)-12.0)/1.5)); b=en(v); s=paso(t,13.55,13.85); q=[paso(t,14.15+i*.055,14.35+i*.055) for i in range(15)]
    px,py=(b[0],b[1]-46) if t>=12 else (AL[0]-6,AL[1]-36); px,py=px+(MA[0]-px)*s,py+(MA[1]-6-py)*s
    for i,((p,bx,by),(sx,sy,sg),(mx,my,mg)) in enumerate(zip(BL,SU,MO)):
        x,y,gi,e=TX+(bx*(1-d)+sx*d)*E_,TY+(by*(1-d)+sy*d)*E_,1.2+sg*d,E_
        x,y,gi,e=x+(px+mx*.8-x)*j,y+(py+my*.9-y)*j,gi+(mg-gi)*j,e+(.32-e)*j
        k=q[14-i]; x,y,gi,e=x+(MA[0]+bx*.62-x)*k,y+(MA[1]-88+by*.62-y)*k,gi*(1-k),e+(.62-e)*k; M.pieza(p,x,y,gi,alza=.5*(d*(1-j)+k*(1-k)*2),esc=e)
def nave(M,t):
    if t>=11.2: u=paso(t,11.2,11.45); b=en(float(suave((_t(t,12)-12.0)/1.5))); M.pieza(BA,b[0]+(1-u)*160,b[1]-20+(1-u)*30,3*math.sin(_t(t,12)*7),alza=.1+.6*(1-u),esc=1.22)
ET2=etiqueta(900,262,12)
def hoja2(t):
    M=mesa(K2,t); M.base(CREMA,.9); olas_=B['ol']; escribe(M,{k:v for k,v in B.items() if k!='ol'},t)
    if t<10.15: piedras(M,t); escribe(M,{'ol':olas_},t)
    elif t<13.55: escribe(M,{'ol':olas_},t); piedras(M,t); nave(M,t)
    else: escribe(M,{'ol':olas_},t); nave(M,t); piedras(M,t)
    if 7.35<=t<11.3: u=paso(t,7.35,7.6); v=paso(t,10.95,11.25)*520; M.pieza(ET3,884+(1-u)*300+v,866-(1-u)*120-v*.2,-1.4+(1-u)*12+v*.02,alza=max(1-u,min(1,v/60))); [M.tinta(x,pr(t,a,b),int(t*7.5),v,-v*.2) for x,a,b in B1.values() if t>=a]
    cae(M,ET2,t,16.1,540,328,-1.0,6,(500,-160),14,.25); escribe(M,B2,t); return M
# --- 3: el tour de la app
CAP=RGB(R+'banco/capturas/tourdebod-900.webp')[214:1322]; CW=800; CX,CY=140,392; APP=impreso(CAP,CW,14,7); ap=lambda x,y:(CX+x*CW/900,CY+(y-214)*CW/900)
D={'t':(texto('hoy es la parada 5\nde este tour a pie',114,96,176,1.6,NEGRO,2,51,.84),18.35,19.2),'c5':(circulo(*ap(356,478),52,50,8,1.6,ROJO,52),19.3,19.6),'cp':(circulo(*ap(236,904),104,44,7,1.6,ROJO,53),19.7,20.0),'pl':(circulo(*ap(681,1243),58,56,8,1.6,ROJO,54),20.3,20.6),
 'o':(texto('y te la cuenta al oído',118,120,1392,1.6,ROJO,2,55),20.6,21.3),'f':(flecha((820,1400),(850,1370),(*[ap(681,1243)[0]+36],ap(681,1243)[1]+62),7,1.6,ROJO,56,24),21.3,21.45)}
K3=[(18,540,935,1.0,0),(22.4,540,940,1.04,.3)]
def hoja3(t): M=mesa(K3,t); M.base(CREMA,.9); M.pieza(APP,540,CY+APP.h/2-14,.8); M.pieza(C[3],160,CY+6,-32); M.pieza(C[4],926,CY+12,30); escribe(M,D,t); return M
# --- 4: la pregunta que se queda
E={'a':(texto('Egipto regaló cuatro.',128,72,400,1.5,BLANCO,2,61),22.5,23.1),'b':(texto('¿dónde están\nlos otros tres?',164,96,600,1.5,BLANCO,3,62,.86),23.2,24.1),'s':(trazos([[(150,935),(420,918),(760,930)]],10,1.5,BLANCO,63),24.1,24.22),'n':(texto('Nomad: guía de viajes',72,424,1206,1.5,BLANCO,2,64),24.6,25.0)}
ST=pegatina(270)
def hoja4(t): M=mesa([(22,540,960,1,-.4),(26.2,540,960,1.03,-.4)],t); M.base(KRAFT,1.0); escribe(M,E,t); cae(M,ST,t,24.4,262,1235,2,6,(0,-40),-9,.15); return M
CO=((6.0,hoja1,hoja2,3),(17.95,hoja2,hoja3,4),(22.1,hoja3,hoja4,5))
def cuadro(k):
    t=k/FPS; h=hoja1
    for a,x,y,sem in CO:
        if a<=t<a+.3: return pasa(x(t),y(t),paso(t,a,a+.3),t,sem).fin(k)
        if t>=a+.3: h=y
    return h(t).fin(k)
if __name__=='__main__': render(cuadro,AQ)
