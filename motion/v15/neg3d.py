# objetos 3D de la serie de negocios: neg3d.py <objeto> <ini> <fin> [px] [muestras]  → seq/<objeto>/NNN.webp (vuelta completa en 96 fotogramas)
import bpy,sys,math,os,numpy as np,cv2,bmesh
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
ob,i0,i1=a[0],int(a[1]),int(a[2]); PX=int(a[3]) if len(a)>3 else 800; SP=int(a[4]) if len(a)>4 else 40; N=96
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=SP; S.cycles.use_denoising=True; S.cycles.max_bounces=14; S.cycles.transmission_bounces=12; S.cycles.caustics_reflective=False; S.cycles.caustics_refractive=False; S.cycles.sample_clamp_indirect=6
S.render.film_transparent=True; S.cycles.film_transparent_glass=True; S.render.resolution_x=S.render.resolution_y=PX; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.35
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

import mathutils
from mathutils import Vector,noise
CAPA=a[5] if len(a)>5 else ''; PASO=int(a[6]) if len(a)>6 else 1
cam=bpy.data.cameras.new('c'); cam.lens=85; co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co
def mira(p,q=(0,0,0),l=85): co.location=p; co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cam.lens=l
CAP={}
def capa(n,o,m=None): pega(o,m); CAP.setdefault(n,[]).append(o); return o
def malla(n,V,F,m=None,suav=True):
    me=bpy.data.meshes.new(n); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new(n,me); S.collection.objects.link(o)
    if suav:
        for p in me.polygons: p.use_smooth=True
    return o
def nodo(m,t,**k):
    n=m.node_tree.nodes.new(t)
    for q,v in k.items():
        if hasattr(n,q): setattr(n,q,v)
        else: n.inputs[q.replace('_',' ')].default_value=v
    return n
def une(m,a,b): m.node_tree.links.new(a,b)
def ruido_color(m,esc,cols,coord='Object',det=8,rug=.6,bump=0,bd=.03,besc=None):
    P=m.node_tree.nodes['Principled BSDF']; tc=nodo(m,'ShaderNodeTexCoord'); n=nodo(m,'ShaderNodeTexNoise',Scale=esc,Detail=det,Roughness=rug); une(m,tc.outputs[coord],n.inputs['Vector']); r=nodo(m,'ShaderNodeValToRGB'); E=r.color_ramp.elements
    while len(E)<len(cols): E.new(.5)
    for e,(p,c) in zip(E,cols): e.position=p; e.color=(*c,1)
    une(m,n.outputs[0],r.inputs[0]); une(m,r.outputs[0],P.inputs['Base Color'])
    if bump:
        n2=nodo(m,'ShaderNodeTexNoise',Scale=besc or esc*2.5,Detail=10,Roughness=.65); une(m,tc.outputs[coord],n2.inputs['Vector']); b=nodo(m,'ShaderNodeBump',Strength=bump,Distance=bd); une(m,n2.outputs[0],b.inputs['Height']); une(m,b.outputs[0],P.inputs['Normal'])
    return r,tc,P
def despl(o,f):
    for v in o.data.vertices: v.co=Vector(f(v.co.copy()))
    o.data.update(); return o
def rev(perfil,n=128,cerrar=False):
    V=[];F=[];k=len(perfil)
    for i in range(n):
        an=2*math.pi*i/n
        for r,z in perfil: V.append((r*math.cos(an),r*math.sin(an),z))
    for i in range(n):
        for j in range(k-1): a0=i*k+j; b0=((i+1)%n)*k+j; F.append((a0,b0,b0+1,a0+1))
        if cerrar: a0=i*k+k-1; b0=((i+1)%n)*k+k-1; F.append((a0,b0,((i+1)%n)*k,i*k))
    return V,F
