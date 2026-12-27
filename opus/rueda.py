# rueda.py <escena> <ancho interno> <muestras> <carpeta> <ancho salida> [resto,modulo]  — reanudable
import sys,os,cv2,numpy as np; from motor import *; import escenas as E
n,W,N,out,OW=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]); r,md=map(int,(sys.argv[6] if len(sys.argv)>6 else '0,1').split(',')); cv2.setNumThreads(2)
FPS=30; f,sh,d=E.ESC[n]; H=W*16//9; OH=OW*16//9; os.makedirs(f'{out}/{n}',exist_ok=True); m=None
def rh(i,b):
    x=0;g=1/b
    while i: x+=g*(i%b); i//=b; g/=b
    return x
def aces(x): return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)**(1/2.2)
def guarda(x,k,b=1.):
    h,w=x.shape[:2]; x=np.maximum(x,0); s=cv2.resize(np.minimum(x,6),(w//4,h//4),interpolation=cv2.INTER_AREA); br=s*(np.clip(s.max(2,keepdims=True)-.75,0,3)/np.maximum(s.max(2,keepdims=True),1e-3)); g=0
    for sg,a in((w/360,.30),(w/110,.22),(w/36,.14)): g=g+a*cv2.GaussianBlur(br,(0,0),max(sg,.6))
    x=x+b*cv2.resize(g,(w,h),interpolation=cv2.INTER_LINEAR); y=aces(x); y=y+(np.random.default_rng(k).random(y.shape[:2],np.float32)[...,None]-.5)/255*1.2; cv2.imwrite(f'{out}/{n}/t.{os.getpid()}.jpg',np.clip(y[...,::-1]*255+.5,0,255).astype(np.uint8),[1,97]); os.replace(f'{out}/{n}/t.{os.getpid()}.jpg',f'{out}/{n}/{k:04d}.jpg')
PLA={2:.15,7:.35,8:.1,9:.25,10:.15}
for k in range(int(math.ceil(d*FPS))+1):
    if k%md!=r or os.path.exists(f'{out}/{n}/{k:04d}.jpg'): continue
    if m is None: m=M(sh,W,H); E.prep(m,n)
    A=0
    for i in range(N):
        t=k/FPS+(((i+.5)/N-.5)*float(os.environ.get('OBT','.5'))/FPS if N>1 else 0); U=f(max(t,0)); fijo=U.get('EST',0) in(10,12); j=(0,0) if fijo or N==1 else (rh(i+1,2)-.5,rh(i+1,3)-.5); x=np.minimum(m.pinta(U,j)[...,:3],14.)
        x=x/(1+x.max(2,keepdims=True)*.25) if N>1 else x   # media con peso: sin bordes dentados en lo muy brillante
        if OW!=W: q=W/OW; x=cv2.warpAffine(x,np.float32([[q,0,.5*q-.5-j[0]],[0,q,.5*q-.5+j[1]]]),(OW,OH),flags=(cv2.INTER_NEAREST if fijo and U['EST']==10 else cv2.INTER_CUBIC)|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        A=A+x/N
    if N>1: A=np.maximum(A,0); A=A/np.maximum(1-A.max(2,keepdims=True)*.25,.12)
    guarda(A.astype(np.float32),k,PLA.get(int(U.get('EST',0)),1.))
print('FIN',n,r)
