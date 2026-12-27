# humo: simulación de fluidos 3D propia. python humo.py sim <escena> <dir> | se importa para componer
import sys,os,math,json,numpy as np
from scipy import fft; from scipy.ndimage import map_coordinates as mc, gaussian_filter as gf
f32=np.float32; FPS=24; W4=int(os.environ.get('HILOS','2'))
DOM=dict(escape=((-2.1,1.75,0.),(2.1,6.35,2.3),.040),salida=((-3.3,-7.5,0.),(3.3,5.8,2.7),.062)); NF=dict(escape=88,salida=92)
def avance(t): x=max(0,t-1.55); return 5.6*x**2
def e3(x,a,b): x=max(0,min(1,(x-a)/(b-a))); return x*x*(3-2*x)
def fuentes(v,t,rg): # (centro, radio, velocidad, densidad, fuego)
    F=[]
    if v=='escape':
        r=math.exp(-max(0,t-.35)/.30)*(t>.35)+.9*math.exp(-max(0,t-2.0)/.40)*(t>2.0); pul=.55+.45*math.sin(t*2*math.pi*9)
        for s in(-1,1):
            for j in(-1,1): F.append(((s*.440+j*.068,1.985,.236),.055,(s*.25+rg.normal(0,.45),1.6+7.5*r+pul*.8,.12+rg.normal(0,.40)),(.34*pul+2.3*r)*(t>.30)*rg.uniform(.45,1.35),(2.2*(r>.45)*(rg.random()<.8))))
    else:
        g=e3(t,.15,.5)*(1-.55*e3(t,2.4,3.4)); y=-avance(t)
        for s in(-1,1):
            for k in range(3): F.append(((s*(.97+.05*rg.normal()),1.32+y+.22+.13*k+rg.normal(0,.02),.07+.03*k),.12,(s*(.7+.5*rg.random())+rg.normal(0,.8),3.6+rg.normal(0,1.0),1.0+rg.normal(0,.5)),3.4*g,0))
        r=e3(t,.1,.3)*(1-e3(t,2.6,3.2)); 
        for s in(-1,1): F.append(((s*.44,2.02+y,.238),.085,(s*.3,4.2,.2),.7*r,(1.6 if .28<t<.42 or 1.5<t<1.64 else 0)))
    return F
def sim(v,d):
    os.makedirs(d,exist_ok=True); A,B,h=DOM[v]; A=np.array(A); n=tuple(int(round((B[i]-A[i])/h)) for i in range(3)); rg=np.random.default_rng(4); G=[np.arange(k,dtype=f32) for k in n]; I=np.stack(np.meshgrid(*G,indexing='ij')).astype(f32); X=[A[i]+(I[i]+.5)*h for i in range(3)]
    V=np.zeros((3,)+n,f32); D=np.zeros(n,f32); Q=np.zeros(n,f32); lam=sum(np.meshgrid(*[(2*np.cos(np.pi*np.arange(k)/k)-2) for k in n],indexing='ij')).astype(f32); lam[0,0,0]=1; S=3; dt=1/FPS/S; print(v,n,flush=True)
    adv=lambda q,P:mc(q,P,order=1,mode='nearest',prefilter=False).astype(f32)
    for f in range(NF[v]):
        for s in range(S):
            t=(f+s/S)/FPS; k=dt/h; Vm=V; P=(I-k*V).astype(f32); D1=adv(D,P); Pb=2*I-P; D2=D1+.5*(D-adv(D1,Pb)) # MacCormack
            D=np.where((D2<0)|(D2>D1*1.35+.02),D1,D2); Q=adv(Q,P)*.80; V=np.stack([adv(Vm[i],P) for i in range(3)]); D*=math.exp(-dt*(.42 if v=='escape' else .30)); V*=math.exp(-dt*.55)
            for c,r,u,den,fu in fuentes(v,t,rg):
                m=np.exp(-(sum((X[i]-c[i])**2 for i in range(3)))/(r*r)); D=np.maximum(D,m*den) if den>0 else D; Q=np.maximum(Q,m*fu); a=np.clip(m*1.3,0,1)*(den>0)
                for i in range(3): V[i]+=(u[i]-V[i])*a*.65
            V[2]+=dt*(1.05*np.minimum(D,1.5)+4*Q) # empuje del aire caliente
            w=[np.gradient(V[b],axis=a_)-np.gradient(V[a_2],axis=b_) for (b,a_,a_2,b_) in((2,1,1,2),(0,2,2,0),(1,0,0,1))]; w=np.stack(w); m=np.sqrt((w**2).sum(0))+1e-6; g=np.stack(np.gradient(m)); g/=np.sqrt((g**2).sum(0))+1e-5; V+=(dt*8.*np.stack([g[1]*w[2]-g[2]*w[1],g[2]*w[0]-g[0]*w[2],g[0]*w[1]-g[1]*w[0]])).astype(f32) # confina remolinos
            V[2,:,:,0]=np.maximum(V[2,:,:,0],0)
            dv=.5*sum(np.gradient(V[i],axis=i)*2 for i in range(3)); p=fft.idctn(fft.dctn(dv,type=2,workers=W4)/lam,type=2,workers=W4); gp=np.gradient(p); V-=np.stack(gp).astype(f32)
        np.savez(f'{d}/tmp.npz',D=np.clip(D*2000,0,65535).astype(np.uint16),Q=np.clip(Q*2000,0,65535).astype(np.uint16),V=V.astype(np.float16)); os.rename(f'{d}/tmp.npz',f'{d}/{f:05d}.npz'); print(f,round(float(D.sum()*h**3),4),round(float(np.abs(V).max()),1),flush=True)
