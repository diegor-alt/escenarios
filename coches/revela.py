# «¿qué es esto?», la revelación: el coche en el desierto bajo un eclipse total (cielo, corona, polvo y destello en eclipse.py)
from lib import *
from taller import monta
import numpy as np
FPS=24; F0=312; N=120; RANGO=range(F0,F0+N); T0=.90; OBTURADOR=.26
SOL=Vector((-.3826,.898,.218)).normalized()
def e(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def curva(p,t): # interpolación suave sin rebotes
    from scipy.interpolate import PchipInterpolator as I
    return float(I(*zip(*p))(max(p[0][0],min(p[-1][0],t))))
def SOLE(t): return 2.7+4.4*e((t-4.0)/.45) # el sol vuelve de golpe; la ola de luz se reparte en eclipse.py
def avance(t): s=max(0,t-T0); return -1.3*s*s*(s/(s+.18)) # y del coche
def giro(t,tras): # ángulo de las ruedas: las de atrás patinan al salir
    a=-avance(t)/.384
    if tras: s=max(0,t-T0+.30); a+=9.*(1-math.exp(-s*1.5))*min(1,s/.25)
    return a
def camara(t): # posición y mirada respecto al coche, lente
    R=curva([(0,3.45),(.5,4.7),(1.2,6.6),(2.2,9.2),(3.3,11.0),(5.1,12.6)],t); az=math.radians(curva([(0,27),(1.6,25.4),(5.1,23.6)],t)); z=curva([(0,.80),(1.4,.64),(5.1,.54)],t); P=Vector((R*math.sin(az),-R*math.cos(az),z)); u=e(t/2.7); A=Vector((.66,-2.10,.60)).lerp(Vector((-.10,-.55,z+R*math.tan(math.radians(4.15)))),u); k=e((t-T0+.1)/.8)
    s=lambda a,b,c:math.sin(t*a+b)*c; return P+Vector((s(9.1,0,.006),0,s(13.7,1,.007)))*k,A+Vector((s(7.3,2,.020),0,s(11.9,.5,.022)))*k*(R/11),curva([(0,52),(1.5,47),(5.1,50)],t)
_T=[]
def fbm(x,y,o=5,k=0): # ruido suave 0..1, con curva continua (sin escalones)
    from scipy import ndimage as nd
    if not _T:
        r=np.random.default_rng(11)
        for _ in range(3): t=nd.gaussian_filter(r.normal(size=(256,256)),1.6,mode='wrap'); _T.append(nd.spline_filter((t-t.mean())/t.std(),order=3,mode='grid-wrap'))
    x,y=np.asarray(x,float),np.asarray(y,float); s=0; a=1.; z=0.
    for i in range(o): s=s+a*nd.map_coordinates(_T[(i+k)%3],[(y*2**i*8+91*i).ravel(),(x*2**i*8+37*i).ravel()],order=3,mode='grid-wrap',prefilter=False).reshape(x.shape); z+=a; a*=.5
    return np.clip(.5+s/z*.42,0,1)
def dunas(x,y): # relieve grande: llano junto al coche, cordones de dunas que crecen con la distancia
    d=np.hypot(np.maximum(np.abs(x)-1,0),np.maximum(np.maximum(y-6,-38-y),0)); w=np.clip((d-7)/60,0,1); w=w*w*(3-2*w); q=lambda n,s:np.clip(1-(np.sqrt((2*n-1)**2+.0100)-.10)*s,0,1)**1.35
    f=np.abs(np.mod(np.arctan2(x-5,y+33)+.4028+np.pi,2*np.pi)-np.pi); v=.40+1.55*np.clip((f-.045)/.17,0,1)**1.2 # valle abierto hacia el sol
    a=q(fbm(x/330+3.1,y/190+7.7,2),1.9)*np.minimum(.056*d,70)*v; b=q(fbm(x/150+1.3,y/78+2.2,2,1),1.7)*np.minimum(.022*d,2.4); c=(fbm(x/15+5,y/9+1,2,2)-.5)*.42*np.clip((d-1.2)/9,0,1)
    return (a+b)*w+c
def rizos(x,y): # rizos del viento
    n=fbm(x*.26+4,y*.20+9,3)-.5; m=fbm(x*.10+1,y*.10+2,2,1); f=2*np.pi*(y+n*.36+x*.10)/(.200+.012*m); a=.0100*(.72+.62*fbm(x*.5+2,y*.4+5,2,2)); g=2*np.pi*(y+n*.95+x*.22+.6*np.sin(x*.31+1))/(.92+.06*m); b=.024*(.55+.45*np.clip(1.9*fbm(x*.16+7,y*.12+3,2,1)-.35,0,1)); return a*(np.sin(f)+.34*np.sin(2*f+.9))+b*(np.sin(g)+.38*np.sin(2*g+1.))
def malla(n,V,nx,ny,m):
    i=np.arange(nx*ny).reshape(ny,nx); q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); me=bpy.data.meshes.new(n); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(q.size); me.loops.foreach_set('vertex_index',q.astype(np.int32).ravel()); me.polygons.add(len(q)); me.polygons.foreach_set('loop_start',np.arange(0,q.size,4,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(q),bool)); me.update(); me.materials.append(m); o=bpy.data.objects.new(n,me); bpy.context.collection.objects.link(o); return o
