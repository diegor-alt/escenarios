# cohete de juguete impreso en 3D: cohete.py ini fin [ancho] [muestras] [paso] → seq/cohete/NNN.webp. 0–35 se imprime, 36–59 entero girando
import bpy,sys,math,os,time,cv2
from mathutils import Vector
a=sys.argv[1:]; i0,i1=int(a[0]),int(a[1]); PX=int(a[2]) if len(a)>2 else 640; SP=int(a[3]) if len(a)>3 else 24; PA=int(a[4]) if len(a)>4 else 1
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=SP; S.cycles.use_denoising=True; S.cycles.max_bounces=6; S.cycles.transparent_max_bounces=12; S.cycles.sample_clamp_indirect=6
S.render.film_transparent=True; S.render.resolution_x=PX; S.render.resolution_y=int(PX*1.5); S.render.image_settings.color_mode='RGBA'; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=-.05
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.02,.02,.026,1)
CORTE=[]
def mat(c,r=.42,met=0,capas=1,corta=1,em=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=met
    g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0])
    if capas:   # líneas de impresión
        k=N.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=2*math.pi/.034; L.new(s.outputs[2],k.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='SINE'; L.new(k.outputs[0],q.inputs[0]); B=N.new('ShaderNodeBump'); B.inputs['Strength'].default_value=.42; B.inputs['Distance'].default_value=.010; L.new(q.outputs[0],B.inputs['Height']); L.new(B.outputs[0],b.inputs['Normal'])
    if corta:   # lo que queda por encima de la altura h aún no existe; el borde está caliente
        d=N.new('ShaderNodeMath'); d.operation='SUBTRACT'; d.inputs[1].default_value=9; L.new(s.outputs[2],d.inputs[0]); CORTE.append(d.inputs[1]); t=N.new('ShaderNodeMath'); t.operation='GREATER_THAN'; t.inputs[1].default_value=0; L.new(d.outputs[0],t.inputs[0]); T=N.new('ShaderNodeBsdfTransparent'); X=N.new('ShaderNodeMixShader'); o=N['Material Output']; L.new(t.outputs[0],X.inputs[0]); L.new(b.outputs[0],X.inputs[1]); L.new(T.outputs[0],X.inputs[2]); L.new(X.outputs[0],o.inputs[0])
        r_=N.new('ShaderNodeMapRange'); r_.inputs[1].default_value=-.10; r_.inputs[2].default_value=0; r_.inputs[3].default_value=0; r_.inputs[4].default_value=7; L.new(d.outputs[0],r_.inputs[0]); L.new(r_.outputs[0],b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value=(1,.20,.03,1)
    return m
CR=mat((.86,.82,.74)); NA=mat((.72,.075,.010)); AZ=mat((.01,.16,.42),.22); RE=mat((.55,.085,.02),.5,0,0,0)
raiz=bpy.data.objects.new('raiz',None); S.collection.objects.link(raiz)
P=[(.0,0),(.40,0),(.46,.04),(.34,.36),(.36,.40),(.60,.44),(.74,.80),(.84,1.35),(.85,1.80),(.80,2.35),(.68,2.85),(.50,3.30),(.30,3.66),(.12,3.90),(0,3.96)]
def spl(P,k=14):   # perfil suavizado (salvo la base)
    R=list(P[:5]); Q=P[4:]
    for i in range(len(Q)-1):
        p0=Q[max(0,i-1)];p1=Q[i];p2=Q[i+1];p3=Q[min(len(Q)-1,i+2)]
        for j in range(1,k+1):
            u=j/k; R.append(tuple(.5*(2*p1[d]+(p2[d]-p0[d])*u+(2*p0[d]-5*p1[d]+4*p2[d]-p3[d])*u*u+(3*p1[d]-p0[d]-3*p2[d]+p3[d])*u**3) for d in(0,1)))
    return [(max(0,r),z) for r,z in R]
PF=spl(P); n=96
def malla(V,F,ms,fm=None):
    m=bpy.data.meshes.new('m'); m.from_pydata(V,[],F); m.update(); o=bpy.data.objects.new('o',m); S.collection.objects.link(o); o.parent=raiz
    for q in ms: m.materials.append(q)
    for i,p in enumerate(m.polygons):
        p.use_smooth=True
        if fm: p.material_index=fm(p.center.z)
    return o
V=[(r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),z) for r,z in PF for k in range(n)]; F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(PF)-1) for k in range(n)]
malla(V,F,[CR,NA],lambda z:1 if z>2.86 or z<.42 or 1.02<z<1.14 else 0)
for k in range(3):   # aletas
    A=[(.62,1.55),(.98,1.18),(1.30,.62),(1.38,.02),(1.22,.0),(1.02,.34),(.60,.52)]; an=2*math.pi*k/3+.5; c=bpy.data.curves.new('a','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.075; c.bevel_depth=.045; c.bevel_resolution=4; s=c.splines.new('BEZIER'); s.bezier_points.add(len(A)-1); s.use_cyclic_u=True
    for i,(x,y) in enumerate(A): p=s.bezier_points[i]; p.co=(x,y,0); p.handle_left_type=p.handle_right_type='AUTO'
    o=bpy.data.objects.new('a',c); S.collection.objects.link(o); c.materials.append(NA); o.rotation_euler=(math.pi/2,0,an); o.parent=raiz
def toro(R,r,loc,m,rot):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=72,minor_segments=20,location=loc,rotation=rot); o=bpy.context.object; o.data.materials.append(m); o.parent=raiz
    for p in o.data.polygons: p.use_smooth=True
