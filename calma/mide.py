import cv2,numpy as np,sys
for p in sys.argv[1:]:
    c=cv2.VideoCapture(p); F=[]
    while 1:
        o,f=c.read()
        if not o: break
        F.append(cv2.GaussianBlur(cv2.resize(f,(270,480),interpolation=3),(0,0),1).astype(np.float32))
    d=[np.abs(a-b).mean() for a,b in zip(F,F[1:])]; print(p.split('/')[-1],len(F),'mov medio %.2f max %.2f empalme %.2f luz %.1f'%(np.mean(d),max(d),np.abs(F[-1]-F[0]).mean(),F[0].mean()))
