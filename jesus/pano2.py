# paño de lino sujeto con una soga: tela envuelta alrededor de la cadera que cae en pliegues de verdad (simulación) -> pano2.npz
from calvario import *; from trapo import *; import time,sys
J='/tmp/claude-0/s/805329790446/scratchpad/jesus/'; bpy.ops.wm.read_factory_settings(use_empty=True); t=time.time(); rg=np.random.default_rng(5)
c=Cuerpo({**FORMA,**DOLOR}); v=c.pose(pose_cruz()); bf=[f for f,g in zip(c.F,c.G) if g=='body']; hip=(c.H['upperleg01.L']+c.H['upperleg01.R'])/2; bv=BVHTree.FromPolygons(v.tolist(),bf); print('cadera',hip)
C0=np.array([hip[0],hip[1]+.012]); zs=hip[2]+.075
def borde(a): return zs-.018*np.sin(a)-.010*np.cos(a)-.004*np.sin(2*a+1) # la soga baja un poco a su derecha (a=-90º) y por delante
def radio(a,z): # distancia del eje a la piel
    d=Vector((math.sin(a),-math.cos(a),0)); o=Vector((C0[0],C0[1],z)); h=bv.ray_cast(o+d*.45,-d); r=.45-h[3] if h[0] else .14; return min(r,.23 if z>hip[2]-.04 else .36)
# tela: empieza en su cadera derecha por delante, da la vuelta entera y monta 70º sobre sí misma
nu,nv=330,46; A0_,A1_=math.radians(-112),math.radians(-112+432); an=np.linspace(A0_,A1_,nu); ho=np.linspace(0,1,nv)
lar=.235+.050*np.sin(an+.5)+.020*np.sin(2.3*an+1)+.012*np.sin(7*an) # largo desigual
lar[an>math.radians(235)]*=np.linspace(1.,1.30,(an>math.radians(235)).sum()); V=np.zeros((nv,nu,3)); re=np.zeros((nv,nu,2)); s_=0
R0=np.array([radio(a,borde(a)) for a in an]); capa=np.clip((an-math.radians(235))/math.radians(25),0,1)*.010
fr=.0065*np.sin(an*34+1.9*np.sin(an*5))+.0035*np.sin(an*61+2*np.sin(an*3.)) # frunces apretados bajo la soga
for j,h in enumerate(ho):
    z=borde(an)+.018-(lar+.018)*h; u=np.clip((h-.07)/.35,0,1); fre=np.exp(-((an+.0)/.75)**2)
    r=R0+.007+capa+fr*(1+2.2*u)+.030*u*fre+.018*u*(1+np.sin(an*9+2*np.sin(an*2)))/2
    if j%6==0: Rj=np.array([radio(a,zz) for a,zz in zip(an[::3],z[::3])]); Rj=np.interp(an,an[::3],Rj)
    r=np.maximum(r,Rj+.009+capa+.0035*np.sin(an*34)); V[j]=np.stack([C0[0]+r*np.sin(an),C0[1]-r*np.cos(an),z],1); re[j]=np.stack([np.cumsum(np.r_[0,np.linalg.norm(np.diff(V[0],axis=0),axis=1)])*1.25,lar*h],1)
gv=V.reshape(-1,3); gf=[(j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)]
pin=np.zeros((nv,nu)); fs=int(round(.018/(.018+.235)*nv)); pin[max(0,fs-1):fs+2]=1; pin=pin.ravel(); print('fila de la soga',fs,'puntos',len(gv),round(time.time()-t,1),flush=True)
lo=np.array([hip[0]-.30,hip[1]-.30,hip[2]-.42]); hi=np.array([hip[0]+.30,hip[1]+.30,hip[2]+.20]); SD=campo(v,bf,lo,hi,.005); print('campo',round(time.time()-t,1),flush=True)
UV=np.concatenate([re,np.zeros((nv,nu,1))],2); an2=np.linspace(0,1,nu); fv=np.linalg.norm(np.diff(V,axis=1),axis=2).mean(0); La=np.r_[0,np.cumsum(fv)]; UV[...,0]=La[None]*1.10; lh=(lar+.018); UV[...,1]=np.outer(ho,np.ones(nu))*lh[None] # tela en plano (algo más ancha que su sitio: sobra y hace pliegues)
T=cae(gv,enlaces(nv,nu,UV,flex=6e-4),SD,pin,pasos=70,sub=30,grueso=.0035,roce=.45,dmin=.0036,reposo=UV); print('tela',round(time.time()-t,1),flush=True)
# paño cruzado por delante: tira recogida en las dos caderas que cae en pliegues en U sobre la primera capa
import scipy.ndimage as nd_
def capa1(a,z): # radio de la primera capa ya caída, en ángulo y altura
    return GR[np.clip(((a-math.radians(-180))/math.radians(3)).astype(int),0,119),np.clip(((z-(hip[2]-.32))/.008).astype(int),0,59)]
