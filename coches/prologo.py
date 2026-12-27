# arranque: el coche entero explota en 95 piezas y el tiempo se congela justo en el primer fotograma de "piezas"
from lib import *
import piezas
ARBOL=False; FPS=24; END=3.0; N=72; TX=.55
def ss(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def build():
    inf=piezas.build(); s=bpy.context.scene; car=bpy.data.objects['Coche']; c=s.camera
    P=[o for o in car.children if o.type=='MESH']
    s.frame_set(0); A={o:(o.location.copy(),o.rotation_quaternion.copy()) for o in P}; ca=(c.location.copy(),c.rotation_quaternion.copy())
    s.frame_set(408); B={o:(o.location.copy(),o.rotation_quaternion.copy()) for o in P}
    s.frame_set(0)
    for o in P+[c,car]: o.animation_data_clear()
    car.location=(0,0,0); rnd=random.Random(5)
    F={}
    for o in P:
        l0,l1=B[o][0],A[o][0]; sz=max(o.dimensions); F[o]=(Vector((rnd.uniform(-1,1),rnd.uniform(-1,1),rnd.uniform(-1,1))).normalized(),rnd.uniform(-2.2,2.2)*(1.3-min(1,sz/2.5)),rnd.uniform(.3,1.5)*(1.25-min(1,sz/2.2)))
        if A[o][1].dot(B[o][1])<0: A[o]=(l1,-A[o][1])
    toC=Vector((-.45,-.85,.12))
    for f in range(N+2):
        t=f/FPS; u=t-TX; g=0 if u<=0 else .80*(1-math.exp(-u/.075))+.20*ss(u/2.4)
        for o in P:
            ax,am,cl=F[o]; j=Vector((0,0,0)) if u>0 else Vector((0,0,.004*math.sin(t*190))); w=math.sin(math.pi*min(1,g))
            o.location=B[o][0].lerp(A[o][0],g)+toC*cl*w+j; q=B[o][1].slerp(A[o][1],g); o.rotation_quaternion=Quaternion(ax,am*w)@q; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
        k=0 if u<=0 else 1-math.exp(-u/.33); k=k+(1-k)*ss(u/2.2); r=min(1,t/TX)**2.2; l0=Vector((-1.25+.35*r,-6.7+1.75*r,.50)); q0=(Vector((.0,-1.5,.80))-l0).to_track_quat('-Z','Y')
        c.location=l0.lerp(ca[0],k); q1=ca[1] if ca[1].dot(q0)>0 else -ca[1]; sh=.02*math.exp(-abs(u)*3)*(u>0)+.004; c.location+=Vector((math.sin(t*71),math.sin(t*83+1),math.sin(t*97+2)))*sh*(1-ss((t-1.6)/1.2)); c.rotation_quaternion=q0.slerp(q1,k); c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_quaternion',frame=f)
    def kv(o,p,pts):
        for t,v in pts: setattr(o,p,v); o.keyframe_insert(p,frame=t*FPS)
    # faros a tope hasta la explosión
    m=bpy.data.materials['Headlight']; m.node_tree.animation_data_clear(); kv(mat_in(m,'Emission Strength'),'default_value',[(0,30),(TX,45),(TX+.12,12),(1.6,2.5)])
    for o in car.children:
        if o.type=='LIGHT': o.data.animation_data_clear(); kv(o.data,'energy',[(0,900),(TX,1500),(TX+.1,0)])
    # fogonazo
    for n,loc,p,col in(('boom',(0,-.6,.75),2600,(1,.55,.22)),('boom2',(0,1.4,1.0),1800,(1,.75,.5))):
        l=bpy.data.lights.new(n,'POINT'); l.shadow_soft_size=.35; l.color=col; o=bpy.data.objects.new(n,l); o.location=loc; o.visible_camera=False; bpy.context.collection.objects.link(o); kv(l,'energy',[(0,0),(TX,0),(TX+.05,p),(TX+.22,p*.35),(TX+.8,p*.06),(2.2,0)])
    def body(n,v,f,mat): me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); me.materials.append(mat); return me
    ch=[emis('chispa%d'%i,col,1) for i,col in enumerate(((1,.42,.08),(1,.70,.30),(1,.22,.03)))]
    for m in ch:
        m.cycles.emission_sampling='NONE'; kv([x for x in m.node_tree.nodes if x.type=='EMISSION'][0].inputs[1],'default_value',[(0,60),(TX+.3,60),(1.5,22),(2.5,6)])
    cv=[(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]; cf=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    SM=[body('ch',cv,cf,m) for m in ch]; GL=bpy.data.materials.new('Cristal'); GL.use_nodes=True; setv(GL,Base_Color=(.75,.88,1,1),Roughness=.02,IOR=1.45,Transmission_Weight=.6,Metallic=.0); VM=body('vid',[(-1,-.6,0),(1,-.8,.05),(.2,1,0),(-1,-.6,.12),(1,-.8,.17),(.2,1,.12)],[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],GL)
    D=[]
    for i in range(520):
        gl=i>=360; o=bpy.data.objects.new('p',VM if gl else rnd.choice(SM)); bpy.context.collection.objects.link(o); d=Vector((rnd.gauss(0,1),rnd.gauss(-.35,1),rnd.gauss(.35,.75))).normalized(); st=Vector((rnd.uniform(-.8,.8),rnd.uniform(-1.8,1.4),rnd.uniform(.3,.95))); o.rotation_mode='QUATERNION'
        for h,t in((True,0),(False,TX+.01)): o.hide_render=h; o.keyframe_insert('hide_render',frame=math.ceil(t*FPS))
        D.append((o,gl,d,st,rnd.uniform(1.2,6.5)*(.75 if gl else 1),rnd.uniform(.010,.030) if gl else rnd.uniform(.003,.007),rnd.uniform(2,9),Vector((rnd.random(),rnd.random(),rnd.random())).normalized()))
    for f in range(int(TX*FPS),N+2):
        u=max(0,f/FPS-TX); e=.82*(1-math.exp(-u/.10))+.18*min(1,u/2.4); v=math.exp(-u/.16); fin=1-ss((u-1.35)/1.0)
        for o,gl,d,st,R,sz,sp,ax in D:
            p=st+d*R*e; p.z=max(p.z-.25*u*u*.5,.012); o.location=p
            if gl: o.rotation_quaternion=Quaternion(ax,sp*e*2.2); o.scale=(sz*fin,)*3
            else: o.rotation_quaternion=d.to_track_quat('Z','Y'); o.scale=(sz*fin,sz*fin,sz*(2+26*v)*fin)
            o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f); o.keyframe_insert('scale',frame=f)
    return inf
