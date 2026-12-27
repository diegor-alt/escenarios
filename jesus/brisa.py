# tela en movimiento: igual que trapo.py, pero conserva la velocidad entre fotogramas, sopla el viento según hacia dónde mira cada trozo y los brazos (cápsulas) se mueven
import numpy as np
from numba import njit
from trapo import _sdf,campo
@njit(cache=True,fastmath=True)
def _paso(X,V,W,I,J,L0,co,T,D,lo,h,C0,C1,RC,Xt,grueso,roce,dmin,R0,sub,g,visc,suelo,w0,fase,kv,nn,TA,TB,TN,tc,ts,tcel,tg):
    n=len(X); dt=1/24./sub; P=X.copy(); m=1<<17; cab=np.empty(m,np.int64); sig=np.empty(n,np.int64); cel=max(dmin,1e-4); N=np.zeros_like(X); nc=len(C0)
    for a in range(len(T)): # normales por punto
        i,j,k=T[a,0],T[a,1],T[a,2]; ux=X[j,0]-X[i,0]; uy=X[j,1]-X[i,1]; uz=X[j,2]-X[i,2]; vx=X[k,0]-X[i,0]; vy=X[k,1]-X[i,1]; vz=X[k,2]-X[i,2]; x=uy*vz-uz*vy; y=uz*vx-ux*vz; z=ux*vy-uy*vx
        for q in(i,j,k): N[q,0]+=x; N[q,1]+=y; N[q,2]+=z
    for i in range(n): l=np.sqrt(N[i,0]**2+N[i,1]**2+N[i,2]**2)+1e-12; N[i,0]/=l; N[i,1]/=l; N[i,2]/=l
    for s in range(sub):
        t=(s+1)/sub
        for i in range(n):
            P[i]=X[i]
            if W[i]>0:
                r=.62+.38*np.sin(fase*.9+X[i,0]*2.1+X[i,2]*1.7)+.22*np.sin(fase*2.3+X[i,0]*6.+X[i,2]*4.3+X[i,1]*3.); q=0.
                for k in range(3): q+=(w0[k]*r-V[i,k])*N[i,k]
                q=max(-6.,min(6.,q))*kv
                for k in range(3): V[i,k]=(V[i,k]+(g[k]+q*N[i,k])*dt)*(1-visc*dt); X[i,k]+=V[i,k]*dt
            else:
                for k in range(3): X[i,k]+=(Xt[i,k]-X[i,k])*min(1.,2./(sub*nn))
        for c_ in range(2*len(I)):
            c=c_ if c_<len(I) else 2*len(I)-1-c_; i=I[c]; j=J[c]; w=W[i]+W[j]
            if w==0: continue
            dx=X[i,0]-X[j,0]; dy=X[i,1]-X[j,1]; dz=X[i,2]-X[j,2]; l=np.sqrt(dx*dx+dy*dy+dz*dz)+1e-12; q=-(l-L0[c])/(w+co[c]/(dt*dt))/l; X[i,0]+=W[i]*q*dx; X[i,1]+=W[i]*q*dy; X[i,2]+=W[i]*q*dz; X[j,0]-=W[j]*q*dx; X[j,1]-=W[j]*q*dy; X[j,2]-=W[j]*q*dz
        if dmin>0 and s%2==0:
            cab[:]=-1
            for i in range(n): a=int(np.floor(X[i,0]/cel)); b=int(np.floor(X[i,1]/cel)); c=int(np.floor(X[i,2]/cel)); q_=((a*73856093)^(b*19349663)^(c*83492791))&(m-1); sig[i]=cab[q_]; cab[q_]=i
            for i in range(n):
                a=int(np.floor(X[i,0]/cel)); b=int(np.floor(X[i,1]/cel)); c=int(np.floor(X[i,2]/cel))
                for aa in range(a-1,a+2):
                    for bb in range(b-1,b+2):
                        for cc in range(c-1,c+2):
                            j=cab[((aa*73856093)^(bb*19349663)^(cc*83492791))&(m-1)]
                            while j>=0:
                                if j>i:
                                    dx=X[i,0]-X[j,0]; dy=X[i,1]-X[j,1]; dz=X[i,2]-X[j,2]; l2=dx*dx+dy*dy+dz*dz
                                    if l2<dmin*dmin and l2>1e-14:
                                        r0=(R0[i,0]-R0[j,0])**2+(R0[i,1]-R0[j,1])**2+(R0[i,2]-R0[j,2])**2
                                        if r0>(1.7*dmin)**2:
                                            w=W[i]+W[j]
                                            if w>0:
                                                l=np.sqrt(l2); q=(dmin-l)/l/w*.6
                                                X[i,0]+=W[i]*q*dx; X[i,1]+=W[i]*q*dy; X[i,2]+=W[i]*q*dz; X[j,0]-=W[j]*q*dx; X[j,1]-=W[j]*q*dy; X[j,2]-=W[j]*q*dz
                                                for k in range(3): u=(X[i,k]-P[i,k])-(X[j,k]-P[j,k]); X[i,k]-=.10*u*W[i]/w; X[j,k]+=.10*u*W[j]/w
                                j=sig[j]
        for i in range(n):
            if W[i]==0: continue
            d,nx,ny,nz=_sdf(D,lo,h,X[i,0],X[i,1],X[i,2]); e=grueso-d
            if e>0:
                e=min(e,.02); X[i,0]+=nx*e; X[i,1]+=ny*e; X[i,2]+=nz*e; tx=X[i,0]-P[i,0]; ty=X[i,1]-P[i,1]; tz=X[i,2]-P[i,2]; q=tx*nx+ty*ny+tz*nz; tx-=q*nx; ty-=q*ny; tz-=q*nz; T_=np.sqrt(tx*tx+ty*ty+tz*tz)+1e-12; k_=min(1.,roce*e/T_+.02); X[i,0]-=tx*k_; X[i,1]-=ty*k_; X[i,2]-=tz*k_
            for c in range(nc): # brazos
                ax=C0[c,0]+(C1[c,0]-C0[c,0])*t; ay=C0[c,1]+(C1[c,1]-C0[c,1])*t; az=C0[c,2]+(C1[c,2]-C0[c,2])*t; bx=C0[c,3]+(C1[c,3]-C0[c,3])*t-ax; by=C0[c,4]+(C1[c,4]-C0[c,4])*t-ay; bz=C0[c,5]+(C1[c,5]-C0[c,5])*t-az
                x=X[i,0]-ax; y=X[i,1]-ay; z=X[i,2]-az; u=max(0.,min(1.,(x*bx+y*by+z*bz)/(bx*bx+by*by+bz*bz))); x-=u*bx; y-=u*by; z-=u*bz; l=np.sqrt(x*x+y*y+z*z)+1e-9; e=grueso+RC[c,0]*(1-u)+RC[c,1]*u-l
                if e>0:
                    e=min(e,.03); x/=l; y/=l; z/=l; X[i,0]+=x*e; X[i,1]+=y*e; X[i,2]+=z*e
                    mx=((C1[c,0]-C0[c,0])*(1-u)+(C1[c,3]-C0[c,3])*u)/sub; my=((C1[c,1]-C0[c,1])*(1-u)+(C1[c,4]-C0[c,4])*u)/sub; mz=((C1[c,2]-C0[c,2])*(1-u)+(C1[c,5]-C0[c,5])*u)/sub
                    tx=X[i,0]-P[i,0]-mx; ty=X[i,1]-P[i,1]-my; tz=X[i,2]-P[i,2]-mz; q=tx*x+ty*y+tz*z; tx-=q*x; ty-=q*y; tz-=q*z; T_=np.sqrt(tx*tx+ty*ty+tz*tz)+1e-12; k_=min(1.,roce*e/T_+.03); X[i,0]-=tx*k_; X[i,1]-=ty*k_; X[i,2]-=tz*k_
            if len(TA)>0: # otra tela debajo, también en movimiento: punto contra el plano de su vértice más cercano
                a=int(np.floor(X[i,0]/tcel)); b=int(np.floor(X[i,1]/tcel)); c=int(np.floor(X[i,2]/tcel)); bd=1e9; bj=-1
                for aa in range(a-1,a+2):
                    for bb in range(b-1,b+2):
                        for cc in range(c-1,c+2):
                            j=tc[((aa*73856093)^(bb*19349663)^(cc*83492791))&(len(tc)-1)]
                            while j>=0:
                                x=X[i,0]-TA[j,0]-(TB[j,0]-TA[j,0])*t; y=X[i,1]-TA[j,1]-(TB[j,1]-TA[j,1])*t; z=X[i,2]-TA[j,2]-(TB[j,2]-TA[j,2])*t; d=x*x+y*y+z*z
                                if d<bd: bd=d; bj=j
                                j=ts[j]
                if bj>=0 and bd<.034**2:
                    j=bj; x=TN[j,0]; y=TN[j,1]; z=TN[j,2]; e=tg-((X[i,0]-TA[j,0]-(TB[j,0]-TA[j,0])*t)*x+(X[i,1]-TA[j,1]-(TB[j,1]-TA[j,1])*t)*y+(X[i,2]-TA[j,2]-(TB[j,2]-TA[j,2])*t)*z)
                    if e>0:
                        e=min(e,.02); X[i,0]+=x*e; X[i,1]+=y*e; X[i,2]+=z*e; tx=X[i,0]-P[i,0]-(TB[j,0]-TA[j,0])/sub; ty=X[i,1]-P[i,1]-(TB[j,1]-TA[j,1])/sub; tz=X[i,2]-P[i,2]-(TB[j,2]-TA[j,2])/sub; q=tx*x+ty*y+tz*z; tx-=q*x; ty-=q*y; tz-=q*z; T_=np.sqrt(tx*tx+ty*ty+tz*tz)+1e-12; k_=min(1.,.8*e/T_+.06); X[i,0]-=tx*k_; X[i,1]-=ty*k_; X[i,2]-=tz*k_
            if X[i,2]<suelo+grueso: X[i,2]=suelo+grueso; X[i,0]-=(X[i,0]-P[i,0])*.6; X[i,1]-=(X[i,1]-P[i,1])*.6
            for k in range(3): V[i,k]=(X[i,k]-P[i,k])/dt
            v=np.sqrt(V[i,0]**2+V[i,1]**2+V[i,2]**2)
            if v>3.: 
                for k in range(3): V[i,k]*=3./v
