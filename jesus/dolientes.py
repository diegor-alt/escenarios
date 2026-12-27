# María, Juan y la Magdalena al pie de la cruz: cuerpo en pose, túnica y manto simulados con trapo.py -> dolientes.npz
from calvario import *; from trapo import *; import time,sys
bpy.ops.wm.read_factory_settings(use_empty=True); t0=time.time(); OUT={}
MUJER={k:v for k,v in FORMA.items()}
def brazos(P,u,l,w):
    for x,s in(('L',1),('R',-1)):
        for h,d in((f'upperarm01.{x}',u),(f'upperarm02.{x}',u),(f'lowerarm01.{x}',l),(f'lowerarm02.{x}',l),(f'wrist.{x}',w)): P[h]=dict(d=(d[0]*s,d[1],d[2]))
    return P
def pie(cab,giro=0,incl=0,u=(.12,-.40,-1),l=(-.42,-.62,.72),w=(-.35,-.25,.95),dob=0):
    P={'spine03':dict(r=((1,0,0),incl)),'neck01':dict(r=[((1,0,0),cab*.4),((0,0,1),giro*.4)]),'neck03':dict(r=[((1,0,0),cab*.3),((0,0,1),giro*.3)]),'head':dict(r=[((1,0,0),cab*.3),((0,0,1),giro*.3)])}
    for x,s in(('L',1),('R',-1)): P|={f'upperleg01.{x}':dict(d=(.05*s,-.05-dob,-1)),f'upperleg02.{x}':dict(d=(.05*s,-.05-dob,-1)),f'lowerleg01.{x}':dict(d=(.03*s,.06+dob,-1)),f'lowerleg02.{x}':dict(d=(.03*s,.06+dob,-1))}
    return brazos(P,u,l,w)
def rodillas(cab=22):
    P=pie(cab,0,24,(.18,-.80,-.42),(-.20,-.86,.42),(-.1,-.5,.8))
    for x,s in(('L',1),('R',-1)): P|={f'upperleg01.{x}':dict(d=(.10*s,-.18,-1)),f'upperleg02.{x}':dict(d=(.10*s,-.18,-1)),f'lowerleg01.{x}':dict(d=(.02*s,1,-.16)),f'lowerleg02.{x}':dict(d=(.02*s,1,-.16)),f'foot.{x}':dict(d=(0,.55,-1))}
    P['spine04']=dict(r=((1,0,0),10)); return P
