# el Resucitado: gesto de abrir las manos y túnica de lino con brisa, simulada fotograma a fotograma -> resu.npz
from tunica import *; import brisa,time,sys; from brisa import *
GI=(44,100) # fotogramas entre los que abre los brazos
def su(x): x=max(0.,min(1.,x)); return x*x*x*(x*(6*x-15)+10)
_T={}
def pose(u,c=None): # u 0..1
    m=lambda a,b:tuple(p+(q-p)*u for p,q in zip(a,b)); P={'neck01':dict(r=((1,0,0),5*(1-u))),'neck03':dict(r=((1,0,0),6*(1-u)-2)),'head':dict(r=[((1,0,0),7*(1-u)-1),((0,0,1),3)]),'spine01':dict(r=((1,0,0),-2*u))}
    for x,s in(('L',1),('R',-1)):
        b=lambda v:(v[0]*s,v[1],v[2]); up=b(m((.24,-.02,-1),(.56,-.10,-.82))); lo=b(m((.20,-.24,-1),(.80,-.40,-.42))); wr=b(m((.14,-.26,-1),(.74,-.40,-.52)))
        P|={f'upperarm01.{x}':dict(d=up),f'upperarm02.{x}':dict(d=up),f'lowerarm01.{x}':dict(d=lo),f'lowerarm02.{x}':dict(d=lo),f'wrist.{x}':dict(d=wr),f'upperleg01.{x}':dict(d=(.05*s,-.02 if s<0 else -.10,-1)),f'upperleg02.{x}':dict(d=(.05*s,-.02 if s<0 else -.10,-1)),f'lowerleg01.{x}':dict(d=(.03*s,.05 if s<0 else .10,-1)),f'lowerleg02.{x}':dict(d=(.03*s,.05 if s<0 else .10,-1))}
    if c is not None: _T.update({x:[_giro(c,q,x) for q in(0,1)] for x in 'LR'})
    if _T:
        for x in 'LR':
            t=_T[x][0]+(_T[x][1]-_T[x][0])*u
            for h,w in((f'lowerarm01.{x}',.35),(f'lowerarm02.{x}',.4),(f'wrist.{x}',.25)): P[h]['t']=t*w
    return P
def _giro(c,u,x): # cuánto hay que girar el antebrazo para que la palma mire a cámara
    _T.clear(); P=pose(u); s=1 if x=='L' else -1; ob=(0,-1,.30) if u else (-.55*s,-.80,0); t=0.
    for _ in range(4):
        for h,w in((f'lowerarm01.{x}',.35),(f'lowerarm02.{x}',.4),(f'wrist.{x}',.25)): P[h]['t']=t*w
        c.pose(P); a=c.H[f'finger3-1.{x}']-c.H[f'wrist.{x}']; a/=np.linalg.norm(a); n=palma(c,x); n=n-a*(n@a); o=np.array(ob,float); o=o-a*(o@a); t+=math.degrees(math.atan2(np.cross(n,o)@a,n@o)); t=(t+180)%360-180
    return t
def manos(c,P,u): # dedos relajados
    for x,g in(('L',(13,17,12)),('R',(16,20,13))): dedos(c,P,x,(g[0]-5*u,g[1]-7*u,g[2]-4*u))
    for x in 'LR': # juntar los dedos hacia el corazón y recoger el pulgar
        a=c.H[f'finger3-1.{x}']-c.H[f'wrist.{x}']; a/=np.linalg.norm(a); n=palma(c,x); dr=lambda q:(lambda d:(d-n*(d@n))/np.linalg.norm(d-n*(d@n)))(c.B[f'finger{q}-1.{x}'][2]@c.R[f'finger{q}-1.{x}'].T-c.B[f'finger{q}-1.{x}'][1]@c.R[f'finger{q}-1.{x}'].T); d3=dr(3)
        for q,k in((2,.55),(4,.60),(5,.72)): d=dr(q); an=math.degrees(math.atan2(np.cross(d,d3)@n,d@d3)); P[f'finger{q}-1.{x}']=dict(r=[(n,an*k),P[f'finger{q}-1.{x}']['r']])
        d=dr(1); an=math.degrees(math.atan2(np.cross(d,d3)@n,d@d3)); P[f'finger1-1.{x}']=dict(r=(n,an*.34)); P[f'finger1-2.{x}']=dict(r=(n,an*.10))
    return P
