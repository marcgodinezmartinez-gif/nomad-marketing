"""python escena.py ini:fin | seg,seg   → fotogramas en f/"""
import sys, os, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import caras; from guion import *
W,H=1080,1920; MENTA=(92,192,166); FONDO=(24,24,27)
fu=lambda n,t: ImageFont.truetype(f'{A}/fuentes/{n}.ttf',t)
F_SUB,F_NOM,F_BAR,F_SER,F_FIN=fu('InstrumentSans_700Bold',76),fu('InstrumentSans_600SemiBold',30),fu('InstrumentSans_600SemiBold',38),fu('InstrumentSerif_400Regular',118),fu('InstrumentSans_500Medium',46)
NOM={'gioconda':'La Gioconda · París','perla':'La joven de la perla · La Haya','venus':'La Venus de Milo · París','grito':'El grito · Oslo','novia':'Las bodas de Caná · 132 personas'}
G,M,S=caras.crea(1000),caras.crea(520),caras.crea(230); B=bocas(); s=caras.suave
r=np.random.RandomState(11); PARP={}
for p in NOM:
    t=r.uniform(.6,2.4); PARP[p]=[]
    while t<FIN: PARP[p].append(t); t+=r.uniform(2.0,4.2)
PARP['venus']+=[10.45,10.85]; PARP['gioconda']+=[15.12]; PARP['perla']+=[7.75]
def tramo(t,a,b,q=.18): return float(s((t-a)/q)*s((b-t)/q))
def mirada(p,t):
    if p=='gioconda': return .75*tramo(t,1.55,2.5)-.8*tramo(t,10.35,11.4)-.8*tramo(t,15.1,15.75)+.8*tramo(t,22.4,23.0)+.5*tramo(t,.25,1.5)
    if p=='perla': return -.9*tramo(t,4.6,5.2)-1.0*tramo(t,7.5,8.3)-1.0*tramo(t,10.3,11.4)+.5*tramo(t,.3,1.5)
    if p=='grito': return -1.0*tramo(t,10.4,11.4)
    if p=='novia': return .7*tramo(t,12.0,12.45)-.7*tramo(t,13.9,14.5)
    return 0
def cara(C,p,t):
    k=min(int(round(t*FPS)),len(B[p])-1) if p in B else 0; a=float(B[p][k]) if p in B else 0
    b=max([1-abs((t-q)/.10-.0)**2 if abs(t-q)<.10 else 0 for q in PARP[p]]+[0]) if p!='grito' else 0
    if p=='novia' and t>20.8: b=0
    im=C[p].pose(abre=min(a,1),mira=mirada(p,t),parp=min(1,b*1.2)); h,w=im.shape[:2]
    amp=1+.012*a; g=.35*math.sin(t*1.7+len(p))+.5*a*math.sin(t*9); dx=w*.004*math.sin(t*1.3+len(p)*2); dy=h*.004*math.sin(t*2.1+len(p))-h*.006*a
    if p=='grito' and a>.1: dx+=w*.010*math.sin(t*95); dy+=h*.008*math.sin(t*121); g+=.8*math.sin(t*77)*a; amp+=.05*a
    m=cv2.getRotationMatrix2D((w/2,h*.62),g,amp*1.03); m[:,2]+=(dx,dy)
    return cv2.cvtColor(cv2.warpAffine(im,m,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT),cv2.COLOR_BGR2RGB),a
def cub(im,w,h,z=1.0,cy=.5):
    ih,iw=im.shape[:2]; k=max(w/iw,h/ih)*z; cw,ch=w/k,h/k; x0=(iw-cw)/2; y0=(ih-ch)*cy
    return Image.fromarray(cv2.warpAffine(im,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(w,h),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC))
def masc(w,h,rad,_c={}):
    if (w,h,rad) not in _c:
        m=Image.new('L',(w*2,h*2)); ImageDraw.Draw(m).rounded_rectangle((0,0,w*2-1,h*2-1),rad*2,fill=255); _c[w,h,rad]=m.resize((w,h),Image.LANCZOS)
    return _c[w,h,rad]
