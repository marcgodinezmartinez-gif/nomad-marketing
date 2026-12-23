import sys, os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from taller import *
AQ=os.path.dirname(os.path.abspath(__file__))
FPS=30; FIN=16.6
_t=lambda t,n=15: math.floor(t*n+1e-6)/n                       # lo dibujado va a 15 por segundo
def pr(t,a,b): return min(1.,max(0.,(_t(t)-a)/(b-a)))
def paso(t,a,b,n=12): u=min(1.,max(0.,(math.floor(t*n+1e-6)/n-a)/(b-a))); return 1-(1-u)**3   # las piezas, a saltos
def tiembla(t,sem,a): r=np.random.RandomState(int(math.floor(t*12+1e-6))*31+sem); return r.normal(0,a)
RGB=lambda f: cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2RGB)
CREMA=textura('Paper001',(247,242,232),1.5); KRAFT=textura('Paper006',(182,146,108),1.35)
# --- hoja 1: el metraje, impreso y pegado
FX0,FW=110,1450; KX=1000/FW; PX,PY=40,515; mundo=lambda x,y:(PX+(x-FX0)*KX,PY+y*KX)
_c=cv2.VideoCapture(f'{AQ}/baja/4458.mp4'); CL={}; import json; LIM=json.load(open(f'{AQ}/limpios.json'))
def metraje(t):
    k=LIM[min(int(t*12),len(LIM)-1)]
    if k not in CL:
        if len(CL)>3: CL.clear()
        _c.set(1,k); im=cv2.cvtColor(_c.read()[1],cv2.COLOR_BGR2RGB)[:,FX0:FX0+FW]; CL[k]=impreso(im,1000,15,2)
    return CL[k]
C1,C2=cinta(190,54,1),cinta(180,54,2); m=mundo
A={ # nombre: (tinta, empieza, acaba)
 'cara':(circulo(*m(1028,292),218*KX,262*KX,4.4,2.8,BLANCO,5),-.8,.06),
 'tu':(texto('tú, organizando\nel viaje',52,*m(800,640),2.8,BLANCO,3,14,.94),-.3,.82),
 'ellos':(circulo(*m(335,770),196*KX,170*KX,6.5,1.6,BLANCO,8),2.3,2.72),
 'fl1':(flecha((168,1338),(104,1270),(158,1190),7,1.6,NEGRO,9,30),3.3,3.52),
 'amigos':(texto('tus amigos',116,150,1300,1.6,NEGRO,3,21),2.78,3.28),
 'q1':(texto('¿qué toca ahora?',104,60,196,1.6,ROJO,4,31),3.7,4.15),
 'q2':(texto('¿está lejos?',104,575,330,1.6,ROJO,-3,32),4.2,4.55),
 'q3':(texto('¿dónde cenamos?',104,430,1398,1.6,ROJO,-2,33),4.6,5.02),
 'q4':(texto('¿falta mucho?',92,84,382,1.6,ROJO,2,35),4.95,5.3),
 'gota':(trazos([[(8*math.sin(u)*(math.sin(u/2)**1.5),-13*math.cos(u)) for u in np.linspace(0,2*math.pi,40)]],3.2,4.2,BLANCO,6),5.5,5.66),
 'uf':(texto('uf…',88,*m(940,596),4.2,BLANCO,5,41),5.66,5.86)}