if __name__=='__main__' and sys.argv[1]=='sim': sim(sys.argv[2],sys.argv[3])
def pinta(v,ds,dp,do,fs=None,W=540,H=960):
    import cv2; from leer import leer; os.makedirs(do,exist_ok=True); cv2.setNumThreads(2); A,B,h=DOM[v]; A,B=np.array(A,f32),np.array(B,f32); yy,xx=np.mgrid[0:H,0:W].astype(f32); rg=np.random.default_rng(1); jit=rg.random((H,W)).astype(f32)
    for f in fs or range(NF[v]):
        o=f'{do}/{f:05d}.npz'
        if os.path.exists(o): continue
        z=np.load(f'{ds}/{f:05d}.npz'); D=z['D'].astype(f32)/2000; Q=z['Q'].astype(f32)/2000; n=D.shape; t=f/FPS; K=4.6 if v=='escape' else 3.4
        q=json.load(open(f'{dp}/{f:05d}.json')); M=np.array(q['M'],f32); inv=np.ascontiguousarray(leer(f'{dp}/{f:05d}.exr')[...,0]).astype(f32); dist=1/np.maximum(inv,1/400)
        F=q['l']/36*H; r=np.stack([(xx+.5-W/2)/F,-(yy+.5-H/2)/F,-np.ones_like(xx)],-1); r/=np.linalg.norm(r,axis=-1,keepdims=True); r=r@M[:3,:3].T; c=M[:3,3]
        with np.errstate(divide='ignore',invalid='ignore'): a=(A-c)/r; b=(B-c)/r
        t0=np.maximum(np.nanmax(np.minimum(a,b),-1),.02); t1=np.minimum(np.nanmin(np.maximum(a,b),-1),dist)
        y,x=np.nonzero(t1>t0+.01); T=np.ones((H,W),f32); C=np.zeros((H,W,3),f32)
        if len(y):
            ys=-avance(t) if v=='salida' else 0; X,Y,Z=[A[i]+(np.arange(n[i],dtype=f32)+.5)*h for i in range(3)]; gx,gy,gz=np.meshgrid(X,Y,Z,indexing='ij')
            som=np.exp(-K*h*.55*np.cumsum(D[:,:,::-1],2)[:,:,::-1]); som=.72*som+.28*gf(som,4); lado=np.exp(-K*h*.45*np.cumsum(D,0)); ama=.07+.80*som+.26*lado
            rj=sum(1/(.10+(gx-u)**2+(gy-(1.95+ys))**2+(gz-.74)**2) for u in(-.7,-.35,0,.35,.7))/5*np.clip((gy-(1.88+ys))/.2,0,1); rj=rj*(.35+.65*np.exp(-K*h*.5*np.cumsum(D,1))); Qs=gf(Q,6); L=np.stack([ama*.80+rj*(.85 if v=='escape' else .55)+Qs*5.0,ama*.86+rj*.030+Qs*2.0,ama*.95+rj*.020+Qs*.55],-1)*(.40 if v=='escape' else .46)
            S=150; a0,b0=t0[y,x],t1[y,x]; ds_=(b0-a0)/S; R=r[y,x]; tr=np.ones(len(y),f32); col=np.zeros((len(y),3),f32); LF=[np.ascontiguousarray(L[...,k]) for k in range(3)]; vivo=gf(D,1)>.004; vivo|=gf(Q,1)>.01
            for i in range(S):
                p=(c+R*(a0+ds_*(i+jit[y,x]))[:,None]-A)/h-.5; I=np.clip(np.rint(p).astype(int),0,np.array(n)-1); ok=vivo[I[:,0],I[:,1],I[:,2]]&(tr>.004)
                if not ok.any(): continue
                pt=p[ok].T; d=np.maximum(mc(D,pt,order=1,mode='nearest'),0); e=mc(Q,pt,order=1,mode='nearest'); al=1-np.exp(-K*d*ds_[ok]); I=I[ok]; l=np.stack([mc(LF[k],pt,order=1,mode='nearest') for k in range(3)],-1)
                col[ok]+=(tr[ok]*al)[:,None]*l+(tr[ok]*ds_[ok]*np.clip(e-.12,0,2)*34)[:,None]*np.stack([np.ones_like(e),.30+.42*np.clip(e-.5,0,1),.06+.75*np.clip(e-1.0,0,1)],-1); tr[ok]*=1-al
            T[y,x]=tr; C[y,x]=col; T=cv2.GaussianBlur(T,(0,0),.8); C=cv2.GaussianBlur(C,(0,0),.8)
        np.savez_compressed(o,T=T.astype(np.float16),C=C.astype(np.float16)); print('H',f,flush=True)
if __name__=='__main__' and sys.argv[1]=='pinta': pinta(*sys.argv[2:6],fs=[int(x) for x in sys.argv[6].split(',')] if len(sys.argv)>6 else None)