def une_tri(F,R,flex=2e-3,est=1e-9,flecha=None): # enlaces de una malla de triángulos cualquiera: aristas + flexión entre vértices opuestos
    F=np.asarray(F); R=np.asarray(R,float); E=np.concatenate([F[:,[0,1,2]],F[:,[1,2,0]],F[:,[2,0,1]]]); a=np.sort(E[:,:2],1); k=a[:,0].astype(np.int64)*len(R)+a[:,1]; o=np.argsort(k,kind='stable'); k=k[o]; op=E[o,2]; a=a[o]; u=np.r_[True,k[1:]!=k[:-1]]; A=a[u]; do=np.flatnonzero(~u); B=np.stack([op[do-1],op[do]],1); B=B[B[:,0]!=B[:,1]]; I=np.r_[A[:,0],B[:,0]]; J=np.r_[A[:,1],B[:,1]]; co=np.r_[np.full(len(A),est),np.full(len(B),flex)]
    g=np.random.default_rng(1); q=g.permutation(len(I)); I,J,co=I[q],J[q],co[q]; o=np.argsort(np.minimum(I,J)//64,kind='stable'); I,J,co=I[o],J[o],co[o]; return I.astype(np.int64),J.astype(np.int64),np.linalg.norm(R[I]-R[J],axis=1),co
@njit(cache=True)
def _tabla(h,m):
    cab=np.full(m,-1); sig=np.full(len(h),-1)
    for i in range(len(h)): sig[i]=cab[h[i]]; cab[h[i]]=i
    return cab,sig
def tabla(A,cel,m=1<<16): c=np.floor(A/cel).astype(np.int64); return _tabla(((c[:,0]*73856093)^(c[:,1]*19349663)^(c[:,2]*83492791))&(m-1),m)
def normales(V,F):
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; n=np.cross(b-a,c-a); N=np.zeros_like(V); [np.add.at(N,F[:,k],n) for k in range(3)]; return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
class Brisa:
    def __init__(s,X,enl,T,sdf,W=None,grueso=.008,roce=.45,dmin=.0085,sub=20,visc=1.,g=(0,0,-9.8),suelo=-9.,kv=1.6,reposo=None):
        s.X=np.array(X,float); s.V=np.zeros_like(s.X); s.W=np.ones(len(s.X)) if W is None else np.asarray(W,float); s.enl=enl; s.T=np.asarray(T,np.int64); s.sdf=sdf; s.p=(grueso,roce,dmin); s.R0=np.asarray(X if reposo is None else reposo,float); s.sub=sub; s.g=np.array(g,float); s.visc=visc; s.suelo=suelo; s.kv=kv; s.f=0
    def paso(s,C0,C1,RC,viento,Xt=None,visc=None,nn=3.,capa=None,tg=.0075):
        I,J,L0,co=s.enl; D,lo,h=s.sdf; z=np.zeros((0,3)); TA,TB,TN=(z,z,z) if capa is None else capa; tc,ts=tabla(TA,.017) if len(TA) else (np.zeros(1,np.int64),np.zeros(1,np.int64)); _paso(s.X,s.V,s.W,I,J,L0,co,s.T,D,lo,h,np.asarray(C0,float),np.asarray(C1,float),np.asarray(RC,float),s.X if Xt is None else np.asarray(Xt,float),s.p[0],s.p[1],s.p[2],s.R0,s.sub,s.g,s.visc if visc is None else visc,s.suelo,np.array(viento,float),s.f/24.,s.kv,nn,TA,TB,TN,tc,ts,.017,tg); s.f+=1; return s.X
