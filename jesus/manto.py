# manto sobre el hombro izquierdo, simulado encima de la túnica ya movida -> se añade a resu.npz como mt (fotogramas), mf, mr
import sys,time; from resu import *; from brisa import *
from trapo import enlaces; ss_=lambda x,a,b:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))))
if __name__=='__main__':
    t0=time.time(); p=sys.argv[1]; Q=dict(np.load(p)); TT=Q['t'].astype(float); F=Q['f']; c=Cuerpo(FORMA); pose(0,c); bf=[f for f,g in zip(c.F,c.G) if g=='body']; br=[i for i,b in enumerate(c.orden) if any(k in b for k in('upperarm02','lowerarm','wrist','finger','metacarpal'))]; wa=c.W[:,br].sum(1); tor=[f for f in bf if wa[list(f)].max()<.5]; v0=c.pose(manos(c,pose(0),0)); us=np.unique([x for f in tor for x in f]); lo=v0[us].min(0)-.32; hi=v0[us].max(0)+.32; SD=campo(v0,tor,lo,hi,.013); C,R=capsulas(c.H)
    A=TT[0]; e=.0076; an=.60; nf=7.; fr,at=1.02,1.22; nv=int((fr+at)/e); nu=int(an/e); s=np.linspace(-fr,at,nv); v=np.linspace(0,1,nu); from scipy.spatial import cKDTree
    M=TT[::16].reshape(-1,3); xs=np.array([.055,.235]); zo=M[(M[:,0]>.08)&(M[:,0]<.20)&(np.abs(M[:,1]+.02)<.05)][:,2].max()
    def lado(z,sg): m=(np.abs(M[:,2]-z)<.05)&(M[:,0]>.0)&(M[:,0]<.30); return (M[m][:,1]*sg).max() if m.any() else .15 # hasta dónde sale la túnica por delante o por detrás
    zz=np.linspace(.35,1.5,60); fd={sg:np.array([lado(z,sg) for z in zz]) for sg in(-1,1)}; r=.115 # vuelta del hombro
    V=np.zeros((nv,nu,3)); re=np.zeros((nv,nu,3)); re[...,0]=v[None]*an; re[...,1]=s[:,None]
    for a,q in enumerate(s):
        sg=-1 if q<0 else 1; l=abs(q); arc=r*np.pi/2
        if l<arc: th=l/r; y,z=-.02+sg*r*math.sin(th),zo+.022-r+r*math.cos(th); n=np.array([0,sg*math.sin(th),math.cos(th)])
        else: z=zo+.022-r-(l-arc); y=sg*(max(np.interp(z,zz,fd[sg])+.034,r-.02)); y=sg*max(abs(y),r+.02*(1 if sg>0 else 2)); n=np.array([0,sg,0.])
        w=ss_(l,.10,.75); x0=.058-.050*w; x1=.232+.150*w; am=.0165*(1-.45*w); V[a,:,0]=x0+(x1-x0)*v+.008*np.sin(l*7); V[a]+=np.array([0,y,z])*np.array([0,1,1]); V[a]+=(am*np.sin(2*np.pi*nf*v+.6*np.sin(l*3.1)+.9))[:,None]*n+n*.012
        if l<arc: V[a,:,2]-=.35*np.clip(V[a,:,0]-.13,0,1)**1.0 # el hombro cae
    pin=np.zeros((nv,nu)); i0=int(np.argmin(np.abs(s))); pin[i0-1:i0+2]=1; W=1-pin.ravel(); en=enlaces(nv,nu,re,flex=9e-4); fc=np.array([(j*nu+i,j*nu+i+1,(j+1)*nu+i+1) for j in range(nv-1) for i in range(nu-1)]+[(j*nu+i,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)])
    b=Brisa(V.reshape(-1,3),en,fc,SD,W,sub=16,reposo=re.reshape(-1,3),suelo=-.4,dmin=.0070,grueso=.012,kv=1.7); n0=normales(TT[0],F); ce=TT[0].mean(0); sg=np.sign(np.mean(((TT[0]-ce)*[1,1,0]*n0).sum(1))); print('manto',V.shape,'hombro',round(zo,3),'normales',sg,round(time.time()-t0,1),flush=True); O=[]; ca=C
    for f in range(40): b.paso(C,C,R,(2.*su(f/40),-.8*su(f/40),0),visc=6. if f<14 else 1.6,capa=(TT[0],TT[0],n0*sg))
    print('asentado',round(time.time()-t0,1),flush=True)
    for f in range(len(TT)): A=TT[max(0,f-1)]; B=TT[f]; u=gesto(f); c.pose(pose(u)); C1,_=capsulas(c.H); b.paso(ca,C1,R,(3.4+1.1*math.sin(f*.085),-1.35+.5*math.sin(f*.13+1),.15),capa=(A,B,normales(B,F)*sg)); ca=C1; O.append(b.X.astype(np.float32).copy())
    Q|=dict(mt=np.array(O),mf=fc,mr=re.reshape(-1,3).astype(np.float32)); np.savez(p,**Q); print('guardado',round(time.time()-t0,1))
