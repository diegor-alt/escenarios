from calvario import *
from scipy.spatial import cKDTree
def patron(c,largo=.10,manga=.93,paso=.0165):
    """Túnica en reposo: volumen alrededor del cuerpo, cortado en cuello, mangas y bajo."""
    from skimage.measure import marching_cubes
    x=np.arange(-.72,.72,paso); y=np.arange(-.45,.45,paso); z=np.arange(largo-.1,1.50,paso); X,Y,Z=np.meshgrid(x,y,z,indexing='ij'); P=np.stack([X,Y,Z],-1)
    u=np.clip((1.36-Z)/1.25,0,1); t=np.arctan2(X,Y); pl=1+.05*np.sin(15*t+2*np.sin(2*t))*np.clip(u*2-.3,0,1); a=(.185+.10*u)*pl; b=(.135+.13*u)*pl; q=np.sqrt((X/a)**2+((Y+.03-.03*u)/b)**2)
    D=(q-1)*np.minimum(a,b); D=np.maximum(D,Z-1.385-.05*np.clip(1-(np.abs(X)/.13)**2,0,1))
    def cap(p,q_,r0,r1):
        p,q_=np.array(p),np.array(q_); d=q_-p; h=np.clip(((P-p)@d)/(d@d),0,1); return np.linalg.norm(P-p-h[...,None]*d,axis=-1)-(r0+(r1-r0)*h)
    def sm(a,b,k=.035): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
    B=c.B
    for s in 'LR':
        s0,e,w=B[f'upperarm01.{s}'][1],B[f'lowerarm01.{s}'][1],B[f'wrist.{s}'][1]; D=sm(D,sm(cap(s0,e,.078,.092),cap(e,w,.092,.125))) 
    V,F,_,_=marching_cubes(D,0,spacing=(paso,)*3); V+=np.array([x[0],y[0],z[0]])
    qu=np.zeros(len(V),bool)
    for s in 'LR':
        e,w=B[f'lowerarm01.{s}'][1],B[f'wrist.{s}'][1]; d=w-e; h=((V-e)@d)/(d@d); qu|=(h>manga)&(np.sign(w[0])*V[:,0]>.2)
    qu|=V[:,2]<largo; qu|=(np.hypot(V[:,0]/.088,(V[:,1]+.035)/.082)<1)&(V[:,2]>1.33)
    ok=~qu[F].any(1); F=F[ok]; us=np.unique(F); ix=-np.ones(len(V),int); ix[us]=range(len(us)); V=V[us]; F=ix[F]
    # componente mayor y suavizado
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(V),)*2).tocsr(); A=((A+A.T)>0).astype(float); _,lb=connected_components(A); m=lb==np.bincount(lb).argmax(); F=F[m[F].all(1)]; us=np.flatnonzero(m); ix=-np.ones(len(V),int); ix[us]=range(len(us)); V=V[us]; F=ix[F]; A=A[us][:,us]; G=sp.diags(1/np.asarray(A.sum(1)).ravel())@A
    for _ in range(6): V=.5*V+.5*(G@V)
    return V,F[:,::-1].tolist()
def viste(c,poses_,n0=26,extra=24,guarda=None,flex=.05,**k):
    """poses_: función i->vértices del cuerpo (y deja c.R/c.H) ya en pose; se pasa del reposo a la 1.ª en n0 cuadros."""
    V,F=patron(c,**k); bf=[f for f,g in zip(c.F,c.G) if g=='body']; body=np.unique([x for f in bf for x in f]); d,i=cKDTree(c.V[body]).query(V,k=6); w=1/(d+.01); w/=w.sum(1,keepdims=True); W=np.einsum('vk,vkb->vb',w,c.W[body[i]])
    zc=V[:,2]; cint=np.abs(zc-1.03)<.012; pin=np.zeros(len(V)); lat=np.abs(V[:,0])<.2; pin[cint&lat]=1; pin[(zc>1.36)&(np.abs(V[:,0])<.13)]=.6
    Vr=V.copy(); # fruncido de cintura
    cen=c.V[body]; sl=cen[np.abs(cen[:,2]-1.03)<.02]; sl=sl[np.abs(sl[:,0])<.2]; hx=np.abs(sl[:,0]).max(); y0,y1=sl[:,1].min(),sl[:,1].max(); 
    f=np.exp(-((zc-1.03)/.045)**2)*lat; ang=np.arctan2(V[:,0]/hx,(V[:,1]-(y0+y1)/2)/((y1-y0)/2)); q=1.06+.05*np.sin(ang*24); tx=np.sin(ang)*hx*q; ty=(y0+y1)/2+np.cos(ang)*(y1-y0)/2*q; Vr[:,0]+=(tx-V[:,0])*f; Vr[:,1]+=(ty-V[:,1])*f
    piel_=lambda VV:np.einsum('vb,bij,vj->vi',W,c.A,VV)+W@c.Tt
    return Vr,F,bf,piel_,pin
