# mira.py video foto -> hoja, cortes en el tiempo (x-t) y números del vídeo ya codificado
import sys,cv2,numpy as np
f,q=sys.argv[1],int(sys.argv[2]); c=cv2.VideoCapture(f); N=int(c.get(7)); o=cv2.imread(f'/home/user/montes/f/b{q}.png').astype(np.float32); H,W=o.shape[:2]
fil={1:[('nubes',150,300,700),('pino dcha',300,980,1080),('hierba',1030,620,700)],2:[('nubes',345,480,800),('pinos',520,560,960)],3:[('nubes',240,200,700),('niebla',560,200,600),('pinos',745,200,600)],4:[('pinos',520,300,1000),('pinos dcha',640,1600,2300)]}[q]; col={1:(700,1000,350),2:(840,1300,560)}.get(q)
R={n:[] for n,*_ in fil}; A=[]; FR={}; p=None; dq=[]; ks=[0,N//3,2*N//3,int(N*.89)]
for k in range(N):
    ok,z=c.read()
    if not ok: break
    for n,y,a,b in fil: R[n].append(z[y,a:b])
    if col: A.append(z[col[0]:col[1],col[2]])
    if k in ks: FR[k]=z
    if k in(0,1,N-1): FR[('b',k)]=z.astype(np.float32)
    g=cv2.resize(z,None,fx=.25,fy=.25,interpolation=3).astype(np.float32)
    if p is not None: dq.append(np.abs(g-p).mean())
    p=g
e=lambda a,b:np.sqrt(((a-b)**2).mean()); a,b,l=FR[('b',0)],FR[('b',1)],FR[('b',N-1)]
print(f.split('/')[-1],'fotogramas',k+1,'| 1er fotograma contra la foto: PSNR %.1f'%(20*np.log10(255/e(a,o))),'| costura del bucle %.2f frente a %.2f entre fotogramas seguidos'%(e(l,a),e(a,b)),'| cambio por fotograma min/med/max %.2f %.2f %.2f'%(min(dq),np.median(dq),max(dq)),flush=True)
L=[cv2.resize(np.stack(v),(640,225),interpolation=3) for v in R.values()]
if col: L.append(cv2.resize(np.stack(A,1),(640,225),interpolation=3))
cv2.imwrite(f'/home/user/montes/f/xt{q}.png',np.vstack(L)); h=820; cv2.imwrite(f'/home/user/montes/f/ho{q}.jpg',np.hstack([cv2.resize(FR[k],(int(W*h/H),h),interpolation=3) for k in ks[1:]]),[1,93])
