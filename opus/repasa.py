import cv2,numpy as np
c=cv2.VideoCapture('videos/opus-5.6-con-musica.mp4'); F=[]
while 1:
    o,f=c.read()
    if not o: break
    F.append(cv2.resize(f,(180,320),interpolation=3))
d=np.array([np.abs(a.astype(float)-b).mean() for a,b in zip(F,F[1:])]); print(len(F),'saltos',[(i+1,round((i+1)/30,2),round(x,1)) for i,x in enumerate(d) if x>2.5*np.median(d[max(0,i-6):i+7])+4]); print('congelados',[i for i in range(len(d)) if d[i]<.3][:20])
R=F[::24]; R+=[F[0]*0]*(-len(R)%14); cv2.imwrite('v.jpg',np.vstack([np.hstack(R[i:i+14]) for i in range(0,len(R),14)]))