def simula_tunica(c,secuencia,n0=26,quieto=26,flex=.04,masa=.4,calidad=7,**k):
    """secuencia: lista de (pose,raiz). Devuelve lista de telas (una por elemento) y caras."""
    Vr,F,bf,sk,pin=viste(c,None,**k); C=[];G=[]; P0,r0=secuencia[0]
    from copy import deepcopy
    def interp(P,u):
        O={}
        for h,q in P.items():
            z={}
            if 'd' in q: z['mix']=(q['d'],u)
            if 'r' in q: z['r']=[(e,a*u) for e,a in (q['r'] if isinstance(q['r'],list) else [q['r']])]
            if 't' in q: z['t']=q['t']*u
            O[h]=z
        return O
    sec=[(interp(P0,.5-.5*math.cos(math.pi*i/n0)),np.array(r0)*(i/n0)) for i in range(n0)]+[(P0,r0)]*quieto+list(secuencia)
    for P,r in sec: C.append(c.pose(P,raiz=r)); G.append(sk(Vr))
    N=len(sec); sc=bpy.context.scene; b=obj('Col',C[0],bf); g=obj('Tela',G[0],F)
    for o,L in((b,C),(g,G)):
        o.shape_key_add(name='B')
        for i in range(1,N):
            if i>1 and L[i] is not None and np.abs(L[i]-L[i-1]).max()<1e-7 and i<N-1 and np.abs(L[i+1]-L[i]).max()<1e-7: continue
            kb=o.shape_key_add(name=str(i)); kb.data.foreach_set('co',np.asarray(L[i],np.float32).ravel()); o['k%d'%i]=1
        kk=[int(x.name) if x.name!='B' else 0 for x in o.data.shape_keys.key_blocks]
        for a,(i,x) in enumerate(zip(kk,o.data.shape_keys.key_blocks)):
            if a==0: continue
            pr=kk[a-1]; x.value=0; x.keyframe_insert('value',frame=pr+1); x.value=1; x.keyframe_insert('value',frame=i+1)
            if a<len(kk)-1: x.value=0; x.keyframe_insert('value',frame=kk[a+1]+1)
        ac=o.data.shape_keys.animation_data.action
        for fc in _curvas(ac):
            for p in fc.keyframe_points: p.interpolation='LINEAR'
    b.modifiers.new('c','COLLISION'); b.collision.thickness_outer=.006; b.collision.cloth_friction=20
    m=g.modifiers.new('t','CLOTH'); q=m.settings; q.quality=calidad; q.mass=masa; q.tension_stiffness=20; q.compression_stiffness=15; q.shear_stiffness=8; q.bending_stiffness=flex; q.air_damping=1.5; q.tension_damping=8; q.compression_damping=8; vg=g.vertex_groups.new(name='p'); [vg.add([int(i)],float(w),'REPLACE') for i,w in enumerate(pin) if w>0]; q.vertex_group_mass='p'; q.pin_stiffness=2.5
    cc=m.collision_settings; cc.distance_min=.006; cc.collision_quality=3; m.point_cache.frame_start=1; m.point_cache.frame_end=N; out=[]
    for f in range(1,N+1):
        sc.frame_set(f)
        if f>N-len(secuencia):
            e=g.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; a=np.empty(len(e.vertices)*3,np.float32); e.vertices.foreach_get('co',a); out.append(a.reshape(-1,3).copy())
    for o in(b,g): bpy.data.objects.remove(o)
    sc.frame_set(0); return out,F,pin
def _curvas(ac):
    if hasattr(ac,'fcurves') and len(getattr(ac,'fcurves',[])): return ac.fcurves
    return [fc for ly in ac.layers for st in ly.strips for cb in st.channelbags for fc in cb.fcurves]
def cuerda(c,sk_pts,m,r=.007): # cíngulo: anillo doble alrededor de la cintura
    cu=bpy.data.curves.new('Cinto','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.materials.append(m); s=cu.splines.new('POLY'); s.points.add(len(sk_pts)-1); s.use_cyclic_u=True
    for i,p in enumerate(sk_pts): s.points[i].co=(*p,1)
    o=bpy.data.objects.new('Cinto',cu); bpy.context.collection.objects.link(o); return o
class Fino:
    """Subdivide triángulos por el punto medio y alisa (mismo resultado para todos los fotogramas)."""
    def __init__(s,F,n):
        import scipy.sparse as sp
        F=np.asarray(F); E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); U,ix=np.unique(E,axis=0,return_inverse=True); ix=ix.ravel(); k=len(F); a,b,c=ix[:k]+n,ix[k:2*k]+n,ix[2*k:]+n; s.U=U; s.F=np.concatenate([np.stack([F[:,0],a,c],1),np.stack([a,F[:,1],b],1),np.stack([c,b,F[:,2]],1),np.stack([a,b,c],1)]); N=n+len(U)
        G=s.F; E=np.concatenate([G[:,[0,1]],G[:,[1,2]],G[:,[2,0]]]); A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(N,N)).tocsr(); A=((A+A.T)>0).astype(np.float32); s.G=sp.diags(1/np.asarray(A.sum(1)).ravel())@A; s.F=[tuple(f) for f in s.F.tolist()]
    def __call__(s,V):
        W=np.concatenate([V,(V[s.U[:,0]]+V[s.U[:,1]])/2])
        for q in(.55,-.50,.55): W=W+q*(s.G@W-W)
        return W.astype(np.float32)
