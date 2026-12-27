# revisa.py nombre n -> hoja de fotogramas + números (movimiento real, saltos, bordes, color contra la foto)
import sys,cv2,numpy as np
n,q=sys.argv[1],sys.argv[2]; c=cv2.VideoCapture(n+'.mp4'); N=int(c.get(7)); fps=c.get(5); H=[]; ks=set(np.linspace(5,N-6,6).astype(int)); pg=None; D=[]; k=0; neg=0; ig=0
while True:
    ok,f=c.read()
    if not ok: break
    g=cv2.resize(cv2.cvtColor(f,6),(270,480),interpolation=3)
    if pg is not None:
        d,_=cv2.phaseCorrelate(np.float32(pg[40:240]),np.float32(g[40:240])); D.append((d[0]*4,d[1]*4)); ig+=int(np.array_equal(pg,g))
    pg=g; neg=max(neg,int(max((f[:3]==0).all(2).mean(),(f[-3:]==0).all(2).mean(),(f[:,:3]==0).all(2).mean(),(f[:,-3:]==0).all(2).mean())*100))
    if k in ks: H.append(f)
    k+=1
D=np.array(D); A=np.diff(D,axis=0); o=cv2.imread(f'o{q}.png').astype(float); m=np.mean([h.mean((0,1)) for h in H],0)
print(n,'fotogramas',k,'fps',fps,'seg',round(k/fps,2),'| vel media/max px %.2f %.2f'%(np.hypot(*D.T).mean(),np.hypot(*D.T).max()),'| salto max %.2f px'%np.hypot(*A.T).max(),'| repetidos',ig,'| borde negro %',neg,'| nitidez',round(np.mean([cv2.Laplacian(cv2.cvtColor(h,6),6).std() for h in H]),1),'| color vídeo',m.round(0),'foto',o.mean((0,1)).round(0),flush=True)
cv2.imwrite(f'hoja{q}.jpg',np.hstack([cv2.resize(h,(432,768),interpolation=3) for h in H]),[1,92]); cv2.imwrite(f'det{q}.jpg',np.hstack([H[1][300:1200],H[4][800:1700]]),[1,93])