def micro(d,x,y,on,c=(255,255,255)):
    d.rounded_rectangle((x-6,y-14,x+6,y+4),6,fill=c); d.arc((x-12,y-10,x+12,y+11),0,180,fill=c,width=3); d.line((x,y+11,x,y+17),fill=c,width=3)
    if not on: d.line((x-14,y-14,x+14,y+16),fill=(255,96,84),width=4)
def ficha(L,p,im,x,y,w,h,habla,rad=30,nom=True):
    if habla>.02:
        e=8; L.paste(MENTA,(x-e,y-e),masc(w+2*e,h+2*e,rad+e))
    L.paste(im,(x,y),masc(w,h,rad))
    if nom:
        d=ImageDraw.Draw(L,'RGBA'); a=d.textlength(NOM[p],F_NOM); d.rounded_rectangle((x+18,y+h-70,x+18+a+76,y+h-18),26,fill=(16,16,18,190)); micro(d,x+46,y+h-46,p!='venus' or habla>.02); d.text((x+70,y+h-44),NOM[p],font=F_NOM,fill=(255,255,255),anchor='lm')
def sub(L,t,y):
    for k,p,t0,v,q in V:
        dur=len(toma(k,v))/SR
        for i,(tx,d0) in enumerate(q):
            a=t0+d0*dur; b=t0+(q[i+1][1]*dur if i+1<len(q) else dur+.12)
            if a<=t<b:
                d=ImageDraw.Draw(L); z=1; ls=tx.split('\n'); y0=y
                for l in ls: d.text((W//2,y0),l,font=F_SUB,fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(12,12,14)); y0+=88
                return
def barra(L,t):
    d=ImageDraw.Draw(L); d.ellipse((40,166,58,184),fill=(255,84,72) if (t%1.2)<.8 else (96,44,42)); d.text((74,175),'Reunión de obras',font=F_BAR,fill=(255,255,255),anchor='lm'); d.text((W-40,175),'08:55',font=F_BAR,fill=(170,170,176),anchor='rm')
def mandos(L):
    d=ImageDraw.Draw(L); y=1790
    for i,x in enumerate((340,480,620,760)):
        d.ellipse((x-50,y-50,x+50,y+50),fill=(226,68,58) if i==3 else (58,58,64))
        if i==0: micro(d,x,y,True)
        if i==1: d.rounded_rectangle((x-22,y-14,x+8,y+14),6,fill=(255,)*3); d.polygon([(x+12,y-4),(x+24,y-13),(x+24,y+13),(x+12,y+4)],fill=(255,)*3)
        if i==2:
            for k in (-16,0,16): d.ellipse((x+k-5,y-5,x+k+5,y+5),fill=(255,)*3)
        if i==3: d.arc((x-26,y-12,x+26,y+30),200,340,fill=(255,)*3,width=11)
CANA=cv2.imread(f'{A}/orig/cana.jpg'); CA=cv2.cvtColor(cv2.resize(CANA,(2160,1468),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB); GI=cv2.cvtColor(cv2.imread(f'{A}/orig/gioconda.jpg'),cv2.COLOR_BGR2RGB)
CX,CY=np.meshgrid(np.arange(2160,dtype=np.float32),np.arange(1468,dtype=np.float32)); _fx=cv2.resize(np.random.RandomState(5).uniform(0,3.6,(1,24)).astype(np.float32),(2160,1),interpolation=cv2.INTER_CUBIC); _fz=s((CY-862)/60)*s((1425-CY)/220); _fy=cv2.resize(np.random.RandomState(8).uniform(0,1.6,(6,1)).astype(np.float32),(1,1468),interpolation=cv2.INTER_CUBIC)
def gente(t,a):
    D=_fz*a*(.5+.5*np.sin(t*17+_fx+_fy)); return cv2.remap(CA,CX,(CY+D).astype(np.float32),cv2.INTER_LINEAR)
def cuadro(im,w):
    h=round(w*im.shape[0]/im.shape[1]); q=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA); b=34; o=np.zeros((h+2*b,w+2*b,3),np.uint8)
    for i in range(b): o[i:h+2*b-i,i:w+2*b-i]=np.array((150,112,52))*(.62+.55*abs(math.sin(i/b*4.4)))
    o[b:-b,b:-b]=q; return o
FICH=Image.open(f'{A}/orig/ficha.png').convert('RGB').crop((50,2118,1156,2448))
def publico(L,t):
    """El público, de espaldas y con el móvil en alto: todos hacia la Gioconda."""
    d=ImageDraw.Draw(L)
    for i,(x,y,k,mov) in enumerate([(60,1330,.9,0),(250,1300,.95,1),(430,1345,.88,0),(640,1310,.93,1),(830,1335,.9,0),(1010,1300,.95,1),(-40,1560,1.35,0),(170,1530,1.4,1),(420,1590,1.3,0),(700,1545,1.38,1),(950,1580,1.33,0),(1160,1540,1.35,0)]):
        c=(20,25,33) if i<6 else (11,13,18); y=y+6*math.sin(t*2+i*1.7); R=62*k
        d.rounded_rectangle((x-118*k,y+72*k,x+118*k,y+900),70*k,fill=c); d.rectangle((x-26*k,y+40*k,x+26*k,y+90*k),fill=c); d.ellipse((x-R*.86,y-R,x+R*.86,y+R*1.05),fill=c)
        if mov:
            d.line((x+92*k,y+120*k,x+66*k,y-70*k),fill=c,width=int(34*k)); a,b=x+66*k,y-120*k; d.rounded_rectangle((a-44*k,b-78*k,a+44*k,b+78*k),12*k,fill=(8,9,12)); g=Image.fromarray(GI[330:1230,340:900]).resize((int(74*k),int(134*k))); L.paste(g,(int(a-37*k),int(b-67*k)))
def sala(t):
    """La sala: de frente a la Gioconda, sale el aviso real de la guía, y media vuelta."""
    u=t-18.45; giro=float(s((u-1.75)/.55)); ANC=2700; P_=Image.new('RGB',(ANC,H),(38,48,62)); a=np.asarray(P_).astype(np.float32); y=np.linspace(-1,1,H)[:,None,None]; a=a*(1.12-.42*y*y); P_=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(P_); d.rectangle((0,1560,ANC,H),fill=(74,54,38)); d.rectangle((0,1540,ANC,1562),fill=(26,32,42))
    g=cuadro(GI,470); P_.paste(Image.fromarray(g),(540-g.shape[1]//2,610)); publico(P_,t); bot=u-2.35; am=30*s(bot/.12)*(1-.35*s((bot-1.2)/.6)); c=cuadro(gente(t,float(am) if bot>0 else 0),1500); P_.paste(Image.fromarray(c),(1950-c.shape[1]//2,440))
    z=1+.05*min(u,1.75)/1.75 if giro<1 else 1.0; x=giro*(1950-540); vis=1080/(1+.0*giro); im=np.asarray(P_)
    if giro>=1: # se acerca a la mesa
        q=0; z=1+.05*s((u-2.3)/.6); cx,cy=1950-q*560,1100+q*30
    else: cx,cy=540+x,960
    m=np.float32([[z,0,W/2-cx*z],[0,z,960-cy*z+ (0 if giro<1 else 60)]]); im=cv2.warpAffine(im,m,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    v=int(4*giro*(1-giro)*230)
    if v>3: im=cv2.blur(im,(v,1))
    L=Image.fromarray(im); e=s((u-.18)/.28)*(1-s((u-1.95)/.2))
    if e>.01:
        w=1000; f=FICH.resize((w,round(FICH.height*w/FICH.width)),Image.LANCZOS); y=round(330-(1-e)*160); al=masc(w,f.height,40).point(lambda q:int(q*e)); so=Image.new('RGBA',(W,H)); sd=ImageDraw.Draw(so); sd.rounded_rectangle((34,y-96,W-34,y+f.height+26),52,fill=(255,253,249,int(255*e))); L.paste(so,(0,0),so); L.paste(f,(40,y),al); ImageDraw.Draw(L).text((76,y-46),'Las bodas de Caná, en la guía de Nomad',font=fu('InstrumentSans_600SemiBold',36),fill=(24,60,52),anchor='lm')
    if t>20.8: sub(L,t,318)
    return L
MARCA=Image.open(f'{A}/../../banco/marca/mark-claro.png').convert('RGBA')
def fin(t):
    u=t-24.5; L=Image.new('RGB',(W,H),FONDO); barra(L,t); d=ImageDraw.Draw(L); e=float(s(u/.25))
    c=lambda v: tuple(round(FONDO[i]+(v[i]-FONDO[i])*e) for i in range(3))
    d.text((W/2,640),'La novia sigue',font=F_SER,fill=c((255,255,255)),anchor='mm'); d.text((W/2,765),'enfrente de la Gioconda.',font=fu('InstrumentSerif_400Regular',92),fill=c((255,255,255)),anchor='mm')
    m=MARCA.copy(); m.thumbnail((190,190)); m.putalpha(m.getchannel('A').point(lambda q:int(q*e))); L.paste(m,((W-m.width)//2,930),m)
    d.text((W/2,1190),'Nomad',font=fu('InstrumentSans_700Bold',72),fill=c((255,255,255)),anchor='mm'); d.text((W/2,1270),'Guías de museo que te dicen dónde mirar',font=F_FIN,fill=c((186,190,190)),anchor='mm'); return L
RX={'gioconda':(28,222),'perla':(552,222),'venus':(28,722),'grito':(552,722)}
def foto(t):
    plano=[q for a,b,q in P if a<=t<b][0]; ini=[a for a,b,q in P if a<=t<b][0]
    if plano=='sala': return sala(t)
    if plano=='fin': return fin(t)
    L=Image.new('RGB',(W,H),FONDO); barra(L,t)
    if plano=='rejilla':
        for p,(x,y) in RX.items():
            im,a=cara(M,p,t); z={'grito':1.45,'gioconda':1.06}.get(p,1.12); ficha(L,p,cub(im,500,480,z,{'gioconda':.75,'perla':.25,'venus':.45,'grito':.12}[p]),x,y,500,480,a)
        sub(L,t,1290)
    else:
        im,a=cara(G,plano,t); z=1.02+.05*(t-ini)/2.5; z*={'grito':1.35}.get(plano,1); ficha(L,plano,cub(im,1024,1010,z,{'grito':.15,'gioconda':.5}.get(plano,.4)),28,222,1024,1010,a,44); sub(L,t,1316); ot=[q for q in ('gioconda','perla','venus','grito','novia') if q!=plano and (q!='novia' or t>11.4)]; x=(W-244*len(ot)+20)//2
        for p in ot:
            im,a2=cara(S,p,t); ficha(L,p,cub(im,224,190,1.25 if p!='grito' else 1.6,.2),x,1490,224,190,a2,24,False); x+=244
    mandos(L); return L
if __name__=='__main__':
    q=sys.argv[1]; pas=int(sys.argv[2]) if len(sys.argv)>2 else 1; d=sys.argv[3] if len(sys.argv)>3 else f'{A}/f'; os.makedirs(d,exist_ok=True); cv2.setNumThreads(1)
    ks=range(round(float(q.split(':')[0])*FPS),round(float(q.split(':')[1])*FPS),pas) if ':' in q else [round(float(z)*FPS) for z in q.split(',')]
    for k in ks: foto(k/FPS).save(f'{d}/{k:04d}.jpg',quality=94)
