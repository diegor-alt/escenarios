import cv2,numpy as np,sys
def m(F,y0,y1,x0,x1):
    c=cv2.VideoCapture(F); G=[]; cl=cv2.createCLAHE(6,(8,8))
    for _ in range(200):
        o,f=c.read()
        if not o: break
        f=cv2.resize(f,(576,1024),interpolation=3); G.append(cl.apply(cv2.GaussianBlur((255*(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[y0:y1,x0:x1]/255.)**.5).astype(np.uint8),(0,0),1)))
    P=cv2.goodFeaturesToTrack(G[15],300,.02,7); T=[P[:,0]]; ok=np.ones(len(P),bool); a=P
    for i in range(15,195): a,s,e=cv2.calcOpticalFlowPyrLK(G[i],G[i+1],a,None,winSize=(17,17)); ok&=s[:,0]==1; T.append(a[:,0].copy())
    T=np.stack(T)[:,ok]; D=T-T.mean(0); R=D-np.median(D,1,keepdims=True); v=np.hypot(*np.diff(R,axis=0).transpose(2,0,1)); S=np.abs(np.fft.rfft(R[...,0]*np.hanning(len(R))[:,None],axis=0))**2; fr=np.fft.rfftfreq(len(R),1/30); S=S.sum(1); print(F.split('/')[-1][:20],'puntos',ok.sum(),'vaivén rms',R[...,0].std().round(2),'vel p50/p90',np.percentile(v,[50,90]).round(2),'frec media',round((S*fr).sum()/S.sum(),2),'cámara',np.median(D,1).std(0).round(2))
m(sys.argv[1],*map(int,sys.argv[2].split(',')))
