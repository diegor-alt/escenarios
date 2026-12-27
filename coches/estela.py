# cielo de «pisa y no sueltes» dibujado aparte: estrellas que se estiran en estelas, con aberración y Doppler relativistas de verdad
import numpy as np,cv2,math,os,json
from numba import njit
f32=np.float32; C_KMH=1079252848.; TB=9.6; END=23.
VEL=[(0,120),(3,240),(5.5,420),(7.85,1235),(9.6,9000),(11.4,40270),(13.8,300000),(16,2.0e7),(18.4,4.0e8),(20.4,1079252848)] # la misma curva que el contador
def beta(t):
    P=VEL
    if t>=P[-1][0]: return .9995
    for (a,u),(b,w) in zip(P,P[1:]):
        if t<=b: return min(.9995,math.exp(math.log(u)+(math.log(w)-math.log(u))*max(0,(t-a)/(b-a)))/C_KMH)
def lin(p,t):
    if t<=p[0][0]: return p[0][1]
    for (a,u),(b,v) in zip(p,p[1:]):
        if t<=b: s=(t-a)/(b-a); s=s*s*(3-2*s); return u+(v-u)*s
    return p[-1][1]
VR=[(13.7,0.),(14.6,14.),(15.8,140.),(17.2,520.),(18.8,1300.),(20.6,3200.),(END,3200.)] # velocidad de las estrellas cercanas, unidades/s
_q=np.arange(0,END+.1,1/240); _D=np.concatenate([[0],np.cumsum([lin(VR,x)/240 for x in _q])])
def dist(t): return float(np.interp(t,np.append(_q,_q[-1]+1/240),_D))
Y0,Y1=-3400.,700.
def color(T): # color aproximado de un cuerpo negro (K) en lineal, RGB
    x=np.clip(T,900,40000)/100; r=np.where(x<=66,1.,np.clip(1.2929*(np.maximum(x-60,1e-3))**-.1332,0,1)); g=np.where(x<=66,np.clip(.3901*np.log(x)-.6318,0,1),np.clip(1.1299*(np.maximum(x-60,1e-3))**-.0755,0,1)); b=np.where(x>=66,1.,np.where(x<=19,0.,np.clip(.5432*np.log(np.maximum(x-10,1e-3))-1.1962,0,1))); return np.stack([r,g,b],-1)**2.2
def _campo():
    q=np.random.default_rng(5); n,nv=9000,15000; d=q.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); a=q.uniform(0,2*np.pi,nv); h=np.radians(q.normal(0,6.,nv)*(1+.5*np.sin(a*2+.6))); ax=np.array([.42,.55,.72]); ax/=np.linalg.norm(ax); u=np.cross(ax,[1,0,0]); u/=np.linalg.norm(u); w=np.cross(ax,u); dv=np.cos(h)[:,None]*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*w)+np.sin(h)[:,None]*ax
    d=np.concatenate([d,dv]); m=np.concatenate([(q.pareto(1.35,n)+.16).clip(0,26),q.uniform(.03,.17,nv)]); T=np.concatenate([q.choice([3600,4800,5900,7600,10500,15000],n,p=[.16,.2,.22,.2,.14,.08])*q.uniform(.9,1.1,n),q.uniform(4200,7200,nv)]); return d.astype(f32),m.astype(f32),T.astype(f32)
def _cerca():
    q=np.random.default_rng(11); n=9000; a=q.uniform(0,2*np.pi,n); r=3.9+(170-3.9)*q.random(n)**1.75; return np.stack([r*np.cos(a),q.uniform(0,1,n),r*np.sin(a)],1).astype(f32),(q.pareto(1.6,n)+.25).clip(0,9).astype(f32),(q.choice([4200,5600,7200,9800,14000],n,p=[.16,.22,.26,.22,.14])*q.uniform(.9,1.1,n)).astype(f32)
