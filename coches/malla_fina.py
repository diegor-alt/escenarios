# superficies finas: suaviza las normales y curva cada triángulo (parches PN) para que los reflejos fluyan sin quiebros
from lib import *
import numpy as np
def _uni(a): return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-12)
def fina(o,n=3,it=5,ang=14.):
    me=o.data; me.calc_loop_triangles(); T=me.loop_triangles; nt=len(T); 
    if not nt: return o
    tv=np.empty(nt*3,np.int32); T.foreach_get('vertices',tv); tl=np.empty(nt*3,np.int32); T.foreach_get('loops',tl); mi=np.empty(nt,np.int32); T.foreach_get('material_index',mi)
    V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float); C=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',C); C=C.reshape(-1,3).astype(float)
    P=V[tv]; N=_uni(C[tl]); _,pid=np.unique(np.round(P/3e-5).astype(np.int64),axis=0,return_inverse=True); pid=pid.ravel()
    # grupos: misma posición y casi la misma normal
    od=np.lexsort((N[:,2],N[:,1],N[:,0],pid)); g=np.empty(len(P),np.int64); k=-1; i=0; pp=pid[od]; cor=np.flatnonzero(np.r_[True,pp[1:]!=pp[:-1],True])
    for a,b in zip(cor[:-1],cor[1:]):
        q=od[a:b]; R=[]
        for j in q:
            for r,h in R:
                if N[j]@r>.985: g[j]=h; break
            else: k+=1; R.append((N[j],k)); g[j]=k
    ng=k+1; Z=np.zeros((ng,3)); np.add.at(Z,g,N); Z=_uni(Z); X=np.zeros((ng,3)); X[g]=P
    G=g.reshape(-1,3); e=np.concatenate([G[:,[0,1]],G[:,[1,2]],G[:,[2,0]]]); e=e[e[:,0]!=e[:,1]]; e=np.unique(np.sort(e,1),axis=0); L=np.linalg.norm(X[e[:,0]]-X[e[:,1]],axis=1)+1e-4; ca=1-math.cos(math.radians(ang))
    for s in range(it*2): # filtro de paso bajo que no aplana la forma
        w=np.exp(-((1-(Z[e[:,0]]*Z[e[:,1]]).sum(1))/ca)**2)/L; S=np.zeros((ng,3)); W=np.zeros(ng)
        for a,b in((0,1),(1,0)): np.add.at(S,e[:,a],Z[e[:,b]]*w[:,None]); np.add.at(W,e[:,a],w)
        d=np.where(W[:,None]>1e-9,S/np.maximum(W[:,None],1e-9)-Z,0); Z=_uni(Z+(.55 if s%2==0 else -.50)*d)
    n3=Z[G]; p3=P.reshape(-1,3,3); PI=pid.reshape(-1,3)
    # aristas vivas: la tangente sigue a las dos caras
    ed={}; 
    for a,b in((0,1),(1,2),(2,0)):
        for t in range(nt): ed.setdefault((min(PI[t,a],PI[t,b]),max(PI[t,a],PI[t,b])),[]).append((t,a,b))
    B={}; 
    def ctrl(p,q,m): return (2*p+q-((q-p)*m).sum(-1,keepdims=True)*m)/3
    E={(a,b):ctrl(p3[:,a],p3[:,b],n3[:,a]) for a in range(3) for b in range(3) if a!=b}
    for K in ed.values():
        if len(K)<2: continue
        t0,a0,b0=K[0]; m0={PI[t0,a0]:n3[t0,a0],PI[t0,b0]:n3[t0,b0]}
        viva=any((m0[PI[t,c]]@n3[t,c])<.9995 for t,a,b in K[1:] for c in(a,b))
        if not viva: continue
        for fin in(PI[t0,a0],PI[t0,b0]):
            ns=[]; 
            for t,a,b in K: c=a if PI[t,a]==fin else b; ns.append(n3[t,c])
            t,a,b=K[0]; c,d=(a,b) if PI[t,a]==fin else (b,a); p,q=p3[t,c],p3[t,d]; m=min(ns[1:],key=lambda x:x@ns[0]); x=np.cross(ns[0],m); l=np.linalg.norm(x); u=q-p
            r=p+u/3
            if len(K)==2 and l>.17: x/=l; v=x*(u@x); r=p+v/3 if np.linalg.norm(v)>.7*np.linalg.norm(u) else r
            for t,a,b in K: c,d=(a,b) if PI[t,a]==fin else (b,a); E[(c,d)][t]=r
    b=E; ee=(b[(0,1)]+b[(1,0)]+b[(1,2)]+b[(2,1)]+b[(2,0)]+b[(0,2)])/6; vv=p3.sum(1)/3; b111=ee+(ee-vv)/2
    def med(i,j): s=n3[:,i]+n3[:,j]; d=p3[:,j]-p3[:,i]; return _uni(s-2*((d*s).sum(1,keepdims=True)/np.maximum((d*d).sum(1,keepdims=True),1e-12))*d)
    n110,n011,n101=med(0,1),med(1,2),med(2,0)
    bc=[(i,j,n-i-j) for i in range(n+1) for j in range(n+1-i)]; ix={(i,j):q for q,(i,j,_) in enumerate(bc)}; m=len(bc); PO=np.empty((nt,m,3)); NO=np.empty((nt,m,3))
    for q,(i,j,k_) in enumerate(bc):
        a,c,d=i/n,j/n,k_/n; PO[:,q]=p3[:,0]*a**3+p3[:,1]*c**3+p3[:,2]*d**3+3*(b[(0,1)]*a*a*c+b[(1,0)]*a*c*c+b[(1,2)]*c*c*d+b[(2,1)]*c*d*d+b[(2,0)]*d*d*a+b[(0,2)]*d*a*a)+6*b111*a*c*d
        NO[:,q]=n3[:,0]*a*a+n3[:,1]*c*c+n3[:,2]*d*d+n110*a*c+n011*c*d+n101*a*d
    NO=_uni(NO); tr=[]
    for i in range(n):
        for j in range(n-i):
            tr.append((ix[(i+1,j)],ix[(i,j+1)],ix[(i,j)]))
            if i+j<n-1: tr.append((ix[(i+1,j)],ix[(i+1,j+1)],ix[(i,j+1)]))
    tr=np.array(tr); F=(np.arange(nt)[:,None,None]*m+tr[None]).reshape(-1,3).astype(np.int32); PO=PO.reshape(-1,3); NO=NO.reshape(-1,3)
    # orientación coherente con las normales
    fn=np.cross(PO[F[:,1]]-PO[F[:,0]],PO[F[:,2]]-PO[F[:,0]]); s=(fn*NO[F[:,0]]).sum(1); f0=np.cross(p3[:,1]-p3[:,0],p3[:,2]-p3[:,0]); 
    a0=PO[tr[0]]; 
    M=bpy.data.meshes.new(me.name+' fina'); M.vertices.add(len(PO)); M.vertices.foreach_set('co',PO.astype(np.float32).ravel()); M.loops.add(F.size); 
    g0=np.cross(PO[F[0::n*n,1]]-PO[F[0::n*n,0]],PO[F[0::n*n,2]]-PO[F[0::n*n,0]]); 
    if ((g0*f0).sum(1)<0).mean()>.5: F=F[:,::-1].copy()
    M.loops.foreach_set('vertex_index',F.ravel()); M.polygons.add(len(F)); M.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32)); M.polygons.foreach_set('loop_total',np.full(len(F),3,np.int32)); M.polygons.foreach_set('material_index',np.repeat(mi,n*n).astype(np.int32)); M.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); M.update(calc_edges=True)
    for x in me.materials: M.materials.append(x)
    M.normals_split_custom_set_from_vertices(NO.astype(np.float32)); o.data=M; return o
def coche_fino(n=3):
    import time; t=time.time(); k=0
    for o in list(bpy.data.objects):
        if o.type!='MESH': continue
        no=o.name; a=len(o.data.polygons)
        if no.startswith(('BodyDoor','BodyHood','BodyPanels','BodyPillars','BodyRearPanels','BodyRoof')) or no.endswith('Rim'):
            if a<200000: fina(o,n if 'Interior' not in no else 2); k+=len(o.data.polygons)
    print('malla fina',k,round(time.time()-t,1),'s',flush=True)