q=T-np.array([C0[0],C0[1],0]); aa=np.arctan2(q[:,0],-q[:,1]); rr=np.hypot(q[:,0],q[:,1]); GR=np.zeros((120,60)); np.maximum.at(GR,(np.clip(((aa+np.pi)/math.radians(3)).astype(int),0,119),np.clip(((T[:,2]-(hip[2]-.32))/.008).astype(int),0,59)),rr)
BR=np.array([[radio(math.radians(-178.5+3*k),hip[2]-.32+.004+.008*l) for l in range(60)] for k in range(120)]); GR=np.maximum(GR,BR+.004); GR=nd_.maximum_filter(GR,(5,3),mode=('wrap','nearest')); GR=nd_.gaussian_filter(GR,(1.6,1.2),mode=('wrap','nearest'))
mu,mv_=250,64; al0,al1=math.radians(-104),math.radians(84); U=np.linspace(0,1,mu); H_=np.linspace(0,1,mv_); an3=al0+(al1-al0)*U; V3=np.zeros((mv_,mu,3)); rec=np.sin(np.pi*U)**.62 # recogido en los extremos
for j,h in enumerate(H_):
    z=borde(an3)+.012-.030*h-(.012+.165*h**1.10*(1+.12*np.sin(3*U+1)))*rec-.018*U*rec; r=capa1(an3,z)+.010+.012*h*(1-rec)+.0035*np.sin(h*46+U*7)*(.4+.6*rec); V3[j]=np.stack([C0[0]+r*np.sin(an3),C0[1]-r*np.cos(an3),z],1)
