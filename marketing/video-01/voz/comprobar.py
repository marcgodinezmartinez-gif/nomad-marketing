"""Comprueba tomas sin oírlas: transcripción con tiempos por palabra (toma.json) y, con --fon, los fonemas.
  python voz/comprobar.py toma.wav --fon      necesita faster-whisper, transformers y scipy; el texto esperado va en voz/texto.txt
El acento de España se ve en las θ: si «ciudad» o «vez» salen con s, la toma no vale."""
import os, sys, json; AQUI=os.path.dirname(os.path.abspath(__file__))
import numpy as np, soundfile as sf, torch, difflib, re, unicodedata
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
torch.set_num_threads(4)
def pl(s): return re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFD',s.lower())).split()
W=WhisperModel('large-v3',device='cpu',compute_type='int8',cpu_threads=4)
P=None
if '--fon' in sys.argv:
    from transformers import Wav2Vec2ForCTC, Wav2Vec2FeatureExtractor
    from huggingface_hub import snapshot_download
    d=snapshot_download('facebook/wav2vec2-lv-60-espeak-cv-ft'); voc={v:k for k,v in json.load(open(d+'/vocab.json')).items()}
    P=(Wav2Vec2ForCTC.from_pretrained(d).eval(),Wav2Vec2FeatureExtractor.from_pretrained(d))
TX=open(AQUI+'/texto.txt').read()
for f in [a for a in sys.argv[1:] if a.endswith('.wav')]:
    x,sr=sf.read(f); x=x if x.ndim==1 else x.mean(1); y=resample_poly(x,16000,sr).astype(np.float32)
    s,_=W.transcribe(y,language='es',word_timestamps=True,beam_size=5,condition_on_previous_text=False); w=[q for g in s for q in g.words]
    json.dump([(q.word.strip(),round(q.start,2),round(q.end,2)) for q in w],open(f[:-4]+'.json','w'),ensure_ascii=False)
    t=' '.join(q.word.strip() for q in w); r=difflib.SequenceMatcher(None,pl(TX),pl(t)).ratio()
    print(f'\n{os.path.basename(f)} {len(x)/sr:.1f}s  igual {r:.2f}  confianza {np.mean([q.probability for q in w]):.2f}\n  {t}')
    if P:
        with torch.no_grad(): i=P[0](P[1](y,sampling_rate=16000,return_tensors='pt').input_values).logits.argmax(-1)[0].tolist()
        o=[]; a=None
        for k in i:
            if k!=a and voc.get(k,'') not in ('<pad>','<s>','</s>','<unk>',''): o.append(voc[k])
            a=k
        fo=''.join(o); print('  θ:',fo.count('θ'),' s:',fo.count('s'),' ',fo)
