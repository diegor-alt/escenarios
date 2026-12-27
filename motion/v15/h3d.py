# objetos 3D para los vídeos: h3d.py <objeto> <ini> <fin> [px] [muestras]  → seq/<objeto>/NNN.webp (vuelta completa en 96 fotogramas)
import bpy,sys,math,os,numpy as np,cv2,bmesh
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
ob,i0,i1=a[0],int(a[1]),int(a[2]); PX=int(a[3]) if len(a)>3 else 800; SP=int(a[4]) if len(a)>4 else 40; N=96
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=SP; S.cycles.use_denoising=True; S.cycles.max_bounces=14; S.cycles.transmission_bounces=12; S.cycles.caustics_reflective=False; S.cycles.caustics_refractive=False; S.cycles.sample_clamp_indirect=6
S.render.film_transparent=True; S.cycles.film_transparent_glass=True; S.render.resolution_x=S.render.resolution_y=PX; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; S.view_settings.exposure=.25
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.012,.012,.016,1)
def mat(n,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    for q,v in k.items():
        q=q.replace('_',' '); 
        if q in b.inputs: b.inputs[q].default_value=v
        else: print('sin',q)
    return m
def luz(loc,rot,sx,sy,e,c=(1,1,1)):
    L=bpy.data.lights.new('l','AREA'); L.shape='RECTANGLE'; L.size=sx; L.size_y=sy; L.energy=e; L.color=c; o=bpy.data.objects.new('l',L); o.location=loc; S.collection.objects.link(o)
    from mathutils import Vector; o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
raiz=bpy.data.objects.new('raiz',None); S.collection.objects.link(raiz)
def pega(o,m=None):
    o.parent=raiz
    if m: o.data.materials.append(m)
    return o
def curva(P,ext,bev,res=5):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=res
    for Q in P:
        s=c.splines.new('POLY'); s.points.add(len(Q)-1); s.use_cyclic_u=True
        for i,(x,y) in enumerate(Q): s.points[i].co=(x,y,0,1)
    o=bpy.data.objects.new('c',c); S.collection.objects.link(o); return o
def contorno(im,esc,suav=5):
    im=cv2.GaussianBlur(im,(0,0),suav); _,b=cv2.threshold(im,127,255,0); C,_=cv2.findContours(b,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); R=[]
    for c in C:
        c=c[:,0,:].astype(float)
        if len(c)<40: continue
        k=9; e=np.r_[c[-k:],c,c[:k]]; g=np.exp(-np.linspace(-2,2,2*k+1)**2); g/=g.sum(); c=np.c_[np.convolve(e[:,0],g,'valid'),np.convolve(e[:,1],g,'valid')][::4]
        h=im.shape[0]/2; R.append([((x-h)/h*esc,-(y-h)/h*esc) for x,y in c])
    return R
def suave(o,b=.04,s=4):
    if b: m=o.modifiers.new('b','BEVEL'); m.width=b; m.segments=s; m.limit_method='ANGLE'
    for p in o.data.polygons: p.use_smooth=True
    return o
def prim(f,**k): f(**k); return bpy.context.object
cam=bpy.data.cameras.new('c'); cam.lens=85; co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co; co.location=(0,-9,0); co.rotation_euler=(math.pi/2,0,0); eje='Z'; inc=(0,0,0)
if ob in('chispa','oro'):
    im=np.zeros((1600,1600),np.uint8); c=800
    for k in range(12):
        an=k*math.pi/6; l=(.86+.14*math.sin(((k-12) if k>5 else k)*2.6+1))*735; d=np.array([math.cos(an),math.sin(an)]); n=np.array([-d[1],d[0]]); p=lambda r,w:(c+d*r+n*w); cv2.fillPoly(im,[np.array([p(0,30),p(l-44,46),p(l-44,-46),p(0,-30)]).astype(np.int32)],255); cv2.circle(im,tuple(int(v) for v in p(l-46,0)),46,255,-1)
    cv2.circle(im,(c,c),118,255,-1); o=curva(contorno(im,1.55,6),.075,.055,6); o.rotation_euler=(math.pi/2,0,0)
    m=mat('g',Base_Color=(1,.36,.12,1),Roughness=.06,IOR=1.45,Transmission_Weight=.9,Coat_Weight=1.,Coat_Roughness=.02,Emission_Color=(1,.20,.04,1),Emission_Strength=.30) if ob=='chispa' else mat('o',Base_Color=(1.,.36,.14,1),Metallic=1.,Roughness=.17,Coat_Weight=.5,Coat_Roughness=.03)
    if ob=='chispa': S.cycles.film_transparent_glass=False; W.node_tree.nodes['Background'].inputs[0].default_value=(.10,.045,.03,1)
    S.view_settings.view_transform='Standard'; S.view_settings.look='None'; S.view_settings.exposure=-.35
    pega(o,m); luz((0,4.2,0),0,9,9,900,(1,.40,.12)) if ob=='chispa' else luz((.8,-8.5,1.6),0,5,3,130,(1,.8,.65))
    luz((-4,-4,4),0,.7,6,620); luz((4.5,-3,1),0,.5,7,520,(1,.72,.5)); luz((0,-5,5.5),0,6,.6,520); luz((-3,4,-3),0,5,.8,420,(1,.5,.25)); luz((3,4,3),0,.6,5,420,(.75,.85,1)); luz((0,-6,-4.5),0,5,.4,160)
if ob=='mancuerna':
    cr=mat('cr',Base_Color=(.86,.88,.9,1),Metallic=1.,Roughness=.11); gm=mat('gm',Base_Color=(.012,.012,.013,1),Roughness=.42,Coat_Weight=.35,Coat_Roughness=.22); gr=mat('gr',Base_Color=(.7,.72,.75,1),Metallic=1.,Roughness=.24)
    nt=gr.node_tree; t=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,0); w=nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=17; w.bands_direction='DIAGONAL'; w2=nt.nodes.new('ShaderNodeTexWave'); w2.inputs['Scale'].default_value=17; w2.bands_direction='DIAGONAL'; mp2=nt.nodes.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(-1,1,1); mx=nt.nodes.new('ShaderNodeMath'); mx.operation='ADD'; bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.55; bu.inputs['Distance'].default_value=.02
    nt.links.new(t.outputs['Object'],mp.inputs[0]); nt.links.new(t.outputs['Object'],mp2.inputs[0]); nt.links.new(mp.outputs[0],w.inputs[0]); nt.links.new(mp2.outputs[0],w2.inputs[0]); nt.links.new(w.outputs[1],mx.inputs[0]); nt.links.new(w2.outputs[1],mx.inputs[1]); nt.links.new(mx.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
    g=prim(bpy.ops.mesh.primitive_cylinder_add,radius=.17,depth=1.5,vertices=96,rotation=(0,math.pi/2,0)); pega(suave(g,0),gr)
    for s in(-1,1):
        h=prim(bpy.ops.mesh.primitive_cylinder_add,radius=.66,depth=.72,vertices=6,rotation=(0,math.pi/2,0),location=(s*1.08,0,0)); pega(suave(h,.10,6),gm)
        r=prim(bpy.ops.mesh.primitive_cylinder_add,radius=.27,depth=.10,vertices=96,rotation=(0,math.pi/2,0),location=(s*.68,0,0)); pega(suave(r,.02,3),cr)
        r=prim(bpy.ops.mesh.primitive_torus_add,major_radius=.40,minor_radius=.028,major_segments=128,rotation=(0,math.pi/2,0),location=(s*1.445,0,0)); pega(suave(r,0),cr)
        f=bpy.data.curves.new('t','FONT'); f.body='20'; f.size=.40; f.align_x='CENTER'; f.align_y='CENTER'; f.extrude=.02; f.bevel_depth=.005; q=bpy.data.objects.new('t',f); S.collection.objects.link(q); q.location=(s*1.445,0,0); q.rotation_euler=(math.pi/2,0,s*math.pi/2); pega(q,cr)
    inc=(.0,.42,.0); luz((-3.5,-4,4),0,.8,6,700); luz((4.5,-2.5,.5),0,.5,7,620); luz((0,-4,5.5),0,6,.7,620); luz((-3,4.5,1),0,.6,6,900,(.75,.85,1)); luz((3,4.5,-1),0,.6,6,700); luz((0,-6,-5),0,6,.4,130)
if ob=='nucleo':
    me=mat('me',Base_Color=(.30,.34,.38,1),Metallic=1.,Roughness=.24); os_=mat('os',Base_Color=(.03,.035,.045,1),Metallic=1.,Roughness=.32); lu=mat('lu',Base_Color=(0,0,0,1),Emission_Color=(.06,.62,1.,1),Emission_Strength=3.2); l2=mat('l2',Base_Color=(0,0,0,1),Emission_Color=(.35,.85,1.,1),Emission_Strength=7.); au=mat('au',Base_Color=(1,.55,.22,1),Metallic=1.,Roughness=.2)
    T=lambda R,r,m,y=0:pega(suave(prim(bpy.ops.mesh.primitive_torus_add,major_radius=R,minor_radius=r,major_segments=160,minor_segments=24,rotation=(math.pi/2,0,0),location=(0,y,0)),0),m)
    T(1.5,.10,me); T(1.5,.028,lu,-.10); T(1.22,.05,os_); T(1.02,.02,lu,-.02); T(.62,.07,me); T(.46,.035,l2,-.03); T(.30,.05,os_)
    for k in range(12):
        an=k*math.pi/6; x,z=math.cos(an)*1.24,math.sin(an)*1.24; b=prim(bpy.ops.mesh.primitive_cube_add,size=1,location=(x,0,z),rotation=(0,-an,0),scale=(.30,.30,.24)); pega(suave(b,.03,4),me)
        for d in(-.055,0,.055):
            q=prim(bpy.ops.mesh.primitive_torus_add,major_radius=.165,minor_radius=.016,location=(x-math.sin(an)*d*1.1*-1,0,z-math.cos(an)*d*-1.1*-1),rotation=(math.pi/2,0,0)); q.rotation_euler=(0,-an,0); q.scale=(1.05,1.0,1); pega(suave(q,0),au)
        a2=an+math.pi/12; b=prim(bpy.ops.mesh.primitive_cylinder_add,radius=.022,depth=.42,location=(math.cos(a2)*.84,0,math.sin(a2)*.84),rotation=(0,math.pi/2-a2,0)); pega(suave(b,0),lu if k%2 else me)
    e=prim(bpy.ops.mesh.primitive_uv_sphere_add,radius=.24,segments=64,ring_count=32); pega(suave(e,0),l2)
    luz((-4,-4,4),0,.8,6,300,(.8,.92,1)); luz((4.5,-3,1),0,.5,7,300,(1,.7,.45)); luz((0,4,4),0,5,.6,420,(.5,.8,1)); luz((0,-5,-5),0,5,.5,120)
if ob=='cursor':
    S.view_settings.view_transform='Standard'; S.view_settings.look='None'; S.view_settings.exposure=-.6
    im=np.zeros((1600,1600),np.uint8); P=np.array([(40,24),(40,178),(80,142),(106,202),(136,189),(110,130),(162,128)])*7.6+np.array([40,-60]); cv2.fillPoly(im,[P.astype(np.int32)],255); o=curva(contorno(im,1.55,16),.12,.10,8); o.rotation_euler=(math.pi/2,0,0)
    pega(o,mat('c',Base_Color=(.80,.10,.02,1),Roughness=.10,Coat_Weight=1.,Coat_Roughness=.03,Metallic=.0,Transmission_Weight=.0)); luz((-4,-4,4),0,.8,6,560); luz((4.5,-3,1),0,.5,7,420,(1,.85,.75)); luz((0,-5,5.5),0,6,.6,420); luz((-3,4,-3),0,5,.8,400,(1,.6,.35)); luz((3,4,3),0,.6,5,400); luz((0,-6,-4.5),0,5,.4,160)
if ob=='cartucho':
    S.view_settings.view_transform='Standard'; S.view_settings.look='None'; S.view_settings.exposure=-.7
    cu=mat('cu',Base_Color=(.045,.04,.045,1),Roughness=.28,Coat_Weight=.6,Coat_Roughness=.1); et=mat('et',Base_Color=(.72,.10,.02,1),Roughness=.35,Coat_Weight=1.,Coat_Roughness=.05); au=mat('au',Base_Color=(1,.62,.24,1),Metallic=1.,Roughness=.18); bl=mat('bl',Base_Color=(1,.95,.88,1),Roughness=.4,Emission_Color=(1,.85,.7,1),Emission_Strength=.8)
    c=lambda l,s,m,b=.05:pega(suave(prim(bpy.ops.mesh.primitive_cube_add,size=1,location=l,scale=s),b,5),m)
    c((0,0,.1),(2.1,.42,2.3),cu,.09); c((0,0,-1.16),(1.62,.26,.42),cu,.03); c((0,-.215,.26),(1.72,.03,1.62),et,.012); c((0,.215,.26),(1.72,.03,1.62),et,.012)
    for k in range(9): c((-.64+k*.16,-.135,-1.18),(.09,.02,.34),au,.004); c((-.64+k*.16,.135,-1.18),(.09,.02,.34),au,.004)
    for k in range(4):
        for s in(-1,1): c((s*1.05,0,.75-k*.13),(.03,.34,.05),cu,.01)
    im=np.zeros((1200,1200),np.uint8); q=600
    for k in range(12):
        an=k*math.pi/6; l=(.86+.14*math.sin(((k-12) if k>5 else k)*2.6+1))*540; d=np.array([math.cos(an),math.sin(an)]); n=np.array([-d[1],d[0]]); p=lambda r,w:(q+d*r+n*w); cv2.fillPoly(im,[np.array([p(0,24),p(l,36),p(l,-36),p(0,-24)]).astype(np.int32)],255)
    cv2.circle(im,(q,q),90,255,-1)
    for s in(-1,1): o=curva(contorno(im,.62,4),.006,.004,2); o.location=(0,s*.236,.26); o.rotation_euler=(math.pi/2,0,0); pega(o,bl)
    inc=(.0,.0,.0); luz((-4,-4,4),0,.8,6,520); luz((4.5,-3,1),0,.5,7,460,(1,.85,.75)); luz((0,-5,5.5),0,6,.6,460); luz((-3,4,-3),0,5,.8,420,(1,.6,.35)); luz((3,4,3),0,.6,5,520); luz((0,-6,-4.5),0,5,.4,160)
D=f'/home/user/motion/v15/seq/{ob}'; os.makedirs(D,exist_ok=True); tmp=f'/tmp/claude-0/s/805329790446/scratchpad/v15/{ob}_{i0}.png'; paso=int(a[5]) if len(a)>5 else 1
piv=bpy.data.objects.new('piv',None); S.collection.objects.link(piv); raiz.parent=piv; raiz.rotation_euler=inc; import time; t=time.time()
for i in range(i0,i1,paso):
    piv.rotation_euler=(0,0,2*math.pi*i/N); S.render.filepath=tmp; bpy.ops.render.render(write_still=True); im=cv2.imread(tmp,-1); cv2.imwrite(f'{D}/{i:03d}.webp' if paso==1 else f'{D}/p{i:03d}.png',im,[cv2.IMWRITE_WEBP_QUALITY,92] if paso==1 else [])
print(ob,'ok',round((time.time()-t)/max(1,len(range(i0,i1,paso))),2),'s/f')