def gesto(f): return su((f-GI[0])/(GI[1]-GI[0]))
RCAP=np.array([(.048,.043),(.041,.038),(.040,.024),(.026,.030),(.026,.014)])
def capsulas(H):
    C=[];R=[]
    for x in 'LR': q=[H[f'upperarm01.{x}'],H[f'upperarm02.{x}'],H[f'lowerarm01.{x}'],H[f'wrist.{x}'],H[f'finger3-1.{x}'],H[f'finger3-3.{x}']]; C+=[np.r_[a,b] for a,b in zip(q[:-1],q[1:])]; R+=list(RCAP)
    return np.array(C),np.array(R)
def corte(c,largo=.158,paso=.0112): # patrón: túnica amplia con pliegues, mangas anchas, cuello redondo
    from skimage.measure import marching_cubes
    x=np.arange(-.80,.80,paso); y=np.arange(-.46,.46,paso); z=np.arange(largo-.06,1.52,paso); X,Y,Z=np.meshgrid(x,y,z,indexing='ij'); P=np.stack([X,Y,Z],-1); u=np.clip((1.33-Z)/1.27,0,1); t=np.arctan2(X,Y+.03); on=np.sin(11*t+2.6*np.sin(2*t+.5)+1.3*np.sin(3*t+2.))*(.62+.38*np.sin(3*t+1.1+1.2*np.sin(t)))+.34*np.sin(23*t+2.*np.sin(3*t))*np.clip(np.sin(2*t+.8),0,1); pl=1+on*(.055+.075*np.clip(u*1.7-.15,0,1)); a=(.258+.062*u**1.1)*pl; b=(.186+.094*u**1.05)*pl; q=np.sqrt((X/a)**2+((Y+.03-.02*u)/b)**2); D=(q-1)*np.minimum(a,b)
    D=np.maximum(D,Z-1.392-.045*np.clip(1-(np.abs(X)/.14)**2,0,1)); sm=lambda a,b,k=.04:(lambda h:b+(a-b)*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
    def cap(p,q_,r0,r1): d=q_-p; h=np.clip(((P-p)@d)/(d@d),0,1); return np.linalg.norm(P-p-h[...,None]*d,axis=-1)-(r0+(r1-r0)*h)
    B=c.B
    for s in 'LR': s0,e,w=B[f'upperarm01.{s}'][1],B[f'lowerarm01.{s}'][1],B[f'wrist.{s}'][1]; w=w+(w-e)*.02; D=sm(D,sm(cap(s0,e,.086,.106),cap(e,w,.106,.158)))
    V,F,_,_=marching_cubes(D,0,spacing=(paso,)*3); V+=np.array([x[0],y[0],z[0]]); qu=np.zeros(len(V),bool)
    for s in 'LR': e,w=B[f'lowerarm01.{s}'][1],B[f'wrist.{s}'][1]; d=w-e; h=((V-e)@d)/(d@d); qu|=(h>.90)&(np.linalg.norm(V-e-h[:,None]*d,axis=1)<.23)&(np.sign(w[0])*V[:,0]>.2)
    qu|=V[:,2]<largo; qu|=(np.hypot(V[:,0]/.052,(V[:,1]+.040)/.054)<1)&(V[:,2]>1.33); ok=~qu[F].any(1); F=F[ok]; us=np.unique(F); ix=-np.ones(len(V),int); ix[us]=range(len(us)); V=V[us]; F=ix[F]
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(V),)*2).tocsr(); A=((A+A.T)>0).astype(float); _,lb=connected_components(A); m=lb==np.bincount(lb).argmax(); F=F[m[F].all(1)]; us=np.flatnonzero(m); ix=-np.ones(len(V),int); ix[us]=range(len(us)); V=V[us]; F=ix[F]; A=A[us][:,us]; G=sp.diags(1/np.asarray(A.sum(1)).ravel())@A
    for _ in range(9): V=.5*V+.5*(G@V)
    return V,F[:,::-1],G