S0=_campo(); S1=_cerca()
@njit(fastmath=True,cache=True)
def puntos(X,Y,L,sg,inv,O):
    H,W=inv.shape
    for i in range(X.shape[0]):
        s=sg[i]; r=int(math.ceil(3*s)); a=int(round(X[i])); b=int(round(Y[i])); k=1/(2*s*s); n=1/(6.2832*s*s)
        for y in range(max(0,b-r),min(H,b+r+1)):
            for x in range(max(0,a-r),min(W,a+r+1)):
                if inv[y,x]>1e-5: continue
                g=math.exp(-((x-X[i])**2+(y-Y[i])**2)*k)*n
                O[y,x,0]+=g*L[i,0]; O[y,x,1]+=g*L[i,1]; O[y,x,2]+=g*L[i,2]
@njit(fastmath=True,cache=True)
def tramos(P,A,D,L,sg,inv,O): # polilíneas proyectadas P(n,k,2), brillo A(n,k), distancia D(n,k); sección gaussiana
    H,W=inv.shape
    for i in range(P.shape[0]):
        for j in range(P.shape[1]-1):
            if D[i,j]<=0 or D[i,j+1]<=0: continue
            x0,y0,x1,y1=P[i,j,0],P[i,j,1],P[i,j+1,0],P[i,j+1,1]; s0,s1=sg[i,j],sg[i,j+1]; m=3*max(s0,s1)+1
            if max(x0,x1)<-m or max(y0,y1)<-m or min(x0,x1)>W+m or min(y0,y1)>H+m: continue
            dx,dy=x1-x0,y1-y0; l2=dx*dx+dy*dy
            if l2<1e-8: continue
            l=math.sqrt(l2); ho=abs(dx)>=abs(dy)
            # recorre por el eje mayor
            if ho: a,b=(x0,x1) if x0<x1 else (x1,x0); lo,hi=max(0,int(math.floor(a-m))),min(W-1,int(math.ceil(b+m)))
            else: a,b=(y0,y1) if y0<y1 else (y1,y0); lo,hi=max(0,int(math.floor(a-m))),min(H-1,int(math.ceil(b+m)))
            e=m*l/(abs(dx) if ho else abs(dy))
            for p in range(lo,hi+1):
                c=(y0+(p-x0)*dy/dx) if ho else (x0+(p-y0)*dx/dy); q0,q1=int(math.floor(c-e)),int(math.ceil(c+e)); lim=(H if ho else W)-1
                for q in range(max(0,q0),min(lim,q1)+1):
                    x,y=(p,q) if ho else (q,p); u=((x-x0)*dx+(y-y0)*dy)/l2
                    if u<0 or u>=1: continue
                    s=s0+(s1-s0)*u; h=((x-x0)*dy-(y-y0)*dx)/l; g=h*h/(s*s)
                    if g>9: continue
                    d=1/((1-u)/D[i,j]+u/D[i,j+1])
                    if inv[y,x]*d>1.004: continue
                    g=math.exp(-.5*g)*(A[i,j]+(A[i,j+1]-A[i,j])*u); O[y,x,0]+=g*L[i,j,0]; O[y,x,1]+=g*L[i,j,1]; O[y,x,2]+=g*L[i,j,2]
def aberra(d,b): # dirección real -> dirección que ve el piloto; el coche avanza hacia -y
    c=-d[...,1]; c2=(c+b)/(1+b*c); s=np.sqrt(np.maximum(1-c*c,1e-12)); s2=np.sqrt(np.maximum(1-c2*c2,0)); k=s2/s; o=d*k[...,None]; o[...,1]=-c2; return o,c2
