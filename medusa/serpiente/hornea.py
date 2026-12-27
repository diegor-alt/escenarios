# Hornea la escultura: malla ligera + normales + bordes de escama, y la baldosa de escamas del cuerpo que casa con el cuello.
import sys,time;sys.path.insert(0,'/home/user/medusa/serpiente')
from forma import *
import forma,cv2
SC='/tmp/claude-0/s/805329790446/scratchpad/';W='/home/user/medusa/web/img/';NU,NV=int(sys.argv[1]),int(sys.argv[2]);LU,LV=240,144;t0=time.time();rng=np.random.default_rng(11);SUR=.0029
C=Cabeza(NU,NV);S,I,K,n=semillas(C,rng);Q=C.P.reshape(-1,3);T=np.gradient(C.P,axis=0);T/=np.maximum(np.linalg.norm(T,axis=-1,keepdims=True),1e-9)
r=placas(Q,S,I,K,T.reshape(-1,3),surco=SUR);g=lambda k:r[k].reshape(NU,NV);H,D,ID=g('h'),g('D'),g('id');esc=NV/2048;mi,gr=micro((NU,NV),rng,(False,True),esc);ojo=np.zeros((NU,NV))
for cen,no,rr in C.ojos: ojo=np.maximum(ojo,1-sm(rr*1.10,rr*1.22,np.linalg.norm(C.P-(cen+no*rr*.3),axis=-1)))
az=np.random.default_rng(3).random(n+4);
# las escamas del cuello llevan el mismo número al azar que la baldosa del cuerpo
M=8;LZ=2*RS*M;hz=lambda f,c:(np.sin(((f%(2*M))*127.1+(c%NC)*311.7))*43758.5453)%1
VEN=lambda f:(np.sin((f%(2*M))*91.7+4.)*24634.6345)%1
for i,(f,c) in C.reja.items(): az[i]=VEN(f) if c is None else hz(f,c)
AZ=az[ID]
zz=C.z[:,None]*np.ones((1,NV));vv=C.v[None]*np.ones((NU,1))
def reja_id(z,v): # fila y columna más cercanas en la reja
    f0=np.round(z/RS);best=np.full(z.shape,9e9);R=np.zeros(z.shape)
    for df in (-1,0,1):
        f=f0+df;of=.5*(f%2);u=v/2*NC;c=np.round(u-of);cc=c+of;vc=((cc/NC*2+1)%2)-1;dv=(v-vc+1)%2-1;d=(z-f*RS)**2+(dv*np.pi*R0)**2;ok=np.abs(vc)<=.79;d=np.where(ok,d,9);R=np.where(d<best,hz(f,cc),R);best=np.minimum(best,d)
    f=f0;dv=np.minimum(np.abs(np.abs(v)-.87),np.where(np.abs(v)>.87,0,9));d=(z-f*RS)**2+(dv*np.pi*R0)**2;R=np.where(d<best,VEN(f),R);return R
H=H*(1-ojo)*(1-.7*C.boca);H+=(mi*.00020*sm(0,.012,D)+gr*.0007)*(1-ojo)*sm(.0,.45,C.f)[:,None];H[-6:]=H[-7:-6].mean();P2=C.P+C.N*H[...,None];N2=normales(P2)
print('alta',round(time.time()-t0,1))
# ---- malla ligera y su base suavizada
su,sv=NU/LU,NV/LV;suave=lambda A,a,b:np.stack([gaussian_filter(A[...,k],(a,b),mode=('nearest','wrap')) for k in range(A.shape[-1])],-1)
Bs=suave(C.P,su*.55,sv*.55);Bs[-1]=C.P[-1];Ns=normales(Bs);Hs=gaussian_filter(H,(su*.7,sv*.7),mode=('nearest','wrap'))
iu=np.linspace(0,NU-1,LU);iv=(np.arange(LV)/LV*NV)  # v=-1..1
def pick(A):
    j=np.stack(np.meshgrid(iu,iv-.5,indexing='ij'));return np.stack([map_coordinates(A[...,k],j,order=1,mode='grid-wrap' if 0 else 'nearest') if 0 else map_coordinates(np.concatenate([A[:,-2:,k],A[...,k],A[:,:2,k]],1),[j[0],j[1]+2],order=1,mode='nearest') for k in range(A.shape[-1])],-1)
