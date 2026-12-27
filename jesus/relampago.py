# rayos de verdad: canal principal quebrado, ramas y ramitas que se afinan, núcleo blanco y halo violáceo que se suma al cielo
from escenas import *
def _mat(nm,nuc,halo,col=(.70,.79,1.)):
    m=bpy.data.materials.new(nm); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links.new; ge=nt.nodes.new('ShaderNodeNewGeometry'); vm=lambda op:(lambda n:(setattr(n,'operation',op),n)[1])(nt.nodes.new('ShaderNodeVectorMath')); x=vm('CROSS_PRODUCT'); L(nd(nt,'Attribute',attribute_name='tang').outputs['Vector'],x.inputs[0]); L(ge.outputs['Incoming'],x.inputs[1]); xn=vm('NORMALIZE'); L(x.outputs[0],xn.inputs[0]); nn=vm('NORMALIZE'); L(nd(nt,'Attribute',attribute_name='radio').outputs['Vector'],nn.inputs[0]); d=vm('DOT_PRODUCT'); L(nn.outputs[0],d.inputs[0]); L(xn.outputs[0],d.inputs[1])
    s2=math_(nt,'MINIMUM',1.,math_(nt,'POWER',math_(nt,'ABSOLUTE',d.outputs['Value'],0),2.)) # (distancia al eje / radio)², vale desde cualquier ángulo
    ex=lambda k:math_(nt,'EXPONENT',math_(nt,'MULTIPLY',s2,-k),0); bo=math_(nt,'POWER',math_(nt,'SUBTRACT',1.,s2),1.5)
    e1=nt.nodes.new('ShaderNodeEmission'); e1.inputs[0].default_value=(1.,.97,1.,1); fz=nd(nt,'Attribute',attribute_name='fz').outputs['Fac']; L(math_(nt,'MULTIPLY',math_(nt,'MULTIPLY',ex(48.),nuc),fz),e1.inputs[1]); e2=nt.nodes.new('ShaderNodeEmission'); e2.inputs[0].default_value=(*col,1); L(math_(nt,'MULTIPLY',math_(nt,'MULTIPLY',math_(nt,'MULTIPLY',ex(6.5),bo),halo),fz),e2.inputs[1])
    t=nt.nodes.new('ShaderNodeBsdfTransparent'); a=nt.nodes.new('ShaderNodeAddShader'); b=nt.nodes.new('ShaderNodeAddShader'); L(e1.outputs[0],a.inputs[0]); L(e2.outputs[0],a.inputs[1]); L(a.outputs[0],b.inputs[0]); L(t.outputs[0],b.inputs[1]); o=nt.nodes.new('ShaderNodeOutputMaterial'); L(b.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'; return m
def _quiebra(a,b,g,am,n): # desplazamiento del punto medio, en el plano del cielo
    P=np.array([a,b],float)
    for i in range(n):
        d=P[1:]-P[:-1]; l=np.linalg.norm(d,axis=1); pe=np.stack([-d[:,2],0*l,d[:,0]],1); M=(P[1:]+P[:-1])/2+pe*(np.clip(g.normal(size=len(l)),-1.7,1.7)*am)[:,None]; Q=np.empty((len(P)+len(M),3)); Q[::2]=P; Q[1::2]=M; P=Q; am*=.86
    c=P.copy(); c[1:-1]=.25*P[:-2]+.5*P[1:-1]+.25*P[2:]; return c # apenas suavizado para que no haya esquinas de regla
def rayo2(a,b,sem=0,gr=.06,ramas=9,halo=7.,fuerza=1.):
    g=np.random.default_rng(sem); a,b=np.array(a,float),np.array(b,float); LT=np.linalg.norm(b-a); N=[[],[],[]]
    def linea(p,q,r0,r1,am,n,niv): P=_quiebra(p,q,g,am,n); N[niv].append((P,r0,r1)); return P
    def gira(v,an): c,s=math.cos(an),math.sin(an); return np.array([v[0]*c-v[2]*s,v[1],v[0]*s+v[2]*c])
    P=linea(a,b,gr,gr*.72,.115,8,0); K=len(P)
    for i in range(ramas):
        u=.06+.66*(i+.8*g.random())/ramas; k=int(u*K); d=P[min(K-1,k+22)]-P[max(0,k-22)]; d/=np.linalg.norm(d); si=1 if (i+sem)%2 else -1; an=si*math.radians(g.uniform(20,58)); l=LT*g.uniform(.10,.34)*(1-.45*u); q=P[k]+gira(d,an)*l; R=linea(P[k],q,gr*g.uniform(.42,.62),gr*.10,.125,7,1); KR=len(R)
        for _ in range(int(g.integers(2,5))):
            kk=int(KR*g.uniform(.15,.75)); d2=R[min(KR-1,kk+12)]-R[max(0,kk-12)]; d2/=np.linalg.norm(d2); q2=R[kk]+gira(d2,g.choice([-1,1])*math.radians(g.uniform(22,60)))*l*g.uniform(.18,.46); linea(R[kk],q2,gr*.30,gr*.05,.13,6,2)
    O=[]
    for niv,(S,(nu,ha)) in enumerate(zip(N,((30.,1.15),(6.5,.34),(2.3,.13)))):
        VV,FF,TT_,RR,b0,FZ,RM=[],[],[],[],0,[],.24; ns=14; th=np.arange(ns)/ns*2*np.pi
        for P,r0,r1 in S:
            n=len(P); t=np.linspace(0,1,n); r=(r0+(r1-r0)*t**.8)*halo; fz=np.clip(r/RM,.10,1.)**1.25; r=np.maximum(r,RM); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; n1=np.cross(T,np.array([0,1.,0])); n1/=np.linalg.norm(n1,axis=1)[:,None]; n2=np.cross(T,n1); ra=n1[:,None]*np.cos(th)[None,:,None]+n2[:,None]*np.sin(th)[None,:,None]; VV.append((P[:,None]+ra*r[:,None,None]).reshape(-1,3)); RR.append(ra.reshape(-1,3)); TT_.append(np.repeat(T,ns,0)); FZ.append(np.repeat(fz,ns)); a_=np.arange(n-1)[:,None]*ns+np.arange(ns)[None]; b_=np.arange(n-1)[:,None]*ns+(np.arange(ns)[None]+1)%ns; FF.append(np.stack([a_,b_,b_+ns,a_+ns],-1).reshape(-1,4)+b0); b0+=n*ns
        V=np.concatenate(VV).astype(np.float32); F=np.concatenate(FF).astype(np.int32); me=bpy.data.meshes.new(f'Rayo{niv}'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(len(F))*4); me.update(calc_edges=True)
        for nm,A in(('tang',TT_),('radio',RR)): q=me.attributes.new(nm,'FLOAT_VECTOR','POINT'); q.data.foreach_set('vector',np.concatenate(A).astype(np.float32).ravel())
        q=me.attributes.new('fz','FLOAT','POINT'); q.data.foreach_set('value',np.concatenate(FZ).astype(np.float32))
        me.materials.append(_mat(f'RayoL{niv}',nu*fuerza,ha*fuerza)); o=bpy.data.objects.new('Rayo',me); bpy.context.collection.objects.link(o); o['rayo']=1; o.visible_shadow=False; o.visible_diffuse=False; O.append(o)
    return O
def foco(x,z): # las nubes se encienden alrededor del rayo
    o=bpy.data.objects.get('Cielo'); nt=o.data.materials[0].node_tree
    if 'foco' in nt.nodes: nt.nodes['foco'].inputs[1].default_value=(x,0,z)

def cambia(I,L): # quita los rayos viejos de la escena y pone estos
    for o in [o for o in bpy.data.objects if o.name.split('.')[0]=='Rayo']: bpy.data.objects.remove(o)
    for a,k in L: rayo2(*a,**k)
    u0=I['up']
    def up(f): u0(f); bpy.context.scene.cycles.transparent_max_bounces=40
    I['up']=up; return I
CRUZ=[(((6.2,60,72),(11.3,62,-3),21,.062,10),{}),(((-17.5,62,60),(-11.6,62,-3),6,.046,7),dict(fuerza=.65))]
SUBIDA=[(((9,48,52),(3,50,-2),21,.052,9),{}),(((-16,52,50),(-12,52,4),6,.042,6),dict(fuerza=.6))]
