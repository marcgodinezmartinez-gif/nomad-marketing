"""Las texturas grandes para las fotos fijas de portada: salen en ../3d/act/xl-*.jpg. Se pasa una vez, después de 3d/activos.py."""
import os, numpy as np; from PIL import Image, ImageFilter
AQ=os.path.dirname(os.path.abspath(__file__)); A=AQ+'/../3d/act/'
g=np.asarray(Image.open(AQ+'/gioconda-xl.jpg').convert('RGB')).astype(np.float32); Image.fromarray(np.clip(g**.92*1.62,0,255).astype(np.uint8)).save(A+'xl-gioconda.jpg',quality=95)
for n in ('calvo','canas','hombre','movil','nuca'):
    a=Image.open(f'{A}g-{n}.jpg'); k=3 if n=='movil' else 2; a=a.resize((a.width*k,a.height*k),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2.2*k/2,percent=110,threshold=2))
    if n=='movil':   # a este tamaño se lee la marca del móvil: se tapa
        p=np.asarray(a).astype(np.float32).copy(); x0,x1,y0,y1=238,322,91,109; L=p[y0:y1,x0-14:x0].mean(1,keepdims=True); R=p[y0:y1,x1:x1+14].mean(1,keepdims=True); u=np.linspace(0,1,x1-x0)[None,:,None]; p[y0:y1,x0:x1]=L*(1-u)+R*u+np.random.default_rng(3).normal(0,2.5,(y1-y0,x1-x0,1)); a=Image.fromarray(np.clip(p,0,255).astype(np.uint8))
    a.save(f'{A}xl-g-{n}.jpg',quality=95)