rn=np.random.RandomState(5)
def tela(loc,sx,sy,e,c=(1,1,1),hacia=(0,0,0),solo=False):
    # caja de luz: se ve en reflejos y a través del vidrio, no en cámara
    q=prim(bpy.ops.mesh.primitive_plane_add,size=1,location=loc); q.scale=(sx,sy,1); q.rotation_euler=(Vector(hacia)-Vector(loc)).to_track_quat('Z','Y').to_euler(); m=bpy.data.materials.new('e'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(*c,1); g=nt.nodes.new('ShaderNodeTexGradient'); g.gradient_type='SPHERICAL'; t=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.5,1.5,1.5); mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=e*1.8; nt.links.new(t.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],g.inputs[0]); nt.links.new(g.outputs[1],mu.inputs[0]); nt.links.new(mu.outputs[0],em.inputs[1]); nt.links.new(em.outputs[0],o.inputs[0]); q.data.materials.append(m); q.visible_camera=False; q.visible_shadow=False
    if solo: q.visible_diffuse=False
    return q
if ob=='burger':
    N=96; mira((0,-9.2,1.55),(0,0,.02),82)
    pan=mat('pan',Roughness=.30,Coat_Weight=.55,Coat_Roughness=.18,Subsurface_Weight=.12,Subsurface_Radius=(.3,.12,.05),Subsurface_Scale=.2)
    r,tc,P=ruido_color(pan,2.2,[(.25,(.36,.105,.018)),(.55,(.56,.20,.040)),(.8,(.70,.31,.08))],bump=.10,bd=.02,besc=14)
    sep=nodo(pan,'ShaderNodeSeparateXYZ'); une(pan,tc.outputs['Object'],sep.inputs[0]); mr=nodo(pan,'ShaderNodeMapRange'); mr.inputs[1].default_value=.02; mr.inputs[2].default_value=.34; une(pan,sep.outputs[2],mr.inputs[0]); mx=nodo(pan,'ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.86,.56,.24,1); une(pan,mr.outputs[0],mx.inputs[0]); une(pan,r.outputs[0],mx.inputs[7]); une(pan,mx.outputs[2],P.inputs['Base Color'])
    miga=mat('miga',Roughness=.8,Subsurface_Weight=.2,Subsurface_Scale=.1); ruido_color(miga,9,[(.3,(.78,.50,.20)),(.7,(.93,.74,.42))],bump=.5,bd=.05,besc=22)
    V,F=rev([(0,.80),(.35,.79),(.70,.735),(1.0,.62),(1.24,.46),(1.375,.27),(1.40,.12),(1.34,.02),(1.22,-.03)],160); o=malla('p',V,F); m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=2; o.location=(0,0,.52)
    despl(o,lambda c:c*(1+.022*noise.noise(c*1.4)+.006*noise.noise(c*6))); capa('pan1',o,pan)
    V,F=rev([(0,0),(.6,.005),(1.24,0),(1.25,-.02),(0,-.03)],120); o=malla('m',V,F); o.location=(0,0,.50); capa('pan1',o,miga)
    ses=mat('ses',Base_Color=(.93,.76,.47,1),Roughness=.38,Coat_Weight=.3,Subsurface_Weight=.2,Subsurface_Scale=.03)
    k=0;puestos=[]
    while k<150:
        u=rn.rand()**.62*1.16; an=rn.rand()*2*math.pi; x,y=u*math.cos(an),u*math.sin(an)
        if any((x-p)**2+(y-q)**2<.0125 for p,q in puestos): continue
        puestos.append((x,y)); z=np.interp(u,[0,.35,.70,1.0,1.24],[.80,.79,.735,.62,.46]); pend=np.interp(u,[0,.5,1.0,1.2],[0,.13,.52,.8])
        q=prim(bpy.ops.mesh.primitive_uv_sphere_add,radius=.050,segments=16,ring_count=10,location=(x*1.005,y*1.005,.52+z*1.006)); q.scale=(1.35,.74,.45); q.rotation_mode='QUATERNION'; q.rotation_quaternion=mathutils.Quaternion((-math.sin(an),math.cos(an),0),pend)@mathutils.Quaternion((0,0,1),rn.rand()*6.3); capa('pan1',suave(q,0),ses); k+=1
    lec=mat('lec',Roughness=.32,Coat_Weight=.35,Coat_Roughness=.2,Subsurface_Weight=.35,Subsurface_Radius=(.1,.4,.05),Subsurface_Scale=.06); ruido_color(lec,2.6,[(.3,(.10,.30,.012)),(.6,(.26,.52,.03)),(.8,(.56,.74,.16))],bump=.35,bd=.03,besc=9)
    for c in range(2):
        V=[];F=[];NA=420;NR=20
        for i in range(NA):
            an=2*math.pi*i/NA
            for j in range(NR):
                t=j/(NR-1); r=.3+t*(1.22+.10*math.sin(an*3+c*2)+.07*noise.noise(Vector((an*2,c*5,0)))); am=max(0,t-.55)/.45; am=am**1.4
                z=am*(.13*math.sin(an*17+c*1.3+2.2*noise.noise(Vector((math.cos(an)*2,math.sin(an)*2,c))))+.07*math.sin(an*31+c))-.20*am*am+.05*c
                V.append((r*math.cos(an),r*math.sin(an),z))
        for i in range(NA):
            for j in range(NR-1): a0=i*NR+j;b0=((i+1)%NA)*NR+j; F.append((a0,b0,b0+1,a0+1))
        o=malla('l',V,F); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.016; o.location=(0,0,.40); o.rotation_euler=(0,0,c*.4); capa('lechuga',o,lec)
    tom=mat('tom',Roughness=.12,Coat_Weight=.9,Coat_Roughness=.05,Subsurface_Weight=.35,Subsurface_Radius=(.5,.06,.03),Subsurface_Scale=.12); ruido_color(tom,3,[(.3,(.55,.020,.008)),(.7,(.80,.065,.02))],bump=.08,bd=.02)
    for x,y,z,an in[(-.50,-.42,.305,.05),(.52,-.40,.315,-.06),(0,.50,.30,.03)]:
        q=prim(bpy.ops.mesh.primitive_cylinder_add,radius=.74,depth=.13,vertices=96,location=(x,y,z),rotation=(an,an*.6,0)); capa('tomate',suave(q,.045,5),tom)
    ceb=mat('ceb',Roughness=.18,Coat_Weight=.6,Coat_Roughness=.08,Subsurface_Weight=.3,Subsurface_Scale=.06); ruido_color(ceb,2,[(.35,(.50,.06,.22)),(.62,(.90,.70,.78))],bump=.05)
    for x,y,R in[(-.46,-.55,.62),(.42,-.60,.60),(.0,.45,.66),(-.40,-.50,.44),(.44,-.55,.42)]:
        q=prim(bpy.ops.mesh.primitive_torus_add,major_radius=R,minor_radius=.042,major_segments=110,minor_segments=14,location=(x,y,.215)); q.scale=(1,1,.9); capa('tomate',suave(q,0),ceb)
    que=mat('que',Base_Color=(.93,.40,.022,1),Roughness=.22,Coat_Weight=.5,Coat_Roughness=.12,Subsurface_Weight=.4,Subsurface_Radius=(.5,.25,.04),Subsurface_Scale=.10)
    for c,(rot,z0) in enumerate([(.25,.12),(1.02,-.33)]):
        G=90;V=[];F=[]; L=1.42
        for i in range(G):
            for j in range(G):
                x=(i/(G-1)*2-1)*L; y=(j/(G-1)*2-1)*L; r=math.hypot(x,y); e=max(0,r-1.25); an=math.atan2(y,x)
                rr=r if r<1.25 else 1.25+.20*(1-math.exp(-e*4)); cae=-(e**1.15)*.78-.03*max(0,r-1.0)*math.sin(an*9+c)*(e>0)
                k=rr/r if r>1e-6 else 1; V.append((x*k,y*k,cae+.012*noise.noise(Vector((x*2,y*2,c)))))
        for i in range(G-1):
            for j in range(G-1): F.append((i*G+j,(i+1)*G+j,(i+1)*G+j+1,i*G+j+1))
        o=malla('q',V,F); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.045; m=o.modifiers.new('b','BEVEL'); m.width=.015; m.segments=3; o.location=(0,0,z0); o.rotation_euler=(0,0,rot); capa('queso1' if c==0 else 'queso2',o,que)
    car=mat('car',Roughness=.42,Coat_Weight=.55,Coat_Roughness=.16,Subsurface_Weight=.05,Subsurface_Scale=.05); ruido_color(car,6,[(.25,(.018,.006,.003)),(.52,(.095,.030,.012)),(.78,(.25,.085,.030))],bump=.9,bd=.05,besc=11)
    for n,z in(('carne1',-.12),('carne2',-.565)):
        q=prim(bpy.ops.mesh.primitive_cylinder_add,radius=1.30,depth=.36,vertices=200); bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2 and any(len(f.verts)>4 for f in e.link_faces)],offset=.13,segments=8,affect='EDGES'); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]); bm.to_mesh(q.data); bm.free()
        m=q.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.022; bpy.context.view_layer.objects.active=q; bpy.ops.object.modifier_apply(modifier='r')
        s0=Vector((0,0,z*9)); despl(q,lambda c:c+c.normalized()*(.075*noise.noise(c*2.6+s0)+.055*noise.noise(c*7+s0)+.030*noise.noise(c*17+s0))); q.location=(0,0,z); capa(n,suave(q,0),car)
    V,F=rev([(0,.10),(1.22,.10),(1.34,.05),(1.38,-.08),(1.30,-.24),(1.10,-.31),(0,-.32)],160); o=malla('p2',V,F); m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=2; o.location=(0,0,-.93); despl(o,lambda c:c*(1+.018*noise.noise(c*1.6+Vector((3,1,0))))); pb=pan.copy(); pb.name='panb'; [setattr(n.inputs[1],'default_value',-.05) or setattr(n.inputs[2],'default_value',.55) for n in pb.node_tree.nodes if n.type=='MAP_RANGE']; capa('pan2',o,pb)
    luz((-3.6,-2.6,4.2),0,2.2,2.2,520,(1,.93,.84)); luz((4.4,1.4,2.2),0,.8,4,720,(1,.72,.42)); luz((-4.2,3.0,1.5),0,.8,4,560,(1,.62,.34)); luz((0,-6,.4),0,5,1.2,110,(1,.86,.72)); luz((0,-3,-3.2),0,5,1,70,(1,.7,.45))
