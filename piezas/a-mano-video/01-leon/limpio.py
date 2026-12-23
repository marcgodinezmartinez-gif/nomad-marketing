import cv2,numpy as np,json
c=cv2.VideoCapture('baja/4458.mp4'); bg=cv2.imread('leon_fondo.jpg'); m=cv2.erode(cv2.imread('leon_mask.png',0),np.ones((25,25)))>0; m[:, :]&=True; s=(slice(None,None,4),slice(None,None,4)); mm=m[s]; B=cv2.GaussianBlur(bg,(0,0),3)[s].astype(float); r=[]
for k in range(int(c.get(7))):
    ok,im=c.read()
    if not ok: break
    d=np.abs(cv2.GaussianBlur(im,(0,0),3)[s].astype(float)-B).max(2); g=np.median(d[mm]); r.append(((d-g>38)&mm).sum()/mm.sum())
r=np.array(r); ok=[int(i) for i in np.nonzero(r<.004)[0]]; print(len(ok),ok); json.dump(ok,open('limpios.json','w'))