_g=A['gota'][0]; _g.x+=m(826,196)[0]; _g.y+=m(826,196)[1]
# --- hoja 2: el plan de la app, impreso, y las respuestas
PL=RGB(R+'banco/capturas/plan-londres-viernes-680.webp')[195:985]; PLX,PLY,PLW=372,352,684; PLAN=impreso(PL,PLW,16,7); pl=lambda x,y:(PLX+x*PLW/680,PLY+y*PLW/680); PC=(PLX+PLW/2,PLY+PL.shape[0]*PLW/680/2)
MP=RGB(R+'banco/capturas/mapa-londres-1206.webp')[330:1104,60:1206]; MAPA=impreso(MP,900,16,9)
LEON,_=recorte(RGB(f'{AQ}/leon_fondo.jpg'),cv2.imread(f'{AQ}/leon_mask.png',0),720,15,3); LX,LY=330,1475
C3,C4,C5=cinta(170,52,4),cinta(170,52,5),cinta(180,54,6)
lm=lambda x,y:(LX-LEON.w/2+x*LEON.w/1000,LY-LEON.h/2+y*LEON.w/1000)   # coordenadas dentro del recorte (0..1000 de ancho)
def gafas():
    """Unas gafas de sol de papel rojo, recortadas."""
    S=5; w,h=300,120; im=Image.new('L',(w*S,h*S)); d=ImageDraw.Draw(im); q=lambda P:[(x*S,y*S) for x,y in P]
    d.polygon(q([(14,30),(60,20),(128,24),(150,34),(172,24),(240,18),(286,26),(284,52),(268,60),(250,96),(214,106),(182,94),(168,58),(150,52),(132,60),(118,98),(84,108),(48,98),(32,62),(16,56)]),fill=255); m=np.asarray(im); o=np.zeros((h*S,w*S,4),np.float32); f=ruido(h*S,w*S,3.2,5)[...,None]*3+ruido(h*S,w*S,40,6)[...,None]*4; o[...,:3]=np.array((214,56,46))+f; o[...,3]=m
    l=Image.new('L',(w*S,h*S)); d=ImageDraw.Draw(l); d.polygon(q([(46,36),(118,38),(120,58),(106,90),(82,96),(56,88),(44,60)]),fill=255); d.polygon(q([(182,36),(254,32),(256,56),(242,86),(214,94),(192,84),(180,58)]),fill=255); k=(np.asarray(l)/255.)[...,None]; o[...,:3]=o[...,:3]*(1-k)+(np.array((26,24,26))+f*.6)*k
    g=Image.new('L',(w*S,h*S)); d=ImageDraw.Draw(g)
    for x in (62,198): d.line(q([(x,72),(x+20,46)]),fill=235,width=6*S); d.line(q([(x+17,74),(x+31,54)]),fill=200,width=3*S)
    k=(np.asarray(g)/255.)[...,None]; o[...,:3]=np.clip(o[...,:3]*(1-k)+245*k,0,255); return Pieza(o,236,5,4)
GF=gafas(); GX,GY=LX+4,LY-LEON.h*.5+.232*LEON.h
ETI=Pieza(np.dstack([np.clip(np.array((252,250,244))+ruido(520,760,1.5,8)[...,None]*1.6,0,255),np.pad(np.full((508,748),255.),6)]).astype(np.float32),352,6,5)
B={
 'tit':(texto('este año, así:',116,70,205,1.6,NEGRO,2,51),6.62,7.12),
 'r1':(texto('¿qué toca\nahora?',86,30,640,1.6,ROJO,3,52,.86),7.3,7.72),'f1':(flecha((196,812),(280,866),(392,790),7,1.6,ROJO,12,28),7.74,7.92),'c1':(circulo(*pl(308,419),124,42,7,1.6,ROJO,13),7.94,8.24),
 'r2':(texto('¿está\nlejos?',86,40,396,1.6,ROJO,4,53,.95) ,8.5,8.8),'f2':(flecha((228,500),(420,540),(552,652),7,1.6,ROJO,14,28),8.82,9.02),'c2':(circulo(*pl(246,330),80,34,7,1.6,ROJO,15),9.04,9.28),
 'r3':(texto('¿dónde\ncenamos?',86,34,905,1.6,ROJO,3,54,.86),9.55,9.95),'f3':(flecha((236,1092),(300,1130),(392,1078),7,1.6,ROJO,16,28),9.97,10.14),'c3':(circulo(*pl(302,699),142,34,7,1.6,ROJO,17),10.16,10.46),
 'fin':(texto('tú,\npor fin\nde vacaciones',60,590,1374,2.4,NEGRO,4,61,.92),12.25,13.0),'fl':(flecha((636,1366),(604,1296),(520,1334),6,2.4,NEGRO,18,22),13.0,13.2)}