if __name__=='__main__':
    t0=time.time(); N=128; c=Cuerpo(FORMA); pose(0,c); V,F,G=corte(c); print('patrón',V.shape,F.shape,round(time.time()-t0,1),flush=True)
    bf=[f for f,g in zip(c.F,c.G) if g=='body']; br=[i for i,b in enumerate(c.orden) if any(k in b for k in('upperarm02','lowerarm','wrist','finger','metacarpal'))]; wa=c.W[:,br].sum(1); tor=[f for f in bf if wa[list(f)].max()<.5]
    P0=manos(c,pose(0),0); v0=c.pose(P0); z0=v0[np.unique([x for f in bf for x in f])][:,2].min(); print('pie',z0); us=np.unique([x for f in tor for x in f]); lo=v0[us].min(0)-.32; hi=v0[us].max(0)+.32; SD=campo(v0,tor,lo,hi,.013); print('campo',round(time.time()-t0,1),flush=True)
    from scipy.spatial import cKDTree
    body=np.unique([x for f in bf for x in f]); d,i=cKDTree(c.V[body]).query(V,k=8); w=1/(d+.012)**1.5; w/=w.sum(1,keepdims=True); WW=np.einsum('vk,vkb->vb',w,c.W[body[i]])
    for _ in range(60): WW=.4*WW+.6*(G@WW) # pesos suaves: sin arrugas en el hombro
    X=np.einsum('vb,bij,vj->vi',WW,c.A,V)+WW@c.Tt
    zc=1.040; cin=(np.abs(V[:,2]-.992)<.0095)&(np.abs(V[:,0])<.36); sl=v0[us]; sl=sl[np.abs(sl[:,2]-zc)<.016]; ang=np.arctan2(X[cin,0],-(X[cin,1]-sl[:,1].mean())); an=np.arctan2(sl[:,0],-(sl[:,1]-sl[:,1].mean())); rr=np.hypot(sl[:,0],sl[:,1]-sl[:,1].mean()); o=np.argsort(an); r=np.interp(ang,an[o],rr[o],period=2*np.pi)+.013+.0045*np.sin(ang*21); Xt=X.copy(); Xt[cin,0]=np.sin(ang)*r; Xt[cin,1]=sl[:,1].mean()-np.cos(ang)*r; Xt[cin,2]=zc; W=np.ones(len(X)); W[cin]=0; print('cinto',cin.sum())
    sub=int(sys.argv[2]) if len(sys.argv)>2 else 18; EN=list(une_tri(F,V,flex=1.0e-3)); cu=(np.hypot(V[:,0]/.052,(V[:,1]+.040)/.054)<1.46)&(V[:,2]>1.33); m_=cu[EN[0]]&cu[EN[1]]; EN[2]=np.where(m_,EN[2]*.92,EN[2]); EN[3]=np.where(m_&(EN[3]>1e-6),2e-4,EN[3]); print('cuello',cu.sum(),flush=True); b=Brisa(X,tuple(EN),F,SD,W,sub=sub,reposo=V,suelo=z0+.004,dmin=.0088,kv=2.2); C,R=capsulas(c.H); O=[]
    for f in range(46): b.paso(C,C,R,(0,0,0) if f<16 else (2.7*su((f-16)/20),1.5*su((f-16)/20),0),Xt,visc=5. if f<18 else 1.2)
    print('asentada',round(time.time()-t0,1),flush=True); ca=C
    for f in range(N): u=gesto(f); c.pose(pose(u)); C1,_=capsulas(c.H); b.paso(ca,C1,R,(2.9+1.2*math.sin(f*.085),1.35+.55*math.sin(f*.13+1),.10),Xt); ca=C1; O.append(b.X.astype(np.float32).copy())
    np.savez(sys.argv[1] if len(sys.argv)>1 else A0+'resu.npz',t=np.array(O),f=F,r=V.astype(np.float32),cin=cin,z0=z0); print('guardado',round(time.time()-t0,1))
