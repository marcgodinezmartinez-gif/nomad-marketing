"""El guion y sus tiempos: cuándo empieza cada frase y cada palabra. De aquí salen los rótulos, la animación y el sonido."""
import sys, json, wave, subprocess, difflib, re, unicodedata, os
AQ=os.path.dirname(os.path.abspath(__file__)); RITMO=1.14; APP=('KORE','kd')   # la narradora, algo más viva; la audioguía suena tal cual
G={'debod':{'fin':3.05,'desde':-38/30,'base':60,'frases':[ # (toma, rótulo tal como se lee, silencio antes, palabras en rojo)
 ('h','Una presa iba a hundir este templo. Hoy está en Madrid.',.10,'hundir Madrid.'),('n','Y al pasar por delante, te lo cuenta la audioguía de Nomad.',.24,'Nomad.'),('kd','«Levantado hace más de 2.200 años…»',.10,'2.200'),
 ('d4','En los años sesenta, la presa de Asuán iba a dejarlo bajo el Nilo.',.307,'presa Nilo.'),('d5','Así que lo desmontaron. Piedra a piedra.',.22,'desmontaron.'),('d6','Egipto se lo regaló a España… y cruzó el Mediterráneo en barco.',.3,'regaló barco.'),
 ('d7','Al llegar a Madrid, tocaba montar un puzle de 2.300 piezas.',.3,'2.300 piezas.'),('d8','Hoy es una parada de este tour a pie de Nomad. Llegas al templo, pulsas… y te lo cuenta al oído.',.35,'Nomad. oído.'),('d9','Por cierto: Egipto regaló cuatro templos. ¿Sabes dónde están los otros tres?',.35,'cuatro tres?')]},
'louvre':{'fin':2.75,'frases':[('l1b','Si haces esta foto en el Louvre, te falta una cosa: darte la vuelta.',.12,'vuelta.'),('KORE','«Gira 180 grados desde la Monna Lisa; la pintura ocupa toda la pared frontal.»',.28,''),
 ('l4','Es el cuadro más grande del Louvre: casi 10 metros.',.35,'grande 10 metros.'),('l5','A su lado, la Gioconda parece un sello.',.12,'sello.'),('l6','Hay 130 personas… y un gato. A ver si lo encuentras.',.3,'gato.'),('l7','Estaba en un monasterio de Venecia. Hasta que llegaron las tropas de Napoleón.',.45,'Napoleón.'),
 ('l8','Para llevárselo, lo cortaron. Lo enrollaron. Y en París lo volvieron a coser.',.3,'cortaron. enrollaron. coser.'),('l9','¿Y el gato? Aquí está. Arañando un jarrón.',.35,'gato? jarrón.'),('l10','Nomad te lleva por el museo obra por obra, al oído.',.4,'obra oído.')]}}
nor=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
def palabras(m,f):
    import numpy as np
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32); W=[]
    for s in m.transcribe(a,language='es',word_timestamps=True,beam_size=3)[0]:
        for z in s.words:
            if W and re.match(r'^[.,]\d',z.word.strip()): W[-1][0]+=z.word.strip(); W[-1][2]=float(z.end)
            else: W.append([z.word.strip(),float(z.start),float(z.end)])
    return W
def alinea(P,W):
    """Cada palabra del rótulo con su tiempo. Lo que no casa se reparte en el hueco."""
    A,B=[nor(p) for p in P],[nor(w[0]) for w in W]; T=[None]*len(P); sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
    for a,b,n in sm.get_matching_blocks():
        for i in range(n): T[a+i]=(W[b+i][1],W[b+i][2])
    i=0
    while i<len(P):
        if T[i]: i+=1; continue
        j=i
        while j<len(P) and not T[j]: j+=1
        ini=T[i-1][1] if i else W[0][1]; fin=T[j][0] if j<len(P) else W[-1][2]; L=[max(2,len(A[k])) for k in range(i,j)]; s=sum(L); x=ini
        for k in range(i,j): d=(fin-ini)*L[k-i]/s; T[k]=(x,x+d); x+=d
        i=j
    return T
if __name__=='__main__':
    from faster_whisper import WhisperModel
    m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
    for n,g in G.items():
        if sys.argv[1:] and n not in sys.argv[1:]: continue
        t=g.get('desde',0); V=[]
        for q,txt,sil,rojo in g['frases']:
            f=f'{AQ}/baja/{q}.wav'
            if not os.path.exists(f): continue
            if q not in APP: subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',f'atempo={RITMO}',f'{AQ}/baja/{q}-r.wav'],check=True); f=f'{AQ}/baja/{q}-r.wav'
            W=palabras(m,f); P=txt.split(); T=alinea(P,W); ini=max(0,W[0][1]-.06); fin=W[-1][2]+.16; a=t+sil; V.append({'id':q,'a':round(a,3),'ini':round(ini,3),'fin':round(fin,3),'rojo':rojo.split(),'w':[[p,round(a+x-ini,3),round(a+y-ini,3)] for p,(x,y) in zip(P,T)]}); t=a+fin-ini-.1
        json.dump({'fin':round(t+g['fin'],2),'desde':g.get('desde',0),'base':g.get('base',0),'voz':V},open(f'{AQ}/act/guion-{n}.json','w'),ensure_ascii=False); print(n,round(t+g['fin'],2)); [print(' ',v['id'],v['a'],' '.join(f'{w[0]}@{w[1]:.1f}' for w in v['w'])) for v in V]
