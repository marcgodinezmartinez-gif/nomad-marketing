import cv2,numpy as np
c=cv2.VideoCapture('baja/4458.mp4'); n=int(c.get(7)); fr=[]
for q in list(range(2,26,3))+list(range(int(n*.34),int(n*.46),4)):
    c.set(1,q); ok,im=c.read(); fr.append(im)
med=np.median(np.stack(fr),0).astype(np.uint8); cv2.imwrite('leon_fondo.jpg',med); H,W=med.shape[:2]; print(n,med.shape)
P=np.array([(735,120),(775,60),(830,8),(870,0),(1175,0),(1230,60),(1262,150),(1290,260),(1312,360),(1318,470),(1330,590),(1352,680),(1378,790),(1392,870),(1432,960),(1430,1040),(1405,1079),(1165,1079),(1140,1040),(1060,1079),(930,1079),(800,1010),(790,1050),(740,1079),(410,1079),(396,1030),(420,960),(500,905),(560,880),(590,780),(605,640),(610,500),(630,400),(665,300),(710,200)],np.int32)
m=np.full((H,W),cv2.GC_BGD,np.uint8); a=np.zeros((H,W),np.uint8); cv2.fillPoly(a,[P],255); k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))
m[cv2.dilate(a,k(45))>0]=cv2.GC_PR_BGD; m[a>0]=cv2.GC_PR_FGD; m[cv2.erode(a,k(55))>0]=cv2.GC_FGD; m[1040:1079,1000:1100]=cv2.GC_FGD
b,f=np.zeros((1,65)),np.zeros((1,65)); cv2.grabCut(med,m,None,b,f,5,cv2.GC_INIT_WITH_MASK); g=np.where((m==1)|(m==3),255,0).astype(np.uint8)
g=cv2.morphologyEx(cv2.morphologyEx(g,cv2.MORPH_OPEN,k(15)),cv2.MORPH_CLOSE,k(31)); q,l,s,_=cv2.connectedComponentsWithStats(g); g=np.where(l==1+s[1:,4].argmax(),255,0).astype(np.uint8)
cv2.imwrite('leon_mask.png',g); v=med.copy(); v[g==0]=(v[g==0]*.25+np.array((200,60,200))*.75).astype(np.uint8); cv2.imwrite('leon_ver.jpg',cv2.resize(v,(1280,720)))