def arena():
    from pulido import nuevo
    g=nuevo('Arena',(.46,.265,.135),.82,0.,Sheen_Weight=.25,Sheen_Roughness=.45,Sheen_Tint=(1,.72,.45,1)); co=g.obj(); a=g.ruido(co,.55,5,.6); b=g.ruido(co,7,4,.6); g.l(g.rampa(g.M('ADD',g.M('MULTIPLY',a,.7),g.M('MULTIPLY',b,.3)),[(.32,(.36,.195,.092)),(.5,(.47,.275,.140)),(.68,(.57,.36,.20))]),g.b.inputs['Base Color'])
    g.bump(g.M('ADD',g.M('MULTIPLY',g.ruido(co,34,3,.6),.7),g.M('MULTIPLY',g.ruido(co,260,2,.7),.3)),.45,.006); return g.m
def suelo():
    m=arena(); x=np.concatenate([np.arange(-15,-5,.12),np.arange(-5,6.5,.055),np.arange(6.5,12.01,.12)]); y=np.arange(-41,13.01,.0175); X,Y=np.meshgrid(x,y); borde=np.minimum(np.minimum(X+15,12-X),np.minimum(Y+41,13-Y)); Z=dunas(X,Y)+rizos(X,Y)*np.clip(borde/2,0,1)-.004; malla('Suelo',np.stack([X,Y,Z],-1).reshape(-1,3),len(x),len(y),m)
    r=np.concatenate([[.01],np.geomspace(3,12,60)[:-1],np.geomspace(12,900,760)[:-1],np.geomspace(900,7000,90)]); g_=math.radians; th=np.concatenate([np.arange(g_(-85),g_(40),g_(.13)),np.arange(g_(40),g_(275.01),g_(2.5))]); R,T=np.meshgrid(r,th); X=R*np.sin(T); Y=-14+R*np.cos(T); d=np.minimum(np.minimum(X+15,12-X),np.minimum(Y+41,13-Y)); Z=dunas(X,Y)-.004-.30*np.clip(d/1.0,0,1); malla('Dunas',np.stack([X,Y,Z],-1).reshape(-1,3),len(r),len(th),m)
def rueda_libre(root,rig): # frenos y llantas giran con su rueda; las pinzas no
    O=bpy.data.objects; W=[O[n] for n in('WheelFrontL','WheelFrontR','WheelRearL','WheelRearR')]
    for w in W: w.rotation_mode='XYZ'
    W[0].rotation_euler=W[2].rotation_euler; W[1].rotation_euler=W[3].rotation_euler; bpy.context.view_layer.update()
    for o in list(O):
        if 'BrakeDisc' in o.name: w=O['Wheel'+o.name[5:-9]]; mw=o.matrix_world.copy(); o.parent=w; o.matrix_parent_inverse.identity(); o.matrix_world=mw
        if 'BrakePad' in o.name: mw=o.matrix_world.copy(); o.parent=root; o.matrix_world=mw
        g_={'Mesh_89':'WheelFrontL','Mesh_91':'WheelFrontR','Mesh_93':'WheelRearL','Mesh_95':'WheelRearR'}.get(o.name,o.name[:-6] if o.name.endswith('RimAro') else None)
        if g_: mw=o.matrix_world.copy(); o.parent=O[g_]; o.matrix_parent_inverse.identity(); o.matrix_world=mw
    root.parent=rig; return W
