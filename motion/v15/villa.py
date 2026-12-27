# villa moderna al atardecer: villa.py <ini> <fin> [ancho] [muestras] [paso]  → seq/villa/NNN.webp (48 fotogramas: de la tarde a la noche con luces)
import bpy,sys,math,os,numpy as np,cv2,time
from mathutils import Vector,noise
a=sys.argv[1:]; i0,i1=int(a[0]),int(a[1]); PX=int(a[2]) if len(a)>2 else 720; SP=int(a[3]) if len(a)>3 else 20; PASO=int(a[4]) if len(a)>4 else 1; N=48
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=SP; S.cycles.use_denoising=True; S.cycles.max_bounces=7; S.cycles.diffuse_bounces=3; S.cycles.sample_clamp_indirect=5; S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
S.render.resolution_x=PX; S.render.resolution_y=PX*16//9; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.render.image_settings.file_format='PNG'
def mat(n,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    for q,v in k.items(): b.inputs[q.replace('_',' ')].default_value=v
    return m
def rug(m,esc,c0,c1,bump=.2,mapa=(1,1,1),coord='Object'):
    nt=m.node_tree; P=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=mapa; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=esc; n.inputs['Detail'].default_value=9; r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*c0,1); r.color_ramp.elements[1].color=(*c1,1); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.72; b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.03; L=nt.links.new; L(t.outputs[coord],mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],P.inputs['Base Color']); L(n.outputs[0],b.inputs['Height']); L(b.outputs[0],P.inputs['Normal']); return m
def caja(x0,x1,y0,y1,z0,z1,m,b=.0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); o=bpy.context.object; o.scale=(x1-x0,y1-y0,z1-z0); bpy.ops.object.transform_apply(scale=True,location=False); o.data.materials.append(m)
    if b: q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=2
    return o
hor=rug(mat('hor',Roughness=.72),1.3,(.60,.57,.52),(.80,.77,.71),.12); mad=rug(mat('mad',Roughness=.46),2.2,(.20,.085,.032),(.44,.21,.085),.25,(1,1,.08)); mad2=rug(mat('mad2',Roughness=.5),2.2,(.17,.075,.03),(.36,.18,.08),.25,(.10,1,1)); pie=rug(mat('pie',Roughness=.38),1.1,(.42,.38,.33),(.60,.56,.50),.08); neg=mat('neg',Base_Color=(.012,.012,.013,1),Metallic=.6,Roughness=.35); vid=mat('vid',Base_Color=(.93,.97,1,1),Roughness=.0,Transmission_Weight=1.,IOR=1.08); par=rug(mat('par',Roughness=.8),1,(.70,.58,.44),(.82,.72,.58),.02); sof=mat('sof',Base_Color=(.55,.50,.44,1),Roughness=.9); cua=mat('cua',Base_Color=(.32,.06,.03,1),Roughness=.6)
# casa: planta baja acristalada, volumen superior volado de madera
caja(-7,7.4,0,9,-.12,.0,pie); caja(-7,7.4,8.6,9,0,3.1,par); caja(-7,-6.7,0,9,0,3.1,hor); caja(7.1,7.4,0,9,0,3.1,hor); caja(-7.5,7.9,-1.9,9.2,3.05,3.42,hor,.02)
caja(-4.9,8.9,-1.2,8.4,6.45,6.80,hor,.02); caja(-4.9,-4.6,-1.2,8.4,3.42,6.5,mad); caja(8.6,8.9,-1.2,8.4,3.42,6.5,mad); caja(-4.6,8.6,8.1,8.4,3.42,6.5,par)
for i in range(22): caja(-4.55+i*.20,-4.55+i*.20+.11,-1.15,-.98,3.42,6.45,mad)
for i in range(6): x=-6.7+i*2.76; caja(x-.035,x+.035,.02,.12,0,3.05,neg)
for i in range(5): x=-.10+i*2.17; caja(x-.03,x+.03,-.62,-.54,3.42,6.45,neg)
caja(-6.7,7.1,.05,.08,.0,3.05,vid); caja(-.1,8.6,-.60,-.57,3.42,6.45,vid)
caja(.1,8.7,-1.16,-1.13,3.42,4.40,vid); caja(.1,8.7,-1.18,-1.11,4.40,4.44,neg)
# interior
caja(-6,-2.2,4.6,6.0,0,.45,sof,.1); caja(-6,-2.2,5.7,6.1,.4,.95,sof,.1); caja(-5.2,-3.2,2.9,3.8,.25,.33,mad2,.02); caja(1.0,4.6,3.4,4.6,.70,.77,mad2,.01); 
for i in range(4): caja(1.2+i*.88,1.65+i*.88,2.75,3.2,.42,.50,neg,.01); caja(1.2+i*.88,1.65+i*.88,2.72,2.77,.5,.95,neg,.01)
caja(-1.6,.2,8.5,8.58,.9,2.4,cua); caja(5.2,6.9,8.2,8.6,0,2.6,mad2); caja(2.2,5.6,4.6,7,3.42,3.95,sof,.12); caja(2.0,5.8,7.0,7.2,3.42,4.9,mad2,.02)
LU=[]
def lamp(loc,sx,sy,e,c=(1,.55,.22),rot=(0,0,0)):
    L=bpy.data.lights.new('l','AREA'); L.shape='RECTANGLE'; L.size=sx; L.size_y=sy; L.color=c; o=bpy.data.objects.new('l',L); o.location=loc; o.rotation_euler=rot; S.collection.objects.link(o); LU.append((L,e)); return o
