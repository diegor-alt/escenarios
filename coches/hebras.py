# hebras de humo: partículas arrastradas por la simulación. python hebras.py mueve <escena> <sim> <dir> | pinta <escena> <sim> <partículas> <prof> <salida> [f,..]
import sys,os,math,json,numpy as np,cv2
from numba import njit,prange,set_num_threads
from humo import DOM,NF,FPS,avance,e3,gf,mc; from leer import leer
f32=np.float32; set_num_threads(int(os.environ.get('HILOS','2'))); FM=dict(fastmath=True,parallel=True,cache=True)
@njit(**FM)
def tri(F,P,A,h,out): # F (3,nx,ny,nz) en metros
    nx,ny,nz=F.shape[1:]
    for i in prange(P.shape[0]):
        x=min(max((P[i,0]-A[0])/h-.5,0.),nx-1.001); y=min(max((P[i,1]-A[1])/h-.5,0.),ny-1.001); z=min(max((P[i,2]-A[2])/h-.5,0.),nz-1.001); a,b,c=int(x),int(y),int(z); x-=a; y-=b; z-=c
        for k in range(3): out[i,k]=((F[k,a,b,c]*(1-x)+F[k,a+1,b,c]*x)*(1-y)+(F[k,a,b+1,c]*(1-x)+F[k,a+1,b+1,c]*x)*y)*(1-z)+((F[k,a,b,c+1]*(1-x)+F[k,a+1,b,c+1]*x)*(1-y)+(F[k,a,b+1,c+1]*(1-x)+F[k,a+1,b+1,c+1]*x)*y)*z
@njit(**FM)
def turb(T,P,s,am,ox,oy,oz,out): # ruido rotacional periódico
    n=T.shape[1]
    for i in prange(P.shape[0]):
        x=P[i,0]*s+ox; y=P[i,1]*s+oy; z=P[i,2]*s+oz; a,b,c=math.floor(x),math.floor(y),math.floor(z); x-=a; y-=b; z-=c; a%=n; b%=n; c%=n; d,e,f=(a+1)%n,(b+1)%n,(c+1)%n; q=am[i]
        for k in range(3): out[i,k]+=q*(((T[k,a,b,c]*(1-x)+T[k,d,b,c]*x)*(1-y)+(T[k,a,e,c]*(1-x)+T[k,d,e,c]*x)*y)*(1-z)+((T[k,a,b,f]*(1-x)+T[k,d,b,f]*x)*(1-y)+(T[k,a,e,f]*(1-x)+T[k,d,e,f]*x)*y)*z)
@njit(fastmath=True,cache=True)
def splat(P,G,L,R,c,F,W,H,inv,D,C):
    for i in range(P.shape[0]):
        x=P[i,0]-c[0]; y=P[i,1]-c[1]; z=P[i,2]-c[2]; u=x*R[0,0]+y*R[1,0]+z*R[2,0]; v=x*R[0,1]+y*R[1,1]+z*R[2,1]; w=-(x*R[0,2]+y*R[1,2]+z*R[2,2])
        if w<.12: continue
        px=u/w*F+W*.5-.5; py=-v/w*F+H*.5-.5
        if px<0 or py<0 or px>=W-1.01 or py>=H-1.01: continue
        a,b=int(px),int(py); d=math.sqrt(x*x+y*y+z*z)
        if inv[b,a]*d>1.004: continue
        px-=a; py-=b; g=G[i]/(w*w)*min(1.,max(0.,(w-.15)/.5))
        for j in range(2):
            for k in range(2):
                q=g*(py if j else 1-py)*(px if k else 1-px); D[b+j,a+k]+=q
                for m in range(3): C[b+j,a+k,m]+=q*L[i,m]
def rizo(n=48,sd=2): # campo rotacional suave periódico
    q=np.random.default_rng(sd); k=np.fft.fftfreq(n)*n; K=np.stack(np.meshgrid(k,k,k,indexing='ij')); m=np.sqrt((K**2).sum(0)); w=np.exp(-((m-n/7.)/(n/14.))**2); A=[np.fft.fftn(q.normal(0,1,(n,)*3))*w for _ in range(3)]
    V=np.stack([np.fft.ifftn(1j*(K[(i+1)%3]*A[(i+2)%3]-K[(i+2)%3]*A[(i+1)%3])).real for i in range(3)]); return (V/V.std()).astype(f32)
