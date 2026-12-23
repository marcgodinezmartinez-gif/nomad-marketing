"""La voz y los sonidos. `python sonido.py debod|louvre`. Sin música: se elige en Instagram, por debajo de la voz."""
import sys, json, os, subprocess; import numpy as np
AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(AQ)); from comun import Mezcla
V=sys.argv[1]; G=json.load(open(f'{AQ}/act/guion-{V}.json')); O=max(0,-G.get('desde',0)); M=Mezcla(G['fin']+O,[f'{AQ}/baja/s']); _pon=M.pon; M.pon=lambda y,a,g:_pon(y,a+O,g)   # la película puede empezar antes de cero
def en(i,p=None): v=next(q for q in G['voz'] if q['id']==i); return v['a'] if p is None else next(w for w in v['w'] if w[0].startswith(p))[1]
def dura(y,a,d,g,ent=.3,sal=.5,o=0):   # un ambiente que entra y sale
    y=M.son(y); y=np.tile(y,1+int((o+d)*M.SR/len(y)))[int(o*M.SR):int((o+d)*M.SR)].copy(); n=len(y); t=np.arange(n)/M.SR; M.pon((y*np.clip(t/ent,0,1)*np.clip((d-t)/sal,0,1)).astype(np.float32),a,g)
def baja(i,k):   # el mismo sonido, más grave
    y=M.son(i); return np.interp(np.arange(0,len(y),k),np.arange(len(y)),y).astype(np.float32)
P=M.pon
if V=='debod':
    t0=G['desde']; tH=en('h','Hoy')+.06; dura(1195,t0,tH-t0+.12,.13,.02,.12,.5); dura(1194 if os.path.exists(f'{AQ}/baja/s/1194.mp3') else 1195,t0,tH-t0+.15,.20,.05,.12,6); P(baja(756,.62),en('h','presa')-.02,.20); P(baja(2299,.9),en('h','hundir'),.10)   # el agua sube…
    P(1489,tH-.12,.30); P(3141,tH+.10,.16); dura(1208,tH,en('d4')-tH+.1,.05); [P(1105 if i<2 else 2380,tH+.04+i*.09,.24 if i<2 else .11) for i in range(6)]; [P(2358,tH+.12+i*.09,.07) for i in range(4)]   # …y se va de golpe
    a=en('n'); P(1489,a-.05,.12); [P(baja(2498,1.3),a+.12+i*.26,.10) for i in range(4)]; b=en('n','audioguía')-.12; P(1489,b-.05,.22); P(1105,b+.16,.22); c=en('kd'); P(1113,c-.16,.30); [P(baja(2498,.8),en('kd','2.200')+.24+i*.085,.15) for i in range(5)]   # pasa alguien, cae la tarjeta, se pulsa
    a=en('d4'); P(1489,a-.3,.26); dura(1195,a-.1,en('d6')-a-.1,.07,.6,.5); P(baja(756,.62),en('d4','presa')+.16,.40); P(baja(2299,.9),en('d4','presa')+.18,.28); dura(1194 if os.path.exists(f'{AQ}/baja/s/1194.mp3') else 1195,en('d4','iba')-.1,2.6,.17,1.2,.9,6)
    a=en('d5','desmontaron')-.1; dura(400,a,1.6,.11,.1,.6); [P(3141,a+i*.17,.10+.03*(i%3)) for i in range(7)]; P(1489,en('d6')-.32,.28); P(1530,en('d6','regaló'),.20); P(2364,en('d6','regaló')+.08,.16)
    a=en('d6','cruzó')-.25; dura(1195,a-.6,en('d7')-a+.9,.12,.5,.7,9); P(3076,a+.1,.10); P(1198,a,.10)
    a=en('d7','Madrid')-.1; b=en('d7','piezas')+.1; [P(3141 if i%3 else baja(3141,.8),a+i/38*(b-a-.3)+.5,.12+.05*(i%4==0)) for i in range(0,39,2)]; P(baja(756,.8),b+.28,.22)
    a=en('d8')-.1; P(1489,a,.12); P(1105,a+.05,.20); [P(2364,en('d8','este')+i*.13+.06,.10) for i in range(6)]; dura(3194,en('d8','este')-.1,1.3,.05); P(1113,en('d8','pulsas')+.1,.34); [P(2358,en('d8','pulsas')+.30+i*.12,.08) for i in range(4)]
    a=en('d9'); P(1489,a-.38,.26); [P(1105,en('d9','cuatro')-.08+i*.14,.18) for i in range(3)]; [P(2358,en('d9','¿Sabes')+.02+i*.16,.13) for i in range(3)]
else: __import__(f'{V}_sonido').pon(M,en,dura,baja,G)
fin=G['voz'][-1]; a=fin['a']+fin['fin']-fin['ini']+{'debod':.45,'louvre':.12}.get(V,.55); P(1489,a-.12,.16); P(2358,a+.66,.10)
S=M.x.copy(); M.x[:]=0
for v in G['voz']: f=f"{AQ}/baja/{v['id']}{'' if v['id'] in ('KORE','kd','pk') else '-r'}.wav"; M.voz(f,v['ini'],v['fin'],v['a'],.60 if v['id'] not in ('KORE','kd','pk') else .56)
e=np.abs(M.x); k=int(.12*M.SR); e=np.convolve(np.pad(e,(k,k)),np.ones(k)/k,'same')[k:-k]; M.x+=S*(1-.45*np.clip(e/.06,0,1)); i=int(round((G.get('desde',0)+O)*M.SR)); M.x=M.x[i:]; M.N=len(M.x); M.guarda(f'{AQ}/mezcla-{V}.wav')   # los ruidos se apartan cuando habla
