# Cena: la pared del fondo se dibujó en dos tandas con distinto nivel de luz (A: hasta 68, y 96 y 120 | B: el resto). Se lleva todo a una misma subida suave.
import os,sys,numpy as np,cv2; from leer import leer
J='/tmp/claude-0/s/805329790446/scratchpad/jesus'; MC=J+'/m_cena'; TB=J+'/m_cena/G.npy'; PX=.02; X0,X1,Z0,Z1=-2.6,2.6,-.1,3.5; NX,NZ=int(round((X1-X0)/PX)),int(round((Z1-Z0)/PX)); G_=[None]
A_=lambda f:f<=68 or f in(96,120)
def sm(x,a,b): x=max(0.,min(1.,(x-a)/(b-a))); return x*x*(3-2*x)
def uv(m): c=np.clip(m[...,0],0,1); k=np.maximum(c,1e-4); return c,m[...,2]/k-10,m[...,1]/k-10
def suma(a,m,S,N):
    c,x,z=uv(m); q=c>.995; i=np.clip(((x[q]-X0)/PX).astype(int),0,NX-1)+NX*np.clip(((z[q]-Z0)/PX).astype(int),0,NZ-1); N+=np.bincount(i,minlength=NX*NZ)
    for k in range(3): S[k]+=np.bincount(i,weights=a[...,k][q],minlength=NX*NZ)
def tabla(pares): # pares: (exr A, máscara A, exr B, máscara B)
    SA,SB=np.zeros((3,NX*NZ)),np.zeros((3,NX*NZ)); NA,NB=np.zeros(NX*NZ),np.zeros(NX*NZ)
    for a,ma,b,mb in pares: suma(leer(a),leer(ma),SA,NA); suma(leer(b),leer(mb),SB,NB)
    q=(NA>3)&(NB>3); R=np.log(np.maximum(SB/np.maximum(NB,1),1e-5)/np.maximum(SA/np.maximum(NA,1),1e-5)); w=(np.sqrt(np.minimum(NA,NB))*q).reshape(NZ,NX).astype(np.float32); L=np.stack([(R[k]*q).reshape(NZ,NX) for k in range(3)],-1).astype(np.float32); o=np.zeros_like(L); fa=np.ones((NZ,NX),np.float32)
    for s in(1.2,4,14,45,120): # de fino a grueso: donde no hay datos manda la media de alrededor
        n=cv2.GaussianBlur(w,(0,0),s); e=np.stack([cv2.GaussianBlur(L[...,k]*w,(0,0),s) for k in range(3)],-1)/np.maximum(n,1e-6)[...,None]; p=np.clip(n/1.5,0,1)*fa; o+=e*p[...,None]; fa=fa-p
    o+=fa[...,None]*(L*w[...,None]).sum((0,1))/w.sum(); return np.exp(o).astype(np.float32),q.reshape(NZ,NX)
def corrige(a,f,G=None):
    p=f'{MC}/{f:05d}_m.exr'
    if not os.path.exists(p): return a
    if G is None:
        if G_[0] is None: G_[0]=np.load(TB)
        G=G_[0]
    c,x,z=uv(leer(p)); g=cv2.remap(G,((x-X0)/PX-.5).astype(np.float32),((z-Z0)/PX-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); ob=1+(g-1)*sm(f,20,112); g=(ob if A_(f) else ob/g)*(1.03 if f==96 else 1)
    q=(c>.98).astype(np.float32); n=cv2.GaussianBlur(q,(0,0),4)[...,None]; w=cv2.GaussianBlur(a*q[...,None],(0,0),4)/np.maximum(n,1e-3); gb=cv2.GaussianBlur(g*q[...,None],(0,0),4)/np.maximum(n,1e-3); d=q[...,None]; W_=a*d+w*(1-d); g=g*d+gb*(1-d); ok=(n>1e-2)|(d>0); return np.maximum(a+np.where(ok,c[...,None]*W_*(g-1),0),0).astype(np.float32)