def mueve(v,ds,do):
    os.makedirs(do,exist_ok=True); A,B,h=DOM[v]; A=np.array(A,f32); T=rizo(); q=np.random.default_rng(3); P=np.zeros((0,3),f32); g=np.zeros(0,f32); nac=np.zeros(0,f32); S=4; dt=1/FPS/S
    for f in range(NF[v]):
        z=np.load(f'{ds}/{f:05d}.npz'); V=z['V'].astype(f32)
        for s in range(S):
            t=(f+s/S)/FPS; N=[]; M=[]
            if v=='escape':
                r=math.exp(-max(0,t-.35)/.30)*(t>.35)+.9*math.exp(-max(0,t-2.0)/.40)*(t>2.0); pul=.55+.45*math.sin(t*2*math.pi*9); k=int(5200*(t>.30)); den=.22*pul+1.35*r
                for a in(-1,1):
                    for j in(-1,1): th=q.random(k)*6.283; ra=.044*np.sqrt(np.where(q.random(k)<.72,.80+.20*q.random(k),q.random(k))); lob=(1+.6*np.sin(th*3+t*37+a+j)*np.sin(th*5-t*51)).clip(.05); N.append(np.stack([a*.440+j*.068+ra*np.cos(th),1.965+q.random(k)*.05+0*th,.236+ra*np.sin(th)],1)); M.append(den*lob)
            else:
                e=e3(t,.15,.5)*(1-.6*e3(t,2.4,3.4)); y=-avance(t); k=int(9500*(e>.01))
                for a in(-1,1): u=q.random(k); xx=q.random(k)-.5; N.append(np.stack([a*(.97+xx*.24),1.32+y+.05+u*.42,.012+u*u*.20+.03*np.abs(q.normal(0,1,k))],1)); M.append(e*1.5*(1+.8*np.sin(xx*46+t*20)*np.sin(u*13-t*31)).clip(.05))
            if N and len(N[0]): n=np.concatenate(N).astype(f32); P=np.concatenate([P,n]); g=np.concatenate([g,np.concatenate(M).astype(f32)]); nac=np.concatenate([nac,np.full(len(n),t,f32)])
            if len(P)==0: continue
            U=np.empty_like(P); tri(V,P,A,h,U); ve=np.sqrt((U**2).sum(1)); ed=np.clip((t-nac)/.10,0,1); am=(.08+.13*ve)*ed; turb(T,P,48/1.10,am,t*3.1,7.3,t*1.7,U); turb(T,P,48/.42,am*.62,3.,t*5.3,1.1,U); turb(T,P,48/.17,am*.34,t*6.,.7,t*4.,U); P=P+U*dt; P[:,2]=np.maximum(P[:,2],.004+0*P[:,2])
        ed=(f+1)/FPS-nac; ok=(ed<2.6)&(P[:,0]>A[0])&(P[:,0]<B[0])&(P[:,1]>A[1])&(P[:,1]<B[1])&(P[:,2]<B[2]); P,g,nac=P[ok],g[ok],nac[ok]
        np.savez(f'{do}/tmp.npz',P=((P-A)/(np.array(B)-A)*65535).astype(np.uint16),g=g.astype(np.float16),e=((f+1)/FPS-nac).astype(np.float16)); os.rename(f'{do}/tmp.npz',f'{do}/{f:05d}.npz'); print(f,len(P),flush=True)
