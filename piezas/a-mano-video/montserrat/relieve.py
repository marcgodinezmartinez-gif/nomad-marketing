"""Baja el relieve de verdad a baja/: teselas de alturas de AWS Terrain Tiles (Tilezen; en Europa, EU-DEM de Copernicus).   /opt/v01/.venv/bin/python relieve.py"""
import math, numpy as np, subprocess, os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
def xy(lat,lon,z): n=2**z; return (lon+180)/360*n, (1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
for d in ('baja/t10','baja/t13'): os.makedirs(d,exist_ok=True)
def baja(z,la0,lo0,la1,lo1,sale):
    x0,y1=xy(la0,lo0,z); x1,y0=xy(la1,lo1,z); X=range(int(x0),int(x1)+1); Y=range(int(y0),int(y1)+1); print(z,len(X)*len(Y),'teselas')
    def una(a):
        x,y=a; f=f'baja/t{z}/{x}-{y}.png'
        if not os.path.exists(f): subprocess.run(['curl','-sf','-o',f,f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'],check=True)
    with ThreadPoolExecutor(8) as e: list(e.map(una,[(x,y) for x in X for y in Y]))
    M=np.zeros((len(Y)*256,len(X)*256),np.float32)
    for i,y in enumerate(Y):
        for j,x in enumerate(X): p=np.asarray(Image.open(f'baja/t{z}/{x}-{y}.png').convert('RGB')).astype(np.float32); M[i*256:i*256+256,j*256:j*256+256]=p[...,0]*256+p[...,1]+p[...,2]/256-32768
    a,b,c,d=[int(v) for v in ((y0-Y[0])*256,(y1-Y[0])*256,(x0-X[0])*256,(x1-X[0])*256)]; M=M[a:b,c:d]; np.save(sale,M); print(sale,M.shape,M.min(),M.max())
baja(10,41.05,1.25,42.15,2.60,'baja/cat.npy')          # del mar a Cardona, con Barcelona y Montserrat
baja(13,41.555,1.725,41.645,1.885,'baja/mont.npy')     # la montaña sola
