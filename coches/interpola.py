# interpola fotogramas intermedios solo donde es seguro. python interpola.py <dir> <a> <b> [prueba]
# seguro = las dos versiones (desde el anterior y desde el siguiente) coinciden en toda la imagen
import cv2,numpy as np,sys,os,json
cv2.setNumThreads(int(os.environ.get('HILOS','2')))
D=sys.argv[1]; a0,b0=int(sys.argv[2]),int(sys.argv[3]); PR=len(sys.argv)>4
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(0)
Q={}
def rd(f):
    if f not in Q:
        p=f'{D}/{f:05d}.png'; Q[f]=cv2.imread(p,-1).astype(np.float32)/65535 if os.path.exists(p) else None
        for k in [k for k in Q if k<f-3]: del Q[k]
    return Q[f]
g=lambda a:(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)*255).astype(np.uint8)
def warp(b,fl,k):
    h,w=b.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(b,X+k*fl[...,0],Y+k*fl[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def medio(A,B):
    fa=dis.calc(g(A),g(B),None); fb=dis.calc(g(B),g(A),None); a,b=warp(A,fa,-.5),warp(B,fb,-.5); s=1.6*A.shape[1]/1080
    e=np.abs(cv2.GaussianBlur(a,(0,0),s)-cv2.GaussianBlur(b,(0,0),s)).max(2); h,w=e.shape; k=8; q=cv2.resize(e,(w//k,h//k),interpolation=cv2.INTER_AREA)
    return np.clip((a+b)/2,0,1),float((e>.045).mean()*100),float(np.sort(q.ravel())[-6:].mean()),float(np.percentile(np.hypot(fa[...,0],fa[...,1]),99))
U=[float(x) for x in os.environ.get('UMBRAL','.10,.085').split(',')]
def vale(m): return m[0]<U[0] and m[1]<U[1]
if __name__=='__main__':
    R=[]
    for f in range(a0|1,b0+1,2):
        A,B=rd(f-1),rd(f+1); p=f'{D}/{f:05d}.png'
        if A is None or B is None or (os.path.exists(p) and not PR): continue
        I,*m=medio(A,B); ok=vale(m); r=dict(f=f,area=round(m[0],3),pico=round(m[1],3),flujo=round(m[2],1),ok=ok)
        if PR: T=rd(f); e=I-T; eb=np.abs(cv2.GaussianBlur(e,(0,0),1.6)).max(2); r|=dict(psnr=round(float(-10*np.log10((e**2).mean()+1e-12)),1),real_area=round(float((eb>.045).mean()*100),3),real_pico=round(float(np.sort(cv2.resize(eb,None,fx=1/8,fy=1/8,interpolation=cv2.INTER_AREA).ravel())[-6:].mean()),3))
        elif ok: cv2.imwrite(p[:-4]+'.t.png',(I*65535+.5).astype(np.uint16)); os.rename(p[:-4]+'.t.png',p)
        R.append(r)
        if PR: print(r,flush=True)
    n=sum(r['ok'] for r in R); print('INTERPOLADOS',n,'de',len(R))
    if not PR: json.dump(R,open(D+f'/interp_{a0}_{b0}.json','w'))