Lb=np.linalg.norm(np.diff(V3,axis=1),axis=2).sum(1); Lb=np.maximum.accumulate(nd_.gaussian_filter1d(Lb,2))*(.99+.05*H_); U3=np.zeros((mv_,mu,3)); U3[...,0]=(U[None]-.5)*Lb[:,None]+3; U3[...,1]=H_[:,None]*.36 # trapecio en plano: más alto que su sitio, así se pliega
p3=np.zeros((mv_,mu)); p3[:,:3]=1; p3[:,-3:]=1
D0,l0,h0=SD; g_=[l0[k]+np.arange(D0.shape[k])*h0 for k in range(3)]; GX,GY,GZ=np.meshgrid(*g_,indexing='ij'); A_=np.arctan2(GX-C0[0],-(GY-C0[1])); R_=np.hypot(GX-C0[0],GY-C0[1]); D3=np.minimum(D0,(R_-capa1(A_.ravel(),GZ.ravel()).reshape(A_.shape)).astype(np.float32)*.9+.0035); D3=nd_.gaussian_filter(D3,.8).astype(np.float32)
Tc=cae(V3,enlaces(mv_,mu,U3,flex=4e-4),(D3,l0,h0),p3,pasos=80,sub=30,grueso=.0050,roce=.35,dmin=.0036,reposo=U3); f3=[(j*mu+i,j*mu+i+1,(j+1)*mu+i+1,(j+1)*mu+i) for j in range(mv_-1) for i in range(mu-1)]; print('cruzado',round(time.time()-t,1),flush=True)
# punta que cuelga de la soga en su costado derecho, en cascada
ak=math.radians(-100); d=np.array([math.sin(ak),-math.cos(ak),0]); tg=np.array([math.cos(ak),math.sin(ak),0]); kz=borde(ak); kr=radio(ak,kz); K=np.array([C0[0],C0[1],0])+d*(kr+.020)+np.array([0,0,kz]); nx,ny=40,52; X,Y=np.meshgrid(np.linspace(-.5,.5,nx),np.linspace(0,1,ny))
an_=.030+.105*np.clip(Y*4,0,1); zg=.014*np.sin(X*38+.8*np.sin(Y*3))*(.5+.5*np.clip(Y*3,0,1)); lv=K+(X*an_)[...,None]*tg+(.020+zg+.012*Y)[...,None]*d+np.stack([0*X,0*X,.020-Y*(.36+.10*X+.03*np.sin(X*9))],-1); lv=lv.reshape(-1,3); lf=[(a*nx+i,a*nx+i+1,(a+1)*nx+i+1,(a+1)*nx+i) for a in range(ny-1) for i in range(nx-1)]; lp=np.zeros((ny,nx)); lp[:4]=1
lv3=lv.reshape(ny,nx,3); LX=np.r_[0,np.cumsum(np.linalg.norm(np.diff(lv3,axis=1),axis=2).max(0))]; UL=np.stack([np.outer(np.ones(ny),LX),np.outer(np.linspace(0,1,ny),np.full(nx,.37)+.05*np.linspace(-1,1,nx)),np.zeros((ny,nx))],2)
SD2=campo(np.concatenate([v,T]),bf+[tuple(x+len(v) for x in f) for f in gf],np.array([hip[0]-.36,hip[1]-.26,hip[2]-.45]),np.array([hip[0]+.02,hip[1]+.26,hip[2]+.16]),.006) if 0 else SD
L=cae(lv,enlaces(ny,nx,UL,flex=6e-4),SD2,lp.ravel(),pasos=60,sub=30,grueso=.016,roce=.4,dmin=.0036,reposo=UL); print('punta',round(time.time()-t,1),flush=True)
# soga: dos vueltas trenzadas y un nudo con dos cabos
def lazo(dz,dr,n=420): a=np.linspace(0,2*np.pi,n,endpoint=False); r=np.array([max(radio(x,borde(x)+dz),0) for x in a]); r=np.maximum(r,capa1((a+np.pi)%(2*np.pi)-np.pi,borde(a)+dz)-.0165); r=np.convolve(np.r_[r[-9:],r,r[:9]],np.ones(19)/19,'valid'); return np.stack([C0[0]+(r+dr)*np.sin(a),C0[1]-(r+dr)*np.cos(a),borde(a)+dz+.0015*np.sin(a*7+dz*900)],1)
CU=[('c',lazo(.0055,.021)),('c',lazo(-.0060,.0215))]
w=np.linspace(0,2*np.pi,90,endpoint=False); CU.append(('c',K+d*.016+np.outer(np.cos(w)*.013+np.cos(2*w)*.004,tg)+np.outer(.010*np.sin(2*w+.6)+.003,d)+np.outer(np.sin(w)*.015,(0,0,1))))
for s,l,ab in((-1,.27,.030),(1,.20,.018)): q=np.linspace(0,1,120); CU.append(('a',K+np.outer(s*(.006+ab*np.sin(q*1.9)*.8),tg)+np.outer(.020+.012*np.sin(q*2.6)+.004*np.sin(q*9),d)+np.outer(-.004-q*l,(0,0,1))))
F=gf+[tuple(x+len(T) for x in f) for f in lf]+[tuple(x+len(T)+len(L) for x in f) for f in f3]; RE=np.concatenate([np.concatenate([UV.reshape(-1,3)[:,:2],np.zeros((len(T),1))],1),np.concatenate([np.stack([X.ravel()*.20+7,Y.ravel()*.40],1),np.ones((len(L),1))],1),U3.reshape(-1,3)]); np.savez(sys.argv[1] if len(sys.argv)>1 else A0+'pano2.npz',v=np.concatenate([T,L,Tc]),f=np.array(F),rest=RE,**{f'c{i}_{k}':q for i,(k,q) in enumerate(CU)}); print('guardado',round(time.time()-t,1),flush=True)