em=mat('em',Base_Color=(0,0,0,1),Emission_Color=(1,.62,.28,1),Emission_Strength=0)
for x in(-5.2,-2.0,1.4,4.8): lamp((x,4.2,3.0),2.0,3.0,190)
for x in(1.6,5.8): lamp((x,3.2,6.4),2.4,3.0,190)
for x in(-6,-3,0,3,6): lamp((x,-1.0,3.03),.25,.25,26); 
caja(-7.3,7.7,-1.86,-1.80,3.09,3.13,em); caja(-4.7,8.7,-1.18,-1.12,6.46,6.49,em)
for i in range(3):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,location=(1.9+i*.9,4,2.0)); bpy.context.object.data.materials.append(em); caja(1.895+i*.9,1.905+i*.9,3.995,4.005,2.1,3.05,neg)
# terraza, piscina y horizonte
caja(-9,-3.6,-22,0,-.14,-.02,pie); caja(5.6,12,-22,0,-.14,-.02,pie); caja(-9,12,-2.6,0,-.14,-.02,pie)
for k in range(9): caja(-9,-3.6,-22+k*2.4,-22+k*2.4+.02,-.03,-.015,neg)
ag=mat('ag',Base_Color=(.55,.80,.86,1),Roughness=.0,IOR=1.33,Transmission_Weight=1.,Specular_IOR_Level=.8); nt=ag.node_tree; t=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,.55,1); n=nt.nodes.new('ShaderNodeTexNoise'); n.noise_dimensions='4D'; n.inputs['Scale'].default_value=1.25; n.inputs['Detail'].default_value=3; b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.075; b.inputs['Distance'].default_value=.25; L=nt.links.new; L(t.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector']); L(n.outputs[0],b.inputs['Height']); L(b.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal']); OLA=n
bpy.ops.mesh.primitive_plane_add(size=1,location=(1,-12.3,-.10)); o=bpy.context.object; o.scale=(9.2,19.4,1); bpy.ops.object.transform_apply(scale=True,location=False); o.data.materials.append(ag)
bal=rug(mat('bal',Roughness=.4),3,(.05,.25,.32),(.10,.40,.46),.02); caja(-3.6,5.6,-22,-2.6,-1.7,-1.5,bal); caja(-3.62,-3.6,-22,-2.6,-1.7,-.06,bal); caja(5.6,5.62,-22,-2.6,-1.7,-.06,bal); caja(-3.6,5.6,-2.62,-2.6,-1.7,-.06,bal)
for y in(-5,-9,-13): 
    for s,x in((1,-3.5),(-1,5.5)): lamp((x,y,-.8),.3,.3,30,(.45,.88,1),(0,-s*math.pi/2,0))
hie=rug(mat('hie',Roughness=.9),6,(.030,.055,.012),(.075,.11,.026),.6); caja(-60,60,9,70,-.3,-.16,hie); caja(-60,-9,-30,70,-.3,-.16,hie); caja(12,60,-30,70,-.3,-.16,hie)
for k,(y,h,c) in enumerate([(75,11,(.040,.045,.055)),(110,19,(.055,.062,.080)),(160,30,(.075,.085,.115))]):
    V=[];F=[];n_=160
    for i in range(n_+1): x=(i/n_-.5)*y*4; z=h*(.35+.55*noise.noise(Vector((x*.020,k*7,0)))+.25*noise.noise(Vector((x*.06,k*7,1)))+.10*noise.noise(Vector((x*.2,k,2)))); V+=[(x,y,-2),(x,y+4,max(z,-1)+h*.30)]
    for i in range(n_): F.append((i*2,i*2+2,i*2+3,i*2+1))
    me=bpy.data.meshes.new('mo'); me.from_pydata(V,[],F); o=bpy.data.objects.new('mo',me); S.collection.objects.link(o); me.materials.append(mat('mo',Base_Color=(*c,1),Roughness=1.))