def pinta(v,ds,dh,dp,do,fs=None,W=720,H=1280):
    os.makedirs(do,exist_ok=True); A,B,h=DOM[v]; A,B=np.array(A,f32),np.array(B,f32); cv2.setNumThreads(2)
    for f in fs or range(NF[v]):
        o=f'{do}/{f:05d}.npz'
        if os.path.exists(o): continue
        a=np.load(f'{dh}/{f:05d}.npz'); P=(a['P'].astype(f32)/65535*(B-A)+A).astype(f32); ed=a['e'].astype(f32); g=a['g'].astype(f32); t=f/FPS; T_=np.ones((H,W),f32); C_=np.zeros((H,W,3),f32)
        if len(P):
            n=np.load(f'{ds}/{f:05d}.npz')['Q'].shape; hh=h*1.; ix=tuple(np.clip(((P[:,i]-A[i])/hh).astype(int),0,n[i]-1) for i in range(3)); vida=np.exp(-ed/(1.1 if v=='escape' else 1.5))*np.clip((2.6-ed)/.5,0,1); mp=(.36e-7 if v=='escape' else 2.0e-7); G=g*vida
            D=np.zeros(n,f32); np.add.at(D,ix,G*mp/hh**3); D=gf(D,.8); ys=-avance(t) if v=='salida' else 0; X=[A[i]+(np.arange(n[i],dtype=f32)+.5)*h for i in range(3)]; gx,gy,gz=np.meshgrid(*X,indexing='ij'); K=26. if v=='escape' else 15.
            som=np.exp(-K*h*.7*np.cumsum(D[:,:,::-1],2)[:,:,::-1]); lado=np.exp(-K*h*.6*np.cumsum(D,0)); rj=sum(1/(.09+(gx-u)**2+(gy-(1.95+ys))**2+(gz-.74)**2) for u in(-.7,-.35,0,.35,.7))/5*np.clip((gy-(1.88+ys))/.2,0,1)*(.3+.7*np.exp(-K*h*.6*np.cumsum(D,1)))
            Q=gf(np.load(f'{ds}/{f:05d}.npz')['Q'].astype(f32)/2000,1.2); am=.03+.78*som**1.5+.34*lado**1.5; r_=.15 if v=='escape' else .16; L=(np.stack([am*.86+rj*r_,am*.92+rj*.03*r_,am*1.0+rj*.02*r_],0)*.52+np.stack([Q*3.2,Q*1.25,Q*.35],0)).astype(f32); l=np.empty((len(P),3),f32); tri(L,P,A,h,l)
            q=json.load(open(f'{dp}/{f:05d}.json')); M=np.array(q['M'],f32); inv=cv2.resize(np.ascontiguousarray(leer(f'{dp}/{f:05d}.exr')[...,0]).astype(f32),(W,H),interpolation=cv2.INTER_LINEAR); F=q['l']/36*H
            # nitidez según cuántas partículas hay alrededor de cada una: mucho humo -> hebras finas; poco -> velo suave. Cada partícula lleva su propio tamaño, así no quedan cercos
            z0=np.zeros((H,W,3),f32); N2=np.zeros((H,W),f32); rel=(P-M[:3,3])@M[:3,:3]; w=np.maximum(-rel[:,2],.12); splat(P,(w**2).astype(f32),l,M[:3,:3],M[:3,3],F,W,H,inv,N2,z0); n5=cv2.GaussianBlur(N2,(0,0),7.)
            px=np.clip(rel[:,0]/w*F+W/2,0,W-1).astype(int); py=np.clip(H/2-rel[:,1]/w*F,0,H-1).astype(int); rg=np.random.default_rng(1); ps=np.log2(np.sqrt(13./np.maximum(n5[py,px],1e-4))/1.3).clip(0,3.3); lv=np.clip(np.floor(ps+rg.random(len(P))),0,4).astype(int); D3=np.zeros((H,W),f32); C3=np.zeros((H,W,3),f32)
            for i,sg in enumerate((1.3,2.6,5.2,10.5,21.)):
                m_=lv==i
                if m_.any(): d_=np.zeros((H,W),f32); c_=np.zeros((H,W,3),f32); splat(P[m_],(G[m_]*mp*F*F).astype(f32),l[m_],M[:3,:3],M[:3,3],F,W,H,inv,d_,c_); D3+=cv2.GaussianBlur(d_,(0,0),sg); C3+=cv2.GaussianBlur(c_,(0,0),sg)
            tau=K*D3; al=1-np.exp(-tau); T_=1-al; C_=C3/np.maximum(D3,1e-9)[...,None]*al[...,None]
        # llamarada: volumen emisivo
        z=np.load(f'{ds}/{f:05d}.npz')['Q'].astype(f32)/2000
        if z.max()>.05:
            I=np.argwhere(z>.03); q=json.load(open(f'{dp}/{f:05d}.json')); M=np.array(q['M'],f32); rg=np.random.default_rng(f); m=160; w=np.repeat(z[tuple(I.T)],m); p=(np.repeat(I,m,0)+rg.random((len(I)*m,3)))*h+A; p=p.astype(f32); u=np.zeros_like(p); turb(rizo(),p,48/.30,np.full(len(p),.030,f32),t*40,0.,t*23,u); turb(rizo(sd=9),p,48/.11,np.full(len(p),.013,f32),t*70,0.,t*33,u); p+=u; w=mc(z,((p-A)/h-.5).T,order=1)*1.; inv=cv2.resize(np.ascontiguousarray(leer(f'{dp}/{f:05d}.exr')[...,0]).astype(f32),(W,H)); F=q['l']/36*H; co=np.stack([np.ones_like(w),.26+.50*np.clip(w-.45,0,1),.05+.9*np.clip(w-.9,0,1)],1).astype(f32); E=np.zeros((H,W,3),f32); splat(p,(np.clip(w-.10,0,2)**1.3*h**3/m*F*F).astype(f32),co,M[:3,:3],M[:3,3],F,W,H,inv,np.zeros((H,W),f32),E); C_=C_+cv2.GaussianBlur(E,(0,0),3.2)*30
        np.savez_compressed(o,T=T_.astype(np.float16),C=np.clip(C_,0,60).astype(np.float16)); print('H',f,flush=True)
if __name__=='__main__':
    m,a=sys.argv[1],sys.argv[2:]
    if m=='mueve': mueve(*a[:3])
    else: pinta(*a[:5],fs=[int(x) for x in a[5].split(',')] if len(a)>5 else None)