def cielo(): # el cielo del eclipse como luz ambiente (el que se ve se pinta en eclipse.py)
    world((0,0,0),1.); w=bpy.context.scene.world; nt=w.node_tree; b=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB'); q=r.color_ramp.elements; nt.links.new(tc.outputs['Generated'],s.inputs[0]); nt.links.new(s.outputs[2],r.inputs[0]); q[0].position=0; q[0].color=(1.10,.46,.17,1); q[1].position=1; q[1].color=(.030,.045,.13,1)
    for p,c in((.05,(.92,.36,.14)),(.13,(.42,.17,.13)),(.28,(.12,.095,.17)),(.55,(.050,.062,.16))): x=q.new(p); x.color=(*c,1)
    nt.links.new(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=.62; w.cycles_visibility.camera=False
def build():
    root,NV=monta(); O=bpy.data.objects; M=bpy.data.materials; import pulido,detalle,estreno as ES_; co=pulido.pintura('PinturaCobre',(.62,.25,.085),(.88,.45,.17)); cf=detalle.recorta(pulido.pintura('PinturaCobre frontal',(.62,.25,.085),(.88,.45,.17)))
    for o in O:
        if o.type=='MESH':
            for k,m in enumerate(o.data.materials):
                if m and m.name=='Pintura': o.data.materials[k]=co
                if m and m.name=='Pintura frontal': o.data.materials[k]=cf
    rig=O.new('Rig',None); bpy.context.collection.objects.link(rig); W=rueda_libre(root,rig); r0=[tuple(w.rotation_euler) for w in W]; suelo(); cielo()
    L=ES_.luces(.40); c_=bpy.data.collections['SinSuelo']; c_.objects.link(O['Dunas'])
    for q in c_.collection_objects: q.light_linking.link_state='EXCLUDE'
    for l in L.values(): l.parent=rig
    FA=ES_.faros(rig,900); s=bpy.data.lights.new('sol','SUN'); s.color=(1,.70,.40); s.angle=math.radians(4.5); so=O.new('sol',s); bpy.context.collection.objects.link(so); so.rotation_mode='QUATERNION'; so.rotation_quaternion=SOL.to_track_quat('Z','Y')
    mat_in(M['Headlight'],'Emission Strength').default_value=27; c=cam(50); c.rotation_mode='QUATERNION'; c.data.dof.use_dof=True; c.data.clip_end=20000; c.data.clip_start=.02; pq=None
    for f in range(F0-2,F0+N+3):
        t=(f-F0)/FPS; y=avance(t); rig.location=(0,y,.0016*math.sin(t*31)*e((t-T0)/.6)); rig.keyframe_insert('location',frame=f)
        for k,(w,r) in enumerate(zip(W,r0)): w.rotation_euler=(r[0]+giro(t,k>1),r[1],r[2]); w.keyframe_insert('rotation_euler',index=0,frame=f)
        p,a,ln=camara(t); g=float(dunas(np.array([p.x]),np.array([p.y+y]))[0]); c.location=p+Vector((0,y,g)); aim(c,a+Vector((0,y,g*.6))); q=c.rotation_quaternion.copy()
        if pq is not None and q.dot(pq)<0: q=-q; c.rotation_quaternion=q
        pq=q; c.data.lens=ln; c.data.dof.focus_distance=max(1.1,(Vector((.55,-2.2,.6))-p).length); c.data.dof.aperture_fstop=4.
        s.energy=SOLE(t)
        for o,k in((c,'location'),(c,'rotation_quaternion'),(c.data,'lens'),(c.data.dof,'focus_distance'),(s,'energy')): o.keyframe_insert(k,frame=f)
    return None