# olivos: tronco y miles de hojas
hoj=rug(mat('hoj',Roughness=.5,Subsurface_Weight=.0),3,(.045,.075,.022),(.17,.21,.085),0); tro=rug(mat('tro',Roughness=.9),5,(.07,.05,.035),(.18,.13,.09),.8); rn=np.random.RandomState(4)
def arbol(x,y,H,R):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=.13; c.bevel_resolution=4; cen=[]
    for k in range(7):
        s_=c.splines.new('NURBS'); s_.points.add(4); an=k*.9+rn.rand(); e=Vector((math.cos(an)*R*(.35+.45*rn.rand()),math.sin(an)*R*(.35+.45*rn.rand()),H*(.72+.32*rn.rand()))); cen.append(e)
        for i in range(5): t=i/4; p=Vector((.12*math.sin(t*5+x),.1*math.cos(t*4),H*.45*t)) if t<.5 else Vector((0,0,H*.32)).lerp(e,(t-.5)*2); s_.points[i].co=(*p,1); s_.points[i].radius=1.25-1.0*t
        s_.use_endpoint_u=True
    o=bpy.data.objects.new('t',c); o.location=(x,y,-.1); S.collection.objects.link(o); c.materials.append(tro)
    V=[];F=[]
    for q in range(15000):
        e=cen[rn.randint(7)]; d=rn.randn(3); d/=np.linalg.norm(d); p=np.array(e)+d*R*.52*rn.rand()**.45*np.array([1,1,.72]); u=rn.randn(3); u/=np.linalg.norm(u); w=np.cross(u,rn.randn(3)); w/=np.linalg.norm(w)+1e-6; l=.085; g=.021; k=len(V); V+=[tuple(p-u*l),tuple(p+w*g),tuple(p+u*l),tuple(p-w*g)]; F.append((k,k+1,k+2,k+3))
    me=bpy.data.meshes.new('h'); me.from_pydata(V,[],F); o=bpy.data.objects.new('h',me); o.location=(x,y,-.1); S.collection.objects.link(o); me.materials.append(hoj)
arbol(-8.6,-1.2,5.6,2.3); arbol(10.8,-3.0,5.0,2.1); arbol(-12,6,6.8,2.8); arbol(13.5,7,6.4,2.7)
for x in(-6.6,-5.2): caja(x-.36,x+.36,-9.3,-7.3,.16,.30,sof,.05); caja(x-.36,x+.36,-7.5,-7.2,.28,.75,sof,.05); caja(x-.33,x+.33,-9.2,-7.4,.0,.14,mad2)
# cielo
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; nt=W.node_tree; bg=nt.nodes['Background']; t=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB'); no=nt.nodes.new('ShaderNodeTexNoise'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.3,1.3,7); no.inputs['Scale'].default_value=1.6; no.inputs['Detail'].default_value=9; no.inputs['Roughness'].default_value=.58; nr=nt.nodes.new('ShaderNodeValToRGB'); nr.color_ramp.elements[0].position=.50; nr.color_ramp.elements[1].position=.78; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; L=nt.links.new; L(t.outputs['Generated'],sp.inputs[0]); L(sp.outputs[2],r.inputs[0]); L(t.outputs['Generated'],mp.inputs[0]); L(mp.outputs[0],no.inputs['Vector']); L(no.outputs[0],nr.inputs[0]); L(nr.outputs[0],mx.inputs[0]); L(r.outputs[0],mx.inputs[6]); L(mx.outputs[2],bg.inputs[0])
E=r.color_ramp.elements
while len(E)<5: E.new(.5)
CI=[(0.,(1.,.42,.13),(.30,.10,.10)),(.045,(1.,.50,.20),(.34,.13,.14)),(.14,(.86,.47,.34),(.12,.09,.17)),(.34,(.33,.36,.52),(.030,.045,.12)),(.8,(.10,.18,.38),(.008,.014,.05))]
sol=bpy.data.lights.new('s','SUN'); sol.angle=.02; so=bpy.data.objects.new('s',sol); S.collection.objects.link(so)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co; cam.lens=29; cam.sensor_fit='HORIZONTAL'; cam.sensor_width=24
os.makedirs('/home/user/motion/v15/seq/villa',exist_ok=True); tmp=f'/tmp/claude-0/s/805329790446/scratchpad/v15/villa_{i0}.png'; ss=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x))); T=time.time()
for i in range(i0,i1,PASO):
    u=i/(N-1); no_=ss(u*1.25); luces=ss((u-.42)/.16)
    for e,(p,A,B) in zip(E,CI): e.position=p; e.color=tuple(A[k]*(1-no_)+B[k]*no_ for k in range(3))+(1,)
    mx.inputs[7].default_value=tuple([1.,.62,.42][k]*(1-no_)+[.20,.10,.16][k]*no_ for k in range(3))+(1,); mp.inputs['Location'].default_value=(u*.5,0,0); bg.inputs[1].default_value=1.05*(1-no_)+.55*no_
    sol.energy=5.5*(1-ss(u*1.9)); sol.color=(1,.60,.30); so.rotation_euler=(math.radians(76+10*u),0,math.radians(-58))
    for L_,e in LU: L_.energy=e*luces
    em.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=9*luces
    OLA.inputs['W'].default_value=u*3.2; S.view_settings.exposure=.75+.30*no_
    m=ss(u); p=Vector((3.6,-23.5,1.15)).lerp(Vector((-.4,-16.8,1.75)),m); q=Vector((.9,0,3.0)).lerp(Vector((.7,0,2.9)),m); co.location=p; co.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler()
    S.render.filepath=tmp; bpy.ops.render.render(write_still=True); cv2.imwrite(f'/home/user/motion/v15/seq/villa/{i:03d}.webp',cv2.imread(tmp),[cv2.IMWRITE_WEBP_QUALITY,93])
print('villa ok',round((time.time()-T)/max(1,len(range(i0,i1,PASO))),2),'s/f')