PL=pick(C.P*.35+Bs*.65);NL=pick(Ns);NL/=np.linalg.norm(NL,axis=-1,keepdims=True);HL=pick(Hs[...,None])[...,0]*sm(-.235,-.06,np.interp(iu,np.arange(NU),C.z))[:,None];PL=PL+NL*HL[...,None];PL[-1]=C.P[-1].mean(0)
TL=np.gradient(PL-NL*HL[...,None],axis=0);TL[-1]=TL[-2];TL-=NL*(TL*NL).sum(-1,keepdims=True);TL/=np.maximum(np.linalg.norm(TL,axis=-1,keepdims=True),1e-9)
# ---- normales de detalle respecto a la base interpolada de la malla ligera
uu=np.arange(NU)/(NU-1)*(LU-1);vj=(np.arange(NV)+.5)/NV*LV
def sube(A):
    A=np.concatenate([A,A[:,:1]],1);return np.stack([cv2.remap(A[...,k].astype('f4'),np.repeat(vj[None],NU,0).astype('f4'),np.repeat(uu[:,None],NV,1).astype('f4'),cv2.INTER_LINEAR) for k in range(3)],-1)
n0=sube(NL);n0/=np.linalg.norm(n0,axis=-1,keepdims=True);t_=sube(TL);t_-=n0*(t_*n0).sum(-1,keepdims=True);t_/=np.maximum(np.linalg.norm(t_,axis=-1,keepdims=True),1e-9);b_=np.cross(n0,t_)
nt=np.stack([(N2*t_).sum(-1),(N2*b_).sum(-1),(N2*n0).sum(-1)],-1);nt[-3:]=[0,0,1];nt[...,2]=np.maximum(nt[...,2],.05);nt/=np.linalg.norm(nt,axis=-1,keepdims=True)
np.savez(SC+'horno.npz',P=P2.astype('f4'),D=D.astype('f4'),ojos=np.array([np.concatenate([a,b,[c]]) for a,b,c in C.ojos]),nt=nt.astype('f4'),AZ=AZ.astype('f4'),ojo=ojo.astype('f4'),boca=C.boca.astype('f4'),H=H.astype('f4'),z=C.z,PL=PL.astype('f4'),NL=NL.astype('f4'),TL=TL.astype('f4'),s=C.s)
print('cabeza',round(time.time()-t0,1))
# ---- baldosa del cuerpo: LZ de largo por toda la vuelta
BU,BV=1024,1536;z=(np.arange(BU)+.5)/BU*LZ;v=(np.arange(BV)+.5)/BV*2-1;Z,VV=np.meshgrid(z,v,indexing='ij');A=VV*np.pi;Q=np.stack([R0*np.sin(A),R0*np.cos(A),Z],-1);S=[];I=[];K=[];k=0
for f in range(-4,2*M+5):
    for c in range(NC):
        vc=((c+.5*(f%2))/NC*2+1)%2-1
        if abs(vc)>.79: continue
        S.append([R0*np.sin(vc*np.pi),R0*np.cos(vc*np.pi),f*RS]);I.append(k);K.append(1.);k+=1
    for vc in (.87,.935,1.,-.935,-.87): S.append([R0*np.sin(vc*np.pi),R0*np.cos(vc*np.pi),f*RS]);I.append(k);K.append(1.2)
    k+=1
r=placas(Q.reshape(-1,3),np.array(S),np.array(I),np.array(K),np.tile([0,0,1.],(BU*BV,1)),surco=SUR);H=r['h'].reshape(BU,BV);D=r['D'].reshape(BU,BV);mi,gr=micro((BU,BV),np.random.default_rng(5),(True,True),.75);H+=mi*.00020*sm(0,.012,D)+gr*.0007
dz=LZ/BU;dv=2*np.pi*R0/BV;gz=(np.roll(H,-1,0)-np.roll(H,1,0))/(2*dz);gv=(np.roll(H,-1,1)-np.roll(H,1,1))/(2*dv);nt=np.stack([-gz,-gv,np.ones_like(H)],-1);nt/=np.linalg.norm(nt,axis=-1,keepdims=True)
cav=np.clip(.5+sum((H-gaussian_filter(H,s,mode='wrap'))*w for s,w in ((4,70),(10,60),(22,40))),0,1);np.savez(SC+'baldosa.npz',nt=nt.astype('f4'),D=D.astype('f4'),AZ=reja_id(Z,VV).astype('f4'),cav=cav.astype('f4'),H=H.astype('f4'));print('cuerpo',round(time.time()-t0,1),'LZ',LZ,'STOT',STOT)
