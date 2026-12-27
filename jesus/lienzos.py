# los lienzos: la sábana caída sobre el lecho de piedra y el sudario plegado aparte (Juan 20,7), simulados con trapo.py -> lienzos.npz
from calvario import *; from trapo import *; import time,sys
from scipy.ndimage import gaussian_filter
t0=time.time(); X1,Z1,R_=-.66,.505,.05
lo=np.array([-1.75,-1.3,-.12]); hi=np.array([.55,2.3,1.15]); h=.014; n=np.ceil((hi-lo)/h).astype(int)+1; gx=lo[0]+np.arange(n[0])*h; gz=lo[2]+np.arange(n[2])*h; A,B=np.meshgrid(gx,gz,indexing='ij'); q0,q1=A-(X1-R_),B-(Z1-R_); D=np.hypot(np.maximum(q0,0),np.maximum(q1,0))-R_+np.minimum(np.maximum(q0,q1),0); D=np.minimum(D,A+1.44); SD=(np.repeat(D[:,None,:],n[1],1).astype(np.float32),lo,h)
def rej(nv,nu): return [(j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)]
g=np.random.default_rng(4); e=.0108
# sábana: más larga que el sitio que ocupa, así que cae arrugada; parte cuelga del borde hasta el suelo
LX,LY=1.46,2.75; nu=int(LX/e); nv=int(LY/e); U,Vv=np.meshgrid(np.linspace(0,LX,nu),np.linspace(0,LY,nv)); y0,y1=.20,1.78; s=Vv[:,0]; k=LY/(y1-y0)
Q=np.stack([U.ravel(),Vv.ravel(),0*U.ravel()],1); f1=fbm(Q*1.3+3,3).reshape(U.shape); f2=fbm(Q*3.1+9,3).reshape(U.shape); fa=Vv/.23*2*np.pi+2.6*f1+1.2*np.sin(U*3.1); am=.062*(1+.6*f2); X=np.stack([-1.40+U*.985+.075*f1+.035*np.sin(Vv*5),y0+(y1-y0)*(Vv/LY)+.050*np.cos(fa)*.6+.10*(U/LX-.4)*np.sin(Vv*1.7),.66+am*(1+np.sin(fa))+.05*(U/LX)],-1)
en=enlaces(nv,nu,np.stack([U,Vv,0*U],-1),flex=1.6e-3); W=cae(X,en,SD,pasos=95,sub=16,grueso=.0065,roce=1.5,dmin=.0088,visc=1.6,suelo=.0,reposo=np.stack([U,Vv,0*U],-1)); print('sábana',W.min(0).round(2),W.max(0).round(2),round(time.time()-t0,1),flush=True)
O=dict(sv=W,sf=np.array(rej(nv,nu)),sr=np.stack([U.ravel(),Vv.ravel(),0*U.ravel()],1))
# sudario: seis dobleces
nc=6; L=.31; an=.245; e=.0078; nu=int(an/e); s=[]; z=0.; dz=.0135; P=[]
for c in range(nc):
    x=np.linspace(-L/2,L/2,int(L/e)); x=x if c%2==0 else x[::-1]; P+=[(a,c*dz) for a in x]
    if c<nc-1: sg=1 if c%2==0 else -1; P+=[(sg*(L/2+dz/2*math.sin(b)),c*dz+dz/2-dz/2*math.cos(b)) for b in np.linspace(0,np.pi,6)[1:-1]]
P=np.array(P); nv=len(P); l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; v=np.linspace(-an/2,an/2,nu); T_=np.repeat(l,nu); Vw=np.tile(v,nv); X=np.stack([np.repeat(P[:,0],nu)+.004*np.sin(Vw*30+T_*9),Vw*(1+.03*np.sin(T_*7)),np.repeat(P[:,1],nu)+.022+.0018*np.sin(Vw*46+T_*17)],1); a=math.radians(24); cx,cy=-1.02,-.22; X[:,2]+=Z1; x,y=X[:,0].copy(),X[:,1].copy(); X[:,0]=cx+x*math.cos(a)-y*math.sin(a); X[:,1]=cy+x*math.sin(a)+y*math.cos(a); re=np.stack([T_,Vw,0*T_],1)
en=enlaces(nv,nu,re.reshape(nv,nu,3),flex=5e-4); W=cae(X,en,SD,pasos=70,sub=20,grueso=.0045,roce=.6,dmin=.0074,visc=2.5,suelo=.0,reposo=re); print('sudario',W.min(0).round(3),W.max(0).round(3),round(time.time()-t0,1)); O|=dict(pv=W,pf=np.array(rej(nv,nu)),pr=re)
np.savez(sys.argv[1] if len(sys.argv)>1 else A0+'lienzos.npz',**O)