def rejF(nv,nu,cer): return [(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu if cer else nu-1)]
def perfil(v,pts): p=np.array(pts,float); return np.interp(v,np.linspace(0,1,len(p)),p[:,0]),np.interp(v,np.linspace(0,1,len(p)),p[:,1])
def hace(nm,P,manto,esc=1.,viento=(1.4,.6,0),tun=True):
    c=Cuerpo(FORMA); v=c.pose(P); bf=[f for f,g in zip(c.F,c.G) if g=='body']; us=np.unique([x for f in bf for x in f]); z0=v[us][:,2].min(); v[:,2]-=z0; H={k:x-np.array([0,0,z0]) for k,x in c.H.items()}; B=v[us]; lo=B.min(0)-.30; hi=B.max(0)+.30; lo[2]=-.05; SD=campo(v,bf,lo,hi,.014); print(nm,'campo',B.max(0).round(2),round(time.time()-t0,1),flush=True)
    top=v[us[v[us][:,2].argmax()]]; ca=H['head']; pe=(H['clavicle.L']+H['clavicle.R'])/2; pel=(H['upperleg01.L']+H['upperleg01.R'])/2; partes=[]
    if tun: # túnica: tubo del pecho al suelo
        nv,nu=90,220; a=np.linspace(0,2*np.pi,nu,endpoint=False); h=np.linspace(0,1,nv); zt=pe[2]-.06; Z=zt+(.015-zt)*h; ce=np.stack([np.interp(Z,[0,pel[2],zt],[pel[0],pel[0],pe[0]]),np.interp(Z,[0,pel[2],zt],[pel[1],pel[1],pe[1]])],1); r=.235+.085*h**1.3; pl=(.004+.030*h)[:,None]*np.sin(a*19+1.7*np.sin(a*3))[None]; R=r[:,None]*(1-.12*np.abs(np.cos(a)))[None]+pl; V=np.stack([ce[:,:1]+R*np.sin(a),ce[:,1:2]+R*np.cos(a),np.repeat(Z[:,None],nu,1)],2); en=enlaces(nv,nu,V,True,flex=2e-3); pin=np.zeros((nv,nu)); pin[:2]=1
        de=V.copy(); de[:2]=np.stack([ce[:2,:1]+.17*np.sin(a),ce[:2,1:2]+.13*np.cos(a),np.repeat(Z[:2,None],nu,1)],2); T=cae(V,en,SD,pin,de,pasos=60,sub=14,grueso=.010,roce=.3,dmin=.009,suelo=0.,viento=viento); L_=np.cumsum(np.r_[0,np.full(nu-1,.0105)]); partes.append(('T',T,rejF(nv,nu,True),np.stack([np.tile(L_,nv),np.repeat(h*1.3,nu),0*T[:,0]],1)))
    nv,nu=150,230; h=np.linspace(0,1,nv); u=np.linspace(-1,1,nu); vel=manto.get('velo',True); m=manto # manto: abierto por delante, desde la cabeza o desde los hombros
    if vel: pts=[(.012,top[2]+.017),(.066,top[2]+.012),(.104,top[2]-.025),(.122,top[2]-.12),(.140,top[2]-.21),(.225,pe[2]+.035),(.305,pe[2]-.09)]+[(.285+.13*k/9*m.get('vuelo',1),(pe[2]-.10)*(1-k/9)+m.get('bajo',.10)*k/9) for k in range(1,10)]; ab=np.interp(h,[0,.10,.17,.25,.31,1],[1.75,1.75,1.80,2.45,2.98,2.98]); cx=np.interp(h,[0,.22,.38,1],[ca[0],ca[0],pe[0],pel[0]]); cy=np.interp(h,[0,.22,.38,1],[top[1]*.5+ca[1]*.5+.01,ca[1]+.005,pe[1]+.03,pel[1]+.03])
    else: pts=[(.085,pe[2]+.075),(.12,pe[2]+.070),(.215,pe[2]+.050),(.300,pe[2]-.03)]+[(.285+.13*k/9*m.get('vuelo',1),(pe[2]-.06)*(1-k/9)+m.get('bajo',.14)*k/9) for k in range(1,10)]; ab=np.interp(h,[0,.2,.4,1],[2.95,2.98,2.98,2.98]); cx=np.interp(h,[0,.3,1],[pe[0],pe[0],pel[0]]); cy=np.interp(h,[0,.3,1],[pe[1]+.02,pe[1]+.03,pel[1]+.03])
    r,Z=perfil(h,pts); a=u[None]*ab[:,None]; pl=(np.clip(h-.12,0,1)**1.1*.055)[:,None]*np.sin(a*8.5+1.3*np.sin(a*2.3+m.get('fase',0))); R=r[:,None]+pl; V=np.stack([cx[:,None]+R*np.sin(a),cy[:,None]+R*np.cos(a)*np.where(np.cos(a)<0,.92,1.05),np.repeat(Z[:,None],nu,1)],2); en=enlaces(nv,nu,V,flex=1.2e-3); pin=np.zeros((nv,nu)); pin[:2 if vel else 3]=1 if vel else 0
    if not vel: pin[:3]=1
    else: q0=int(.31*nv); pin[q0:q0+5,:3]=1; pin[q0:q0+5,-3:]=1 # sujeto en el pecho con las manos
    SD2=SD
    if tun: # que el manto caiga por fuera de la túnica
        from scipy.spatial import cKDTree
        D0,l0,h0=SD; g=[l0[k]+np.arange(D0.shape[k])*h0 for k in range(3)]; G=np.stack(np.meshgrid(*g,indexing='ij'),-1).reshape(-1,3); d,_=cKDTree(T).query(G,workers=2,distance_upper_bound=.05); ax=np.interp(G[:,2],[0,pel[2],pe[2]],[pel[0],pel[0],pe[0]]),np.interp(G[:,2],[0,pel[2],pe[2]],[pel[1],pel[1],pe[1]]); aa=np.arctan2(G[:,0]-ax[0],G[:,1]-ax[1]); rr=np.hypot(G[:,0]-ax[0],G[:,1]-ax[1]); tx=np.interp(T[:,2],[0,pel[2],pe[2]],[pel[0],pel[0],pe[0]]),np.interp(T[:,2],[0,pel[2],pe[2]],[pel[1],pel[1],pe[1]]); ta=np.arctan2(T[:,0]-tx[0],T[:,1]-tx[1]); tr=np.hypot(T[:,0]-tx[0],T[:,1]-tx[1]); M_=np.zeros((90,90)); ia=lambda q:np.clip(((q+np.pi)/(2*np.pi)*90).astype(int),0,89); iz=lambda z:np.clip((z/1.7*90).astype(int),0,89); np.maximum.at(M_,(ia(ta),iz(T[:,2])),tr); import scipy.ndimage as nd_; M_=nd_.gaussian_filter(nd_.maximum_filter(M_,(3,3),mode=('wrap','nearest')),(1.2,1.),mode=('wrap','nearest')); q=rr-M_[ia(aa),iz(G[:,2])]; q=np.where((G[:,2]<pe[2]-.10)&(M_[ia(aa),iz(G[:,2])]>.05),q,1.); D2=np.minimum(D0.ravel(),q).reshape(D0.shape).astype(np.float32); SD2=(nd_.gaussian_filter(D2,.7).astype(np.float32),l0,h0)
    W=cae(V,en,SD2,pin,pasos=80,sub=16,grueso=.016,roce=.35,dmin=.0095,suelo=0.,viento=viento); LX=np.linspace(0,1,nu)*2.4; partes.append(('M',W,rejF(nv,nu,False),np.stack([np.tile(LX,nv),np.repeat(h*1.75,nu),0*W[:,0]],1)))
    print(nm,'manto',round(time.time()-t0,1),flush=True); OUT[nm+'_cuerpo']=v; OUT[nm+'_cara']=np.array(bf); OUT[nm+'_z0']=np.array(z0)
    for k,x,f,re in partes: OUT[f'{nm}_{k}v']=x; OUT[f'{nm}_{k}f']=np.array(f); OUT[f'{nm}_{k}r']=re
hace('maria',pie(-20,0,-3),dict(vuelo=1.05,bajo=.045,fase=.4)); hace('juan',pie(-24,0,-4,(.14,-.30,-1),(-.45,-.75,.10),(-.6,-.6,.1)),dict(velo=False,vuelo=1.0,bajo=.20,fase=2.)); hace('magdalena',rodillas(26),dict(vuelo=1.25,bajo=.02,fase=1.1),viento=(1.0,.3,0))
np.savez(sys.argv[1] if len(sys.argv)>1 else A0+'dolientes.npz',**OUT); print('guardado',round(time.time()-t0,1))