# --- hoja 3: el cierre
IC=cv2.cvtColor(cv2.imread(R+'banco/marca/icono-app.png',cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA)
def pegatina():
    q=IC.shape[0]; b=int(q*.07); o=np.zeros((q+2*b,q+2*b,4),np.uint8); im=Image.new('L',(q+2*b,q+2*b)); ImageDraw.Draw(im).rounded_rectangle((0,0,q+2*b-1,q+2*b-1),int(q*.29),fill=255); o[...,:3]=(252,250,245); o[...,3]=np.asarray(im); mk=Image.new('L',(q,q)); ImageDraw.Draw(mk).rounded_rectangle((0,0,q-1,q-1),int(q*.225),fill=255); a=(np.asarray(mk).astype(float)/255*IC[...,3]/255)[...,None]; o[b:b+q,b:b+q,:3]=(o[b:b+q,b:b+q,:3]*(1-a)+IC[...,:3]*a).astype(np.uint8); return Pieza(o,270,8,6)
ST=pegatina()
D={'p':(texto('mándaselo\na quien siempre\norganiza',158,110,430,1.5,BLANCO,3,71,.94),14.0,15.0),'s':(trazos([[(330,905),(560,890),(800,902)]],9,1.5,BLANCO,19),15.0,15.14),'n':(texto('Nomad: guía de viajes',72,424,1206,1.5,BLANCO,2,72),15.42,15.95)}
SH=Pieza(np.dstack([np.full((1980,1140,3),255,np.uint8),np.full((1980,1140),255,np.uint8)]),1140,26,4)
def camara(P,t):
    for i in range(len(P)-1):
        if P[i][0]<=t<P[i+1][0]: u=float(suave((t-P[i][0])/(P[i+1][0]-P[i][0]))); a,b=P[i][1:],P[i+1][1:]; z=math.exp(math.log(a[2])*(1-u)+math.log(b[2])*u); v=u if abs(a[2]-b[2])<1e-6 else (1/z-1/a[2])/(1/b[2]-1/a[2]); return a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v,z,a[3]+(b[3]-a[3])*u
    return P[-1][1:]
CC=m(1025,545)
K1=[(-1,CC[0],CC[1],2.64,-1.0),(1.45,CC[0],CC[1]+3,2.70,-.6),(2.25,540,925,.99,0),(5.38,540,900,1.03,.4),(5.4,m(1030,400)[0],m(1030,400)[1],3.15,1.2),(6.2,m(1030,400)[0],m(1030,400)[1],3.25,1.2),(9,540,935,1,0)]
K2=[(0,540,960,1.0,0),(10.6,540,945,1.03,.3),(11.2,508,1440,1.33,-1.2),(13.3,511,1444,1.37,-.9),(20,511,1444,1.38,-.9)]
def mano(t,a): return a*(math.sin(t*1.9)+.6*math.sin(t*3.1+1)),a*(math.sin(t*1.4+2)+.6*math.sin(t*2.7)),.12*math.sin(t*1.1)
def hoja1(t):
    c=camara(K1,t); d=mano(t,1.6/c[2]**.5); M=Mesa(c[0]+d[0],c[1]+d[1],c[2],c[3]+d[2]); M.base(CREMA,.9); q=int(t*7.5)
    P_=metraje(t); M.pieza(P_,540,PY+1080*KX/2,-.6); M.pieza(C1,96,PY-2,-38); M.pieza(C2,988,PY+2,33)
    for n,(x,a,b) in A.items():
        if t>=a-.1 and ((n in('gota','uf'))==(t>=5.4)): M.tinta(x,pr(t,a,b),q)
    return M
def hoja2(t):
    c=camara(K2,t); d=mano(t,1.5/c[2]**.5); M=Mesa(c[0]+d[0],c[1]+d[1],c[2],c[3]+d[2]); M.base(CREMA,.9); q=int(t*7.5)
    M.pieza(MAPA,560,1500,-3.2); M.pieza(C5,980,1236,28)
    u=paso(t,6.35,6.75)
    if t>6.3: M.pieza(PLAN,PC[0]+(1-u)*820,PC[1]-(1-u)*120,1.3+(1-u)*11+(tiembla(t,1,.35) if u<1 else 0),alza=1-u)
    if t>=6.86: M.pieza(C3,470,350,-14); 
    if t>=6.98: M.pieza(C4,985,366,12)
    u=paso(t,6.42,6.85)
    if t>6.4: M.pieza(LEON,LX-(1-u)*560,LY+(1-u)*260,-1.5-(1-u)*14+(tiembla(t,2,.5) if u<1 else 0),alza=1-u)
    if t>=12.0: M.pieza(ETI,752,1470,2.5,alza=1-paso(t,12.0,12.15),esc=1+.15*(1-paso(t,12.0,12.15)))
    if t>=11.3: u=min(1.,max(0.,(math.floor(t*12+1e-6)/12-11.3)/.5)); M.pieza(GF,GX,GY-(1-u)*430,-5+(1-u)*16,alza=1-u)
    for n,(x,a,b) in B.items():
        if t>=a: M.tinta(x,pr(t,a,b),q)
    return M
def hoja3(t):
    d=mano(t,1.4); M=Mesa(540+d[0],960+d[1],1.0+.012*(t-13.6),d[2]-.4); M.base(KRAFT,1.0); q=int(t*7.5)
    for n,(x,a,b) in D.items():
        if t>=a: M.tinta(x,pr(t,a,b),q)
    if t>=15.16: u=paso(t,15.16,15.3); M.pieza(ST,262,1235,-7+(1-u)*9,alza=(1-u),esc=1+.35*(1-u))
    return M
def pasa(M0,M1,u,t,sem):
    """Una hoja nueva entra a saltos por encima de la anterior."""
    x=W*(1-u)*1.06; y=(1-u)*90; g=(1-u)*4.5+tiembla(t,sem,.25); G=cv2.getRotationMatrix2D((W/2,H/2),-g,1); G[:,2]+=(x,y); a=cv2.warpAffine(np.ones((H,W),np.float32),G,(W,H)); s=cv2.GaussianBlur(cv2.resize(a,(W//4,H//4)),(0,0),9); s=cv2.resize(s,(W,H)); M0.o=M0.o*(1-.45*s*(1-a))[...,None]; n=cv2.warpAffine(M1.o,G,(W,H),borderMode=cv2.BORDER_REFLECT); M0.o=M0.o*(1-a[...,None])+n*a[...,None]; return M0
def cuadro(k):
    t=k/FPS
    if t<6.12: M=hoja1(t)
    elif t<6.42: M=pasa(hoja1(t),hoja2(t),paso(t,6.12,6.42),t,3)
    elif t<13.5: M=hoja2(t)
    elif t<13.82: M=pasa(hoja2(t),hoja3(t),paso(t,13.5,13.82),t,5)
    else: M=hoja3(t)
    return M.fin(k)
if __name__=='__main__':
    q=sys.argv[1]; d=sys.argv[2] if len(sys.argv)>2 else f'{AQ}/f'; os.makedirs(d,exist_ok=True); cv2.setNumThreads(1)
    ks=range(round(float(q.split(':')[0])*FPS),round(float(q.split(':')[1])*FPS)) if ':' in q else [round(float(z)*FPS) for z in q.split(',')]
    for k in ks: cv2.imwrite(f'{d}/{k:04d}.jpg',cv2.cvtColor(cuadro(k),cv2.COLOR_RGB2BGR),[1,95])
