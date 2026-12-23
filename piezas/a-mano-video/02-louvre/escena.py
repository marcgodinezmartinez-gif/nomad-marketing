"""«Lo que hay detrás»: la sala de la Gioconda, contada por la audioguía de la app."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
from comun import *; AQ=os.path.dirname(os.path.abspath(__file__))
FIN=25.2; CREMA=textura('Paper001',(247,242,232),1.5); KRAFT=textura('Paper006',(182,146,108),1.35); TV=3.62   # la voz entra en TV
# --- 1: todos hacen la misma foto
SX=280; S1=RGB(f'{AQ}/sala-gioconda.jpg')[:,SX:1900]; KS=1000/S1.shape[1]; SY=455; SALA=impreso(S1,1000,15,2); s=lambda x,y:(40+(x-SX)*KS,SY+y*KS); SH=S1.shape[0]*KS
REP=impreso(RGB(f'{AQ}/baja/app-reproductor.png'),760,12,4); LLE=impreso(RGB(f'{AQ}/baja/app-como-llegar.png'),760,12,5); C=[cinta(180,54,q) for q in range(1,8)]
A={'h1':(texto('si haces esta foto…',134,66,262,1.6,NEGRO,2,11),-.62,.42),
 'm1':(circulo(*s(368,420),46,74,7,1.6,ROJO,21),.55,.72),'m2':(circulo(*s(1025,498),46,74,7,1.6,ROJO,22),.78,.95),'m3':(circulo(*s(1525,528),82,62,7,1.6,ROJO,23),1.01,1.18),'m4':(circulo(*s(1806,280),58,52,7,1.6,ROJO,24),1.24,1.41),
 'h2':(texto('te pierdes\nlo que hay detrás',128,92,1290,1.6,NEGRO,2,12,.86),1.6,2.5),'h3':(trazos([[(448,1560),(640,1546),(842,1554)]],9,1.6,ROJO,25),2.52,2.66),
 'v':(texto('te lo dice la audioguía:',84,190,1628,2,NEGRO,2,13),2.9,3.5),'c':(circulo(344,2030,98,34,6,2,ROJO,26),4.2,4.55)}
K1=[(0,540,930,1.05,-.6),(1.5,540,945,1.0,-.1),(2.62,540,955,1.0,0),(3.3,540,1830,1.20,.5),(6.0,540,1846,1.27,.2)]
def hoja1(t,g=0):
    M=mesa(K1,t,g); M.base(CREMA,.9); M.pieza(SALA,540,SY+SH/2,-.7); M.pieza(C[0],82,SY,-38); M.pieza(C[1],1000,SY-2,34)
    cae(M,REP,t,3.2,540,1838,-1.4,3,(700,60),10,.3); cae(M,LLE,t,3.34,540,2024,.9,4,(-760,80),-12,.32); escribe(M,A,t); return M
# --- 2: la mesa gira y ahí está
BI=RGB(f'{AQ}/baja/bodas-de-cana.jpg'); BH=1000*BI.shape[0]/BI.shape[1]; BY=505; B2=cv2.resize(BI,(2600,int(2600*BI.shape[0]/BI.shape[1])),interpolation=cv2.INTER_AREA); BODAS=impreso(B2,1000,14,6); cm=1000/994
GIO=impreso(RGB(f'{AQ}/gioconda.jpg'),53.4*cm,2.2,7); GIO.so=(GIO.so[0]*.8,*GIO.so[1:3],3)
ET=etiqueta(970,270,9)
B={'gm':(texto('el cuadro más grande\ndel Louvre',122,78,214,1.6,NEGRO,2,37,.88),7.9,8.85),
 'm':(trazos([[(48,1222),(300,1217),(700,1221),(1032,1216)],[(80,1200),(46,1222),(82,1242)],[(1000,1196),(1034,1216),(1002,1238)]],7,1.6,NEGRO,31),8.95,9.4),
 'mt':(texto('casi 10 metros',112,300,1226,1.6,NEGRO,1,32),9.4,9.95),
 'g':(texto('la Gioconda,\na la misma escala',84,330,1372,1.6,NEGRO,2,33,.86),11.35,12.05),'gf':(flecha((318,1440),(262,1476),(212,1446),6,1.6,NEGRO,34,24),12.05,12.2),
 'q1':(texto('y esconde un gato.',122,142,196,2,ROJO,2,35),12.95,13.55),'q2':(texto('¿lo ves?',122,500,304,2,ROJO,-2,36),13.65,13.95)}
K2=[(6.0,470,790,2.5,0),(6.9,480,800,2.3,0),(8.7,540,950,1.0,.2),(11.0,540,945,1.0,0),(14.8,540,935,1.03,-.3)]
def hoja2(t,g=0):
    M=mesa(K2,t,g); M.base(CREMA,.9); M.pieza(BODAS,540,BY+BH/2,.4); M.pieza(C[2],70,BY+2,-40); M.pieza(C[3],1010,BY+6,36); cae(M,GIO,t,11.05,150,1432,-3,5,(0,-70),12,.18); escribe(M,{k:v for k,v in B.items() if k[0]!='q'},t); cae(M,ET,t,12.6,540,332,-1.2,6,(500,-160),14,.25); escribe(M,{k:v for k,v in B.items() if k[0]=='q'},t); return M
# --- 3: a tijera
CY=560; cor=[0,.36,.69,1]
def tiras():
    r=[]
    for i in range(3):
        im=BI if i==2 else B2; h,w=im.shape[:2]; b=int(14*w/1000); a,z=int(h*cor[i])-(b if i==0 else int(w*.004)),int(h*cor[i+1])+(b if i==2 else int(w*.004)); o=np.zeros((z-a,w+2*b,4),np.float32); o[...,:3]=(253,251,246); ya,yz=max(0,a),min(h,z); o[ya-a:yz-a,b:b+w,:3]=im[ya:yz].astype(np.float32)*.955+9; o[...,3]=255; X=np.arange(w+2*b)
        filo=lambda s:np.interp(X,np.linspace(0,w+2*b,13),np.random.RandomState(s).uniform(-1,1,13))*w*.0024+w*.004
        Y=np.arange(z-a)[:,None]
        if i>0: o[...,3]*=np.clip(Y-filo(40+i)[None],0,1)
        if i<2: o[...,3]*=np.clip((z-a)-Y-(w*.008-filo(41+i)[None]),0,1)
        r.append((Pieza(o,1028,7,5),CY+((a+z)/2)*1000/w))
    return r
TI=tiras(); y1,y2=CY+BH*cor[1],CY+BH*cor[2]
def puntada(y,sem): r=np.random.RandomState(sem); L=[]; [L.extend([[(x-9+r.normal(0,1.5),y-14+r.normal(0,2)),(x+9+r.normal(0,1.5),y+14+r.normal(0,2))],[(x+9+r.normal(0,1.5),y-13+r.normal(0,2)),(x-9+r.normal(0,1.5),y+14+r.normal(0,2))]]) for x in np.linspace(76,1004,15)]; return trazos(L,4.6,2.2,BLANCO,sem,6)
c3=lambda x,y:(40+x*1000/4214,CY+y*1000/4214)
D={'n':(texto('las tropas de Napoleón\nse lo llevaron de Venecia',100,70,236,1.6,NEGRO,2,41,.9),15.1,16.15),'l':(texto('lo cortaron en trozos',128,94,1345,1.6,ROJO,2,42),16.55,17.25,18.05),
 'p1':(puntada(y1,43),18.35,18.95),'p2':(puntada(y2,44),18.6,19.2),'c':(texto('y lo cosieron\nen París',122,96,1290,1.6,NEGRO,2,45,.86),18.3,19.1),
 'g':(circulo(*c3(3706,2752),34,28,2.3,7,ROJO,46),20.9,21.2),'gt':(texto('aquí, arañando\nun jarrón',26,820,CY+BH+17,7,ROJO,2,47,.84),21.3,22.0)}
K3=[(14.8,540,940,1.0,0),(19.6,540,948,1.02,.2),(20.75,*c3(3690,2690),4.9,-.6),(23,*c3(3690,2694),5.1,-.3)]
def hoja3(t):
    M=mesa(K3,t); M.base(CREMA,.9); a,b=paso(t,16.45,16.65),paso(t,16.85,17.05); j=1-paso(t,17.95,18.25); o=((-26*a*j,-46*a*j,-2.0*a*j),(12*a*j*(1-b)+6*b*j,0,.5*b*j),(22*b*j,52*b*j,1.9*b*j))
    for i in (2,1,0): p,y=TI[i]; M.pieza(p,540+o[i][0],y+o[i][1],.0+o[i][2],alza=.35*max(a,b)*j)
    escribe(M,D,t); return M
# --- 4: el cierre
E={'a':(texto('el Louvre,\nobra por obra,',150,96,392,1.5,BLANCO,3,51,.9),22.95,23.5),'b':(texto('al oído',190,300,690,1.5,BLANCO,3,52),23.52,23.76),'s':(trazos([[(318,905),(520,890),(748,900)]],10,1.5,BLANCO,53),23.78,23.88),'n':(texto('Nomad: guía de viajes',72,424,1156,1.5,BLANCO,2,54),24.05,24.4)}
ST=pegatina(270)
def hoja4(t):
    M=mesa([(22.6,540,960,1,-.4),(25.2,540,960,1.02,-.4)],t); M.base(KRAFT,1.0); escribe(M,E,t); cae(M,ST,t,23.92,262,1185,2,6,(0,-40),-9,.15); return M
G0,G1,G2=6.16,6.50,6.88                                    # el giro: empieza, cambia de lado, acaba
def cuadro(k):
    t=k/FPS
    if t<G0: M=hoja1(t)
    elif t<G2:                                             # cada fotograma del giro es la media de varios ángulos
        ang=lambda x:92*((x-G0)/(G1-G0))**2 if x<G1 else -92*(1-min(1,(x-G1)/(G2-G1)))**2
        M=(hoja1 if t<G1 else hoja2)(t,ang(t)); d=abs(ang(min(t+.02,G1-1e-4) if t<G1 else t+.02)-ang(max(t-.02,G0) if t<G1 else max(t-.02,G1))); n=max(1,int(d*2.2)); M.o=np.mean([cv2.warpAffine(M.o,cv2.getRotationMatrix2D((W/2,H/2),d*(q/max(1,n-1)-.5),1),(W,H),borderMode=cv2.BORDER_REFLECT) for q in range(n)],0) if n>1 else M.o
    elif t<14.8: M=hoja2(t)
    elif t<15.1: M=pasa(hoja2(t),hoja3(t),paso(t,14.8,15.1),t,3)
    elif t<22.6: M=hoja3(t)
    elif t<22.9: M=pasa(hoja3(t),hoja4(t),paso(t,22.6,22.9),t,5)
    else: M=hoja4(t)
    return M.fin(k)
if __name__=='__main__': render(cuadro,AQ)