toro(.30,.075,(0,-.80,2.02),NA,(math.pi/2+.03,0,0)); bpy.ops.mesh.primitive_uv_sphere_add(radius=.29,location=(0,-.74,2.02),segments=48,ring_count=24); o=bpy.context.object; o.scale=(1,.42,1); o.data.materials.append(AZ); o.parent=raiz; [setattr(p,'use_smooth',True) for p in o.data.polygons]
# relleno en rejilla a la altura del corte
bpy.ops.mesh.primitive_circle_add(vertices=96,radius=1,fill_type='NGON'); TA=bpy.context.object; TA.parent=raiz; m=bpy.data.materials.new('t'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); k=N.new('ShaderNodeTexChecker'); k.inputs['Scale'].default_value=9; k.inputs['Color1'].default_value=(1,.22,.03,1); k.inputs['Color2'].default_value=(.10,.02,.006,1); L.new(g.outputs['Position'],k.inputs[0]); L.new(k.outputs[0],b.inputs['Base Color']); L.new(k.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.1; TA.data.materials.append(m)
# cama de impresión
bpy.ops.mesh.primitive_cylinder_add(vertices=160,radius=1.95,depth=.10,location=(0,0,-.055)); o=bpy.context.object; bv=o.modifiers.new('b','BEVEL'); bv.width=.03; bv.segments=4; c=mat((.018,.018,.022),.22,.6,0,0); o.data.materials.append(c); [setattr(p,'use_smooth',False) for p in o.data.polygons]
def luz(loc,sx,sy,e,c=(1,1,1),al=(0,0,1.8)):
    L=bpy.data.lights.new('l','AREA'); L.shape='RECTANGLE'; L.size=sx; L.size_y=sy; L.energy=e; L.color=c; o=bpy.data.objects.new('l',L); o.location=loc; S.collection.objects.link(o); o.rotation_euler=(Vector(al)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
luz((-4,-4,4.6),1.6,5,520,(1,.95,.88)); luz((4.6,-1.6,3),.8,6,520,(.62,.78,1)); luz((-3.4,3.4,3),.8,6,560,(1,.50,.26)); luz((0,-5,8),4,2,240); luz((0,-7,1.2),3,1,60)
cd=bpy.data.cameras.new('c'); cd.lens=85; cd.sensor_fit='HORIZONTAL'; cd.sensor_width=36; cm=bpy.data.objects.new('c',cd); S.collection.objects.link(cm); cm.location=(0,-11.6,3.7); cm.rotation_euler=(Vector((0,0,1.86))-cm.location).to_track_quat('-Z','Y').to_euler(); S.camera=cm
D='/home/user/motion/v15/seq/cohete'; os.makedirs(D,exist_ok=True); tmp=f'/tmp/claude-0/s/805329790446/scratchpad/v15/coh_{i0}.png'
def radio(z):
    for (r0,z0),(r1,z1) in zip(PF,PF[1:]):
        if z0<=z<=z1 and z1>z0: return r0+(r1-r0)*(z-z0)/(z1-z0)
    return 0
t=time.time()
for i in range(i0,i1,PA):
    h=.03+3.97*(i/35) if i<36 else 9
    for c in CORTE: c.default_value=h
    r=radio(h) if h<3.9 else 0; TA.hide_render=r<.02; TA.location=(0,0,h-.008); TA.scale=(max(r,.01)*.975,)*2+(1,)
    raiz.rotation_euler=(0,0,.35+2*math.pi*i/48); S.render.filepath=tmp; bpy.ops.render.render(write_still=True); cv2.imwrite(f'{D}/{i:03d}.webp',cv2.imread(tmp,-1),[cv2.IMWRITE_WEBP_QUALITY,92])
print('cohete ok',i0,i1,round((time.time()-t)/max(1,len(range(i0,i1,PA))),1),'s/f')