def doppler(c2,b): return math.sqrt(1-b*b)/(1-b*c2)
def capa(f,q,inv,W=1080,H=1920,FPS=24): # luz que se suma (RGB lineal). q: poses de cámara respecto al coche; inv: 1/distancia de lo que hay delante
    t=f/FPS; O=np.zeros((H,W,3),f32); inv=cv2.resize(inv,(W,H),interpolation=cv2.INTER_LINEAR).astype(f32); F=q['l']/36*H; ap=lin([(8.0,0),(8.3,1)],t)
    if ap<=0: return O
    M=np.array(q['M'],f32); b=beta(t); cie=np.zeros((H,W,3),f32); nP=len(M)
    d,mg,T=S0; o,c2=aberra(d.astype(np.float64),b); D=doppler(c2,b); PR=[]; ok=np.ones(len(d),bool)
    for m in M: v=o@m[:3,:3]; z=-v[:,2]; ok&=z>.05; z=np.maximum(z,1e-3); PR.append(np.stack([v[:,0]/z*F+W/2,-v[:,1]/z*F+H/2],-1))
    PR=np.stack(PR,1); c_=PR[:,nP//2]; ok&=(c_[:,0]>-60)&(c_[:,0]<W+60)&(c_[:,1]>-60)&(c_[:,1]<H+60); PR=PR[ok]; lu=mg[ok]*np.clip(D[ok],.05,5)**2.2; co=color(T[ok]*np.clip(D[ok],.3,3.5)); fl=1.9*lu**1.22*ap*lin([(14.2,1.),(16.5,.45),(18.6,.45),(19.6,1.)],t); sg=np.clip(.80+.16*np.sqrt(lu),.80,1.55)
    if len(PR): # cada estrella es un punto suave; si la cámara gira, se alarga con las puntas difuminadas
        c_=PR[:,nP//2]; h=(PR[:,-1]-PR[:,0])*.5*.42; la=np.hypot(h[:,0],h[:,1]); n=np.clip(np.ceil(la*2/.7),0,90).astype(int)+1; I=np.repeat(np.arange(len(PR)),n); z=np.concatenate([np.linspace(-1,1,k) if k>1 else np.zeros(1) for k in n]); w=np.exp(-.5*(z/.42)**2); w/=np.bincount(I,w)[I]; X=c_[I]+h[I]*z[:,None]; puntos(X[:,0].astype(f32),X[:,1].astype(f32),(co[I]*(fl[I]*(1+la[I]/7)**.55*w)[:,None]).astype(f32),sg[I].astype(f32),inv,O)
    for m in M:
        R=m[:3,:3]
        # estrellas cercanas: puntos que se estiran con la velocidad
        ve=lin(VR,t)
        if ve>0:
            P,mg,T=S1; Ly=Y1-Y0; y=Y0+np.mod(P[:,1]*Ly+dist(t),Ly); la=ve*(.075+.05*lin([(17,0),(20,1)],t)); K=26; s=np.linspace(0,1,K)[None]; yy=y[:,None]-la*(1-s); E=np.stack([np.repeat(P[:,:1],K,1),yy,np.repeat(P[:,2:],K,1)+.7],-1); rel=E-np.array([0,0,.7]); r=np.linalg.norm(rel,axis=-1); bb=b if b<.97 else .97+.3*(b-.97); o,c2=aberra(rel/np.maximum(r,1e-6)[...,None],bb); E=o*r[...,None]+np.array([0,0,.7]); v=(E-m[:3,3])@R; z=-v[...,2]; di=np.linalg.norm(v,axis=-1); Dp=np.where(z>.25,di,-1.); zz=np.maximum(z,.25); XY=np.stack([v[...,0]/zz*F+W/2,-v[...,1]/zz*F+H/2],-1)
            va=max(b,lin([(14,.0),(17.3,.66)],t)); dd=doppler(c2,va); gr=(.010+.010*mg[:,None]**.5)*F/zz; bk=.0042*F*np.abs(1/np.maximum(di,.3)-1/6.5); sg=np.sqrt(np.minimum(gr**2+bk**2,81.)+.62**2); per=np.sin(np.pi*s)**1.1*(.35+.65*s); ent=np.clip((y[:,None]-Y0)/500,0,1)*np.clip((Y1-y[:,None])/250,0,1)
            lp=np.hypot(XY[:,-1,0]-XY[:,0,0],XY[:,-1,1]-XY[:,0,1])[:,None]; A=mg[:,None]*per*ent*(np.minimum(gr/sg,1.1)+.10)*np.clip(dd,.45,2.2)**1.1*lin([(13.7,0),(14.5,.7),(17,1.5),(18.6,1.2),(19.8,.9),(20.7,2.2)],t)*1.25; L=color(np.clip(T[:,None]*np.clip(dd,.28,2.6)**1.15,1200,30000)); tramos(XY.astype(f32),(A/nP).astype(f32),Dp.astype(f32),L.astype(f32),sg.astype(f32),inv,O)
    # la luz se amontona delante: núcleo cegador con rayos que rodean el coche
    R=M[nP//2][:3,:3]; v=np.array([0,-1.,0])@R; fz=lin([(16.2,0),(18.4,.10),(19.6,.32),(20.3,.75),(20.95,6.)],t)
    if -v[2]>.02 and fz>0:
        cx,cy=v[0]/-v[2]*F+W/2,-v[1]/-v[2]*F+H/2; w,h=W//2,H//2; X,Y=np.meshgrid(np.arange(w,dtype=f32),np.arange(h,dtype=f32)); r=np.hypot(X-cx/2,Y-cy/2)/h; ra=.016+.060*lin([(18.6,0),(20.9,1)],t)**1.5; g=np.exp(-(r/ra)**2)*3.+np.exp(-r/(ra*2.2))*.75+np.exp(-r/(ra*7))*.07; lib=(cv2.resize(inv,(w,h),interpolation=cv2.INTER_AREA)<1e-5).astype(f32); B=(g*lib)[...,None]*np.array([.62,.82,1.],f32); a=np.arctan2(Y-cy/2,X-cx/2); n=np.random.default_rng(2).random(720).astype(f32); n=np.convolve(np.tile(n,3),np.hanning(9)/4.,'same')[720:1440]; ray=np.interp((a+np.pi)/(2*np.pi)*720,np.arange(720),n).astype(f32)
        G=np.zeros_like(B); k=22; pe=0
        for i in range(k): z=1-.62*i/k; p=.90**i; G+=p*cv2.remap(B,(cx/2+(X-cx/2)*z).astype(f32),(cy/2+(Y-cy/2)*z).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); pe+=p
        O+=cv2.resize(B*.9+G/pe*(.35+.9*ray[...,None])*(.30+.70*lib[...,None]),(W,H),interpolation=cv2.INTER_LINEAR)*fz
    return O
def lee(dp,f):
    from leer import leer
    return json.load(open(f'{dp}/{f:05d}.json')),np.ascontiguousarray(leer(f'{dp}/{f:05d}.exr')[...,0]).astype(f32)
if __name__=='__main__': # prueba: python estela.py <prof> <imágenes> <salida.jpg> f,f,..
    import sys,time; dp,di,o,fs=sys.argv[1:5]; I=[]
    for f in map(int,fs.split(',')):
        a=time.time(); C=capa(f,*lee(dp,f)); im=cv2.imread(f'{di}/{f:05d}.jpg'); im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_CUBIC).astype(f32)/255 if im is not None else np.zeros((1920,1080,3),f32); L=im**2.2+C[...,::-1]; hi=np.clip(cv2.resize(L,(270,480),interpolation=cv2.INTER_AREA)-.55,0,None)*2.2; L+=cv2.resize((.5*cv2.GaussianBlur(hi,(0,0),5)+.35*cv2.GaussianBlur(hi,(0,0),16)+.3*cv2.GaussianBlur(hi,(0,0),42))*.62,(1080,1920)); L=np.where(L<.7,L,.7+.3*np.tanh((L-.7)/.3)); I.append((np.clip(L,0,1)**(1/2.2)*255).astype(np.uint8)); print(f,round(time.time()-a,2),flush=True)
    cv2.imwrite(o,np.hstack(I),[1,93])