if ob=='anillo':
    S.cycles.max_bounces=24; S.cycles.transmission_bounces=20; mira((0,-7.2,5.6),(0,0,.30),78)
    pt=mat('pt',Base_Color=(.93,.92,.90,1),Metallic=1.,Roughness=.075); di=mat('di',Base_Color=(1,1,1,1),Roughness=0.,IOR=2.41,Transmission_Weight=1.); 
    q=prim(bpy.ops.mesh.primitive_torus_add,major_radius=1.18,minor_radius=.105,major_segments=220,minor_segments=32,rotation=(math.pi/2,0,0),location=(0,0,-.55)); q.scale=(1,1,1.25); capa('aro',suave(q,0),pt)
    def brill(R,loc,rot=(0,0,0),n='piedra'):
        V=[];F=[];z1=.30*R*1.05;zg=.0;zp=-.86*R;tab=.55*R
        ring=lambda r,z,k,off:[(r*math.cos(2*math.pi*(i+off)/k),r*math.sin(2*math.pi*(i+off)/k),z) for i in range(k)]
        A=ring(tab,z1,8,0);B=ring(.80*R,z1*.56,8,.5);C=ring(R,.028*R,16,0);D=ring(R,-.028*R,16,0);E=ring(.50*R,zp*.52,8,.5)
        V=A+B+C+D+E+[(0,0,zp)]; a_,b_,c_,d_,e_=0,8,16,32,48; F.append(tuple(range(8)))
        for i in range(8):
            j=(i+1)%8; F+= [(a_+i,b_+i,a_+j)]; F+=[(a_+j,b_+i,c_+(2*j)%16,b_+j)]; F+=[(b_+i,c_+2*i,c_+2*i+1),(b_+i,c_+2*i+1,c_+(2*i+2)%16)]
            F+=[(e_+i,d_+2*i+1,d_+2*i),(e_+i,d_+(2*i+2)%16,d_+2*i+1),(56,e_+i,d_+(2*i+2)%16,e_+j)]
        for i in range(16): F.append((c_+i,d_+i,d_+(i+1)%16,c_+(i+1)%16))
        o=malla('d',V,F,suav=False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.location=loc; o.rotation_euler=rot; capa(n,o,di); return o
    brill(.80,(0,0,1.16))
    for k in range(6):
        an=k*math.pi/3+.26; P=[(.20,.45),(.46,.66),(.70,.98),(.785,1.17),(.745,1.255)]; c=bpy.data.curves.new('g','CURVE'); c.dimensions='3D'; c.bevel_depth=.042; c.bevel_resolution=8; c.use_fill_caps=True; s_=c.splines.new('BEZIER'); s_.bezier_points.add(len(P)-1)
        for i,(r,z) in enumerate(P): p=s_.bezier_points[i]; p.co=(r*math.cos(an),r*math.sin(an),z); p.handle_left_type=p.handle_right_type='AUTO'
        o=bpy.data.objects.new('g',c); S.collection.objects.link(o); capa('aro',o,pt); q=prim(bpy.ops.mesh.primitive_uv_sphere_add,radius=.056,segments=24,ring_count=16,location=(.745*math.cos(an),.745*math.sin(an),1.262)); capa('aro',suave(q,0),pt)
    for z,r in((.70,.46),(.47,.21)): q=prim(bpy.ops.mesh.primitive_torus_add,major_radius=r,minor_radius=.030,major_segments=96,location=(0,0,z)); capa('aro',suave(q,0),pt)
    for s in(-1,1):
        for k in range(8):
            t=.40+k*.155; R=1.315; x,z=s*math.sin(t)*R,math.cos(t)*R-.55; brill(.082,(x,0,z+.0),(0,s*t,0))
            for y in(-.085,.085): q=prim(bpy.ops.mesh.primitive_uv_sphere_add,radius=.020,location=(s*math.sin(t+.075)*R,y,math.cos(t+.075)*R-.55)); capa('aro',suave(q,0),pt)
    W.node_tree.nodes['Background'].inputs[0].default_value=(.045,.052,.066,1); S.cycles.film_transparent_glass=False
    for k in range(9):
        an=k*2*math.pi/9+.2; h=[5.2,2.2,3.6][k%3]; luz((math.cos(an)*4.6,math.sin(an)*4.6,h),0,.55,2.6,240,[(1,1,1),(.72,.85,1),(1,.86,.70)][k%3])
    luz((0,0,7),0,1.5,1.5,240); luz((0,-7,1),0,3,.6,90)
    tela((-6,-3,2.5),4,6,7,(.86,.93,1)); tela((6,-2,1.5),3,6,6,(1,.90,.78)); tela((-2.4,2,8),2.2,5,8); tela((3,4,7),2,5,6,(1,.9,.8)); tela((0,6,3.5),7,2,5,(.75,.86,1)); tela((0,-7,-4.5),6,2,1.0); tela((0,2,-7),6,4,.8,(1,.85,.7))
    for k in range(14): an=k*2.4; tela((math.cos(an)*5.2,math.sin(an)*5.2-1,3+3.2*((k*7)%5)/5),.50,.50,60,[(1,1,1),(.55,.78,1),(1,.72,.45),(.8,.9,1)][k%4],solo=True)
if ob=='perfume':
    S.cycles.max_bounces=20; S.cycles.transmission_bounces=18; mira((0,-9.4,1.0),(0,0,.12),80)
    gl=mat('gl',Base_Color=(1,1,1,1),Roughness=.0,IOR=1.47,Transmission_Weight=1.); li=mat('li',Base_Color=(1.,.50,.20,1),Roughness=0.,IOR=1.34,Transmission_Weight=1.); au=mat('au',Base_Color=(1.,.66,.34,1),Metallic=1.,Roughness=.13); ne=mat('ne',Base_Color=(.012,.010,.012,1),Roughness=.12,Coat_Weight=1.,Coat_Roughness=.03)
    vol=nodo(li,'ShaderNodeVolumeAbsorption',Color=(1.,.34,.05,1),Density=2.0); une(li,vol.outputs[0],li.node_tree.nodes['Material Output'].inputs['Volume'])
    def caja(s,l,m,b,n='x',seg=8): q=prim(bpy.ops.mesh.primitive_cube_add,size=1,location=l); q.scale=s; bpy.ops.object.transform_apply(scale=True,location=False); q=suave(q,b,seg); return capa(n,q,m)
    caja((2.05,1.02,2.35),(0,0,-.55),gl,.16); caja((1.72,.70,1.70),(0,0,-.72),li,.10)
    q=prim(bpy.ops.mesh.primitive_cylinder_add,radius=.34,depth=.26,vertices=128,location=(0,0,.74)); capa('x',suave(q,.03),au)
    for z in(.66,.74,.82): q=prim(bpy.ops.mesh.primitive_torus_add,major_radius=.345,minor_radius=.014,major_segments=128,location=(0,0,z)); capa('x',suave(q,0),au)
    caja((.98,.86,.86),(0,0,1.33),ne,.05); caja((1.0,.88,.05),(0,0,.935),au,.012)
    q=prim(bpy.ops.mesh.primitive_cylinder_add,radius=.026,depth=2.1,vertices=32,location=(.05,0,-.42),rotation=(0,.05,0)); capa('x',suave(q,0),mat('tu',Base_Color=(1,1,1,1),Roughness=.05,IOR=1.4,Transmission_Weight=.9))
    f=bpy.data.curves.new('t','FONT'); f.body='ÁMBAR'; f.size=.30; f.align_x='CENTER'; f.align_y='CENTER'; f.extrude=.012; f.bevel_depth=.004; f.space_character=1.25; t_=bpy.data.objects.new('t',f); S.collection.objects.link(t_); t_.location=(0,-.525,-.50); t_.rotation_euler=(math.pi/2,0,0); capa('x',t_,au)
    S.cycles.film_transparent_glass=False; W.node_tree.nodes['Background'].inputs[0].default_value=(.02,.011,.007,1); tela((0,5.2,-.6),5.2,6.4,.85,(1.,.44,.13)); tela((-5,2.6,.6),1.2,6,3.6,(1,.86,.7)); tela((5,2.6,.6),1.2,6,3.2,(1,.7,.42)); tela((-6,-3.5,1.5),1.6,7,4.2); tela((6,-3,1),1.2,7,2.6,(1,.85,.7))
    luz((0,4.6,.2),0,3.6,4.2,260,(1,.62,.32)); luz((-4,-2.4,2.6),0,.7,5.4,520); luz((4.3,-1.6,.6),0,.5,6,460,(1,.80,.62)); luz((0,-3,5),0,4,.6,340); luz((-3,3.4,2),0,.5,5,420,(1,.6,.35)); luz((3,3.4,2),0,.5,5,360,(1,.85,.7)); luz((0,-6,-3),0,4,.4,70)
if ob=='reloj':
    inc_=(1.02,0,0); mira((0,-9.4,0),(0,0,0),63)
    ac=mat('ac',Base_Color=(.80,.81,.83,1),Metallic=1.,Roughness=.12); ce=mat('ce',Base_Color=(.62,.63,.65,1),Metallic=1.,Roughness=.30,Anisotropic=.8); au=mat('au',Base_Color=(1.,.60,.30,1),Metallic=1.,Roughness=.14); az=mat('az',Base_Color=(.006,.016,.055,1),Metallic=.75,Roughness=.22,Coat_Weight=1.,Coat_Roughness=.02); ru=mat('ru',Base_Color=(.75,.01,.05,1),Roughness=.03,IOR=1.76,Transmission_Weight=.7); cr=mat('cr',Base_Color=(1,1,1,1),Roughness=0.,IOR=1.12,Transmission_Weight=1.); cu=mat('cu',Base_Color=(.028,.012,.007,1),Roughness=.42,Coat_Weight=.25); lum=mat('lum',Base_Color=(.85,.95,.9,1),Roughness=.4)
    ruido_color(cu,16,[(.3,(.016,.007,.004)),(.7,(.045,.019,.010))],bump=.35,bd=.02,besc=30)
    cil=lambda n,r,d,z,m,b=.01,x=0,y=0,v=160:capa(n,suave(prim(bpy.ops.mesh.primitive_cylinder_add,radius=r,depth=d,vertices=v,location=(x,y,z)),b,3),m)
    def eng(n,R,k,d,x,y,z,m,ray=5,g=.0):
        P=[]
        for i in range(k):
            for u,r in((-.28,R*.93),(-.16,R),(.16,R),(.28,R*.93)): an=2*math.pi*(i+u)/k+g; P.append((r*math.cos(an),r*math.sin(an)))
        H=[[(.0+R*.15*math.cos(t),R*.15*math.sin(t)) for t in np.linspace(0,2*math.pi,24,endpoint=False)]]
        for i in range(ray):
            a0=2*math.pi*i/ray+.16; a1=2*math.pi*(i+1)/ray-.16; H.append([(R*.74*math.cos(t),R*.74*math.sin(t)) for t in np.linspace(a0,a1,14)]+[(R*.30*math.cos(t),R*.30*math.sin(t)) for t in np.linspace(a1,a0,8)])
        o=curva([P]+H,d/2,.006,2); o.location=(x,y,z); capa(n,o,m); cil(n,R*.12,d*1.6,z,ru,.01,x,y,48); return o
    V,F=rev([(1.62,-.26),(1.70,-.22),(1.74,-.05),(1.74,.10),(1.66,.20),(1.50,.25),(1.44,.22),(1.44,-.22),(1.52,-.26)],200,True); o=malla('caja',V,F); m=o.modifiers.new('b','BEVEL'); m.width=.012; m.segments=3; m.limit_method='ANGLE'; m.angle_limit=.35; capa('caja',o,ac)
    for sx in(-1,1):
        for sy in(-1,1): q=prim(bpy.ops.mesh.primitive_cube_add,size=1,location=(sx*.80,sy*1.72,-.06),rotation=(-sy*.22,0,0)); q.scale=(.26,.62,.28); bpy.ops.object.transform_apply(scale=True,location=False,rotation=False); capa('caja',suave(q,.07,5),ac)
    q=prim(bpy.ops.mesh.primitive_cylinder_add,radius=.16,depth=.22,vertices=48,location=(1.84,0,0),rotation=(0,math.pi/2,0)); capa('caja',suave(q,.02),ac)
    for sy in(-1,1):
        q=prim(bpy.ops.mesh.primitive_grid_add,x_subdivisions=16,y_subdivisions=60,size=1,location=(0,0,0)); 
        for v in q.data.vertices: t=v.co.y+.5; v.co=Vector((v.co.x*(1.28-.22*t),sy*(1.62+2.3*math.sin(t*1.25)/1.25),-.06-1.45*(1-math.cos(t*1.35))))
        m=q.modifiers.new('s','SOLIDIFY'); m.thickness=.15; m.offset=0; m=q.modifiers.new('b','BEVEL'); m.width=.05; m.segments=4; capa('correa',suave(q,0),cu)
        for sx in(-1,1):
            for k in range(26): t=(k+.5)/26; w=(1.28-.22*t)/2-.075; q=prim(bpy.ops.mesh.primitive_cube_add,size=1,location=(sx*w,sy*(1.62+2.3*math.sin(t*1.25)/1.25),-.06-1.45*(1-math.cos(t*1.35))+.078),rotation=(-sy*t*1.2,0,0)); q.scale=(.018,.055,.014); capa('correa',q,au)
    cil('maquina',1.40,.07,-.12,ce); 
    for x,y,R,k,z,m,g in[(-.52,.42,.62,72,.0,au,0),(.42,.60,.46,54,.05,au,.05),(.74,-.18,.36,42,.0,ac,.1),(.14,-.62,.52,60,.05,au,0),(-.62,-.50,.40,48,.0,ac,.03),(-.06,.02,.26,30,.10,ac,0)]: eng('maquina',R,k,.045,x,y,z,m,5,g)
    q=prim(bpy.ops.mesh.primitive_torus_add,major_radius=.40,minor_radius=.028,major_segments=100,location=(.14,-.62,.14)); capa('maquina',suave(q,0),au)
    for x,y in[(-1.15,-.2),(1.12,.42),(.0,1.18),(-.95,.95),(.95,-.85),(-.35,-1.15)]: cil('maquina',.075,.10,-.04,ac,.01,x,y,40); q=prim(bpy.ops.mesh.primitive_cube_add,size=1,location=(x,y,.012)); q.scale=(.12,.018,.012); q.rotation_euler=(0,0,x*3); capa('maquina',q,cu)
    cil('esfera',1.44,.035,.10,az,.008)
    for k in range(60):
        an=k*math.pi/30; g=k%5==0; q=prim(bpy.ops.mesh.primitive_cube_add,size=1,location=(math.sin(an)*(1.19 if g else 1.34),math.cos(an)*(1.19 if g else 1.34),.135),rotation=(0,0,-an)); q.scale=((.055 if k%15 else .085,.30,.035) if g else (.012,.06,.012)); bpy.ops.object.transform_apply(scale=True,location=False,rotation=False); capa('esfera',suave(q,.008,3) if g else q,au if g else ac)
    for x,y in((0,-.62),): 
        for r in(.32,.30,.12): q=prim(bpy.ops.mesh.primitive_torus_add,major_radius=r,minor_radius=.006,major_segments=90,location=(x,y,.122)); capa('esfera',suave(q,0),au)
        q=prim(bpy.ops.mesh.primitive_cube_add,size=1,location=(x+.07,y+.09,.135),rotation=(0,0,-.66)); q.scale=(.014,.26,.012); capa('esfera',q,au)
    def aguja(L,w,an,z,m): o=curva([[(-w,-.22),(w,-.22),(w*.75,0),(w,.12),(w*.9,L*.55),(0,L),(-w*.9,L*.55),(-w,.12),(-w*.75,0)]],.010,.006,2); o.location=(0,0,z); o.rotation_euler=(0,0,-an); capa('agujas',o,m)
    aguja(.78,.05,math.radians(305),.185,au); aguja(1.14,.038,math.radians(52),.215,au); aguja(1.28,.010,math.radians(204),.245,ac); cil('agujas',.075,.10,.20,au,.012,0,0,48)
    V,F=rev([(0,.36),(.7,.35),(1.2,.32),(1.45,.27),(1.45,.24),(1.2,.29),(.7,.32),(0,.33)],140); capa('cristal',malla('cr',V,F),cr); V,F=rev([(1.42,.22),(1.44,.30),(1.54,.29),(1.62,.21),(1.56,.17)],180,True); capa('cristal',malla('bis',V,F),au)
    raiz.rotation_euler=inc_; inc=inc_; S.cycles.film_transparent_glass=True; tela((-6,-3,1),2.6,8,1.9); tela((5.5,-5,-2),2,7,1.3,(1,.88,.74)); tela((0,-3,-6),8,3,1.0,(.8,.88,1)); tela((0,-5.5,5.5),7,2.2,1.4)
    luz((-3.6,-4,4.4),0,.9,6,560); luz((4.4,-3,1.5),0,.6,7,480,(1,.86,.70)); luz((0,-3.4,5.6),0,6,.8,560,(.86,.93,1)); luz((-3,3,2),0,.6,6,400,(.7,.84,1)); luz((0,-7,-3.4),0,5,.6,160); luz((0,-8,2.2),0,3.4,1.2,110)
D=f'/home/user/motion/v15/seq/{ob}'+('_'+CAPA if CAPA and CAPA!='-' else ''); os.makedirs(D,exist_ok=True); tmp=f'/tmp/claude-0/s/805329790446/scratchpad/v15/{ob}_{CAPA}_{i0}.png'
if CAPA and CAPA!='-':
    for n,L in CAP.items():
        for o in L: o.hide_render=n!=CAPA; o.visible_camera=n==CAPA
piv=bpy.data.objects.new('piv',None); S.collection.objects.link(piv); raiz.parent=piv; import time; t=time.time(); print('capas',{k:len(v) for k,v in CAP.items()})
for i in range(i0,i1,PASO):
    piv.rotation_euler=(0,0,2*math.pi*i/96); S.render.filepath=tmp; bpy.ops.render.render(write_still=True); im=cv2.imread(tmp,-1); cv2.imwrite(f'{D}/{i:03d}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,92])
print(ob,CAPA,'ok',round((time.time()-t)/max(1,len(range(i0,i1,PASO))),2),'s/f')
