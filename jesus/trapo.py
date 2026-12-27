# simulador de tela propio (XPBD en numba): estirado, cizalla, flexión, choque con el cuerpo (campo de distancias), rozamiento y choque consigo misma
import numpy as np,time
from numba import njit
def campo(v,caras,lo,hi,h): # campo de distancias con signo de una malla, en rejilla
    from mathutils.bvhtree import BVHTree; from mathutils import Vector
    B=BVHTree.FromPolygons(np.asarray(v).tolist(),caras); n=np.ceil((np.array(hi)-np.array(lo))/h).astype(int)+1; D=np.zeros(n,np.float32); fn=B.find_nearest
    g=[lo[k]+np.arange(n[k])*h for k in range(3)]; paso=2; Dc=np.zeros([(m+1)//2+1 for m in n],np.float32)
    def d(x,y,z):
        p=Vector((x,y,z)); r,no,_,q=fn(p); return q if (p-r).dot(no)>=0 else -q
    for i in range(Dc.shape[0]):
        for j in range(Dc.shape[1]):
            for k in range(Dc.shape[2]): Dc[i,j,k]=d(lo[0]+2*i*h,lo[1]+2*j*h,lo[2]+2*k*h)
    for i in range(n[0]): # fino solo cerca de la piel
        for j in range(n[1]):
            for k in range(n[2]):
                a=Dc[i//2,j//2,k//2]
                if abs(a)<4.5*h: D[i,j,k]=d(g[0][i],g[1][j],g[2][k])
                else: D[i,j,k]=a if (i%2==0 and j%2==0 and k%2==0) else a
    return D,np.array(lo,float),h
@njit(cache=True,fastmath=True)
def _sdf(D,lo,h,x,y,z):
    a=(x-lo[0])/h; b=(y-lo[1])/h; c=(z-lo[2])/h; i=int(np.floor(a)); j=int(np.floor(b)); k=int(np.floor(c))
    if i<0 or j<0 or k<0 or i>=D.shape[0]-1 or j>=D.shape[1]-1 or k>=D.shape[2]-1: return 1.,0.,0.,1.
    u=a-i; v=b-j; w=c-k
    d000=D[i,j,k]; d100=D[i+1,j,k]; d010=D[i,j+1,k]; d110=D[i+1,j+1,k]; d001=D[i,j,k+1]; d101=D[i+1,j,k+1]; d011=D[i,j+1,k+1]; d111=D[i+1,j+1,k+1]
    d00=d000*(1-u)+d100*u; d10=d010*(1-u)+d110*u; d01=d001*(1-u)+d101*u; d11=d011*(1-u)+d111*u; d0=d00*(1-v)+d10*v; d1=d01*(1-v)+d11*v
    gx=((d100-d000)*(1-v)+(d110-d010)*v)*(1-w)+((d101-d001)*(1-v)+(d111-d011)*v)*w; gy=(d10-d00)*(1-w)+(d11-d01)*w; gz=d1-d0; n=np.sqrt(gx*gx+gy*gy+gz*gz)+1e-9; return d0*(1-w)+d1*w,gx/n,gy/n,gz/n
@njit(cache=True,fastmath=True)
def _sim(X,W,I,J,L0,co,D,lo,h,Xt,pin,grueso,roce,dmin,R0,pasos,sub,g,visc,suelo,viento):
    n=len(X); V=np.zeros_like(X); dt=1/24./sub; P=X.copy(); m=1<<17; cab=np.empty(m,np.int64); sig=np.empty(n,np.int64); cel=max(dmin,1e-4)
    for f in range(pasos):
        for s in range(sub):
            t=(f+(s+1)/sub)/pasos
            for i in range(n):
                P[i]=X[i]
                if W[i]>0:
                    r=.6+.4*np.sin(f*.23+X[i,0]*5+X[i,2]*3)
                    for k in range(3): V[i,k]=(V[i,k]+(g[k]+viento[k]*r)*dt)*(1-visc*dt); X[i,k]+=V[i,k]*dt
            for c_ in range(2*len(I)):
                c=c_ if c_<len(I) else 2*len(I)-1-c_
                i=I[c]; j=J[c]; w=W[i]+W[j]
                if w==0: continue
                dx=X[i,0]-X[j,0]; dy=X[i,1]-X[j,1]; dz=X[i,2]-X[j,2]; l=np.sqrt(dx*dx+dy*dy+dz*dz)+1e-12; q=-(l-L0[c])/(w+co[c]/(dt*dt))/l; X[i,0]+=W[i]*q*dx; X[i,1]+=W[i]*q*dy; X[i,2]+=W[i]*q*dz; X[j,0]-=W[j]*q*dx; X[j,1]-=W[j]*q*dy; X[j,2]-=W[j]*q*dz
            if dmin>0 and s%2==0: # choque consigo misma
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
                                            if r0>(1.6*dmin)**2:
                                                w=W[i]+W[j]
                                                if w>0:
                                                    l=np.sqrt(l2); q=(dmin-l)/l/w*.6
                                                    X[i,0]+=W[i]*q*dx; X[i,1]+=W[i]*q*dy; X[i,2]+=W[i]*q*dz; X[j,0]-=W[j]*q*dx; X[j,1]-=W[j]*q*dy; X[j,2]-=W[j]*q*dz
                                                    for k in range(3): # rozamiento entre capas
                                                        u=(X[i,k]-P[i,k])-(X[j,k]-P[j,k]); X[i,k]-=.10*u*W[i]/w; X[j,k]+=.10*u*W[j]/w
                                    j=sig[j]
            for i in range(n):
                if W[i]==0:
                    if pin[i]>0:
                        for k in range(3): X[i,k]=X[i,k]+(Xt[i,k]-X[i,k])*min(1.,1./(sub*3))
                    continue
                d,nx,ny,nz=_sdf(D,lo,h,X[i,0],X[i,1],X[i,2]); e=grueso-d
                if e>0:
                    e=min(e,.02); X[i,0]+=nx*e; X[i,1]+=ny*e; X[i,2]+=nz*e; tx=X[i,0]-P[i,0]; ty=X[i,1]-P[i,1]; tz=X[i,2]-P[i,2]; q=tx*nx+ty*ny+tz*nz; tx-=q*nx; ty-=q*ny; tz-=q*nz; T=np.sqrt(tx*tx+ty*ty+tz*tz)+1e-12; k_=min(1.,roce*e/T+.02); X[i,0]-=tx*k_; X[i,1]-=ty*k_; X[i,2]-=tz*k_
                if X[i,2]<suelo+grueso: X[i,2]=suelo+grueso; X[i,0]-=(X[i,0]-P[i,0])*.6; X[i,1]-=(X[i,1]-P[i,1])*.6
                for k in range(3): V[i,k]=(X[i,k]-P[i,k])/dt
                v=np.sqrt(V[i,0]**2+V[i,1]**2+V[i,2]**2)
                if v>2.5: V[i]*=2.5/v
    return X
def enlaces(nv,nu,reposo,cerrada=False,flex=2e-4,ciz=2e-6,est=1e-9):
    """malla de rejilla nv filas x nu columnas; 'reposo' (nv,nu,3) da las longitudes naturales"""
    ix=np.arange(nv*nu).reshape(nv,nu); R=np.asarray(reposo,float).reshape(-1,3); A=[]
    def p(a,b,c): A.append((a.ravel(),b.ravel(),c))
    if cerrada: r1=np.roll(ix,-1,1); r2=np.roll(ix,-2,1); p(ix,r1,est); p(ix,r2,flex); p(ix[:-1],r1[1:],ciz); p(r1[:-1],ix[1:],ciz)
    else: p(ix[:,:-1],ix[:,1:],est); p(ix[:,:-2],ix[:,2:],flex); p(ix[:-1,:-1],ix[1:,1:],ciz); p(ix[:-1,1:],ix[1:,:-1],ciz)
    p(ix[:-1],ix[1:],est); p(ix[:-2],ix[2:],flex); I=np.concatenate([a for a,_,_ in A]); J=np.concatenate([b for _,b,_ in A]); co=np.concatenate([np.full(len(a),c) for a,_,c in A]); return I,J,np.linalg.norm(R[I]-R[J],axis=1),co
def cae(X,enl,sdf,pin=None,destino=None,pasos=60,sub=24,grueso=.004,roce=.5,dmin=.0045,visc=1.2,g=(0,0,-9.8),suelo=-9.,viento=(0,0,0),reposo=None):
    I,J,L0,co=enl; X=np.array(X,float).reshape(-1,3); n=len(X); W=np.ones(n); p=np.zeros(n) if pin is None else np.asarray(pin,float).ravel(); W[p>0]=0; Xt=X.copy() if destino is None else np.array(destino,float).reshape(-1,3); D,lo,h=sdf; R0=X.copy() if reposo is None else np.asarray(reposo,float).reshape(-1,3)
    return _sim(X,W,I.astype(np.int64),J.astype(np.int64),L0,co,D,lo,h,Xt,p,grueso,roce,dmin,R0,pasos,sub,np.array(g,float),visc,suelo,np.array(viento,float))
