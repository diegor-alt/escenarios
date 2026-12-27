import bpy,math,random,sys,os,time
from mathutils import Vector,Matrix,Euler,Quaternion
# Escena base: coche concepto (CarConcept, Khronos glTF Sample Assets, CC BY 4.0; sin logotipos)
def mat_in(m,n):
    for x in m.node_tree.nodes:
        if x.type=='BSDF_PRINCIPLED': return x.inputs.get(n)
def setv(m,**k):
    b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
    if not b: return
    for n,v in k.items():
        i=b.inputs.get(n.replace('_',' '))
        if i is None: continue
        for l in list(i.links): m.node_tree.links.remove(l)
        i.default_value=v
def load(paint='Carmine',here=os.path.dirname(os.path.abspath(__file__))):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=here+'/car.glb')
    M=bpy.data.materials
    for o in list(bpy.data.objects):
        if o.name in('License Plate','InteriorSteeringEmblem'): bpy.data.objects.remove(o)
    if paint!='Carmine':
        for o in bpy.data.objects:
            if o.type=='MESH':
                for s in o.material_slots:
                    if s.material and 'Carmine' in s.material.name: s.material=M[s.material.name.replace('Carmine',paint)]
    root=bpy.data.objects['BodyUnderside']
    for w in('WheelFrontL','WheelFrontR'):
        o=bpy.data.objects[w]; o.rotation_mode='XYZ'
    return root
def emis(name,col,st):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    e=nt.nodes.new('ShaderNodeEmission'); o=nt.nodes.new('ShaderNodeOutputMaterial'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=st; nt.links.new(e.outputs[0],o.inputs[0]); return m
def area(name,loc,rot,size,col,p,vis=False):
    l=bpy.data.lights.new(name,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.color=col; l.energy=p
    o=bpy.data.objects.new(name,l); o.location=loc; o.rotation_euler=rot; bpy.context.collection.objects.link(o); o.visible_camera=vis; return o
def aim(o,t,roll=0):
    q=(Vector(t)-o.location).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q@Quaternion((0,0,1),roll)
def cam(lens=50):
    c=bpy.data.cameras.new('C'); o=bpy.data.objects.new('C',c); bpy.context.collection.objects.link(o); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; bpy.context.scene.camera=o; return o
def floor(rough=.12,wet=True):
    bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,0)); f=bpy.context.object; f.name='Suelo'
    m=bpy.data.materials.new('Suelo'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.012,.013,.015,1)
    tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.55; n.inputs['Detail'].default_value=6
    r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.42; r.inputs[2].default_value=.60; r.inputs[3].default_value=.03; r.inputs[4].default_value=.38
    nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Roughness'])
    n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=140; n2.inputs['Detail'].default_value=3; nt.links.new(tc.outputs['Object'],n2.inputs['Vector'])
    mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; nt.links.new(n2.outputs[0],mu.inputs[0]); nt.links.new(r.outputs[0],mu.inputs[1])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.01; nt.links.new(mu.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    f.data.materials.append(m); return f
def world(c=(.002,.003,.005),s=1):
    w=bpy.data.worlds.new('W'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*c,1); w.node_tree.nodes['Background'].inputs[1].default_value=s
def setup(W=1080,H=1920,pct=100,spp=48,mb=True):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=7; c.diffuse_bounces=2; c.glossy_bounces=4; c.transmission_bounces=5; c.transparent_max_bounces=8; c.sample_clamp_indirect=4; c.sample_clamp_direct=0; c.caustics_reflective=False; c.caustics_refractive=False
    r=s.render; r.resolution_x=W; r.resolution_y=H; r.resolution_percentage=pct; r.use_persistent_data=True; r.use_motion_blur=mb; r.motion_blur_shutter=.5; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='16'; r.fps=30
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast' if True else 'None'
    return s

def camaleon(m,c0,c1,c2,flake=.05):
    # pintura que cambia de color según el ángulo + escama metálica fina
    nt=m.node_tree; b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); N=nt.nodes.new; L=nt.links.new
    lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.42; r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.05; e[0].color=(*c0,1); e[1].position=.95; e[1].color=(*c2,1); x=e.new(.55); x.color=(*c1,1); L(lw.outputs['Facing'],r.inputs[0])
    for l in list(b.inputs['Base Color'].links): nt.links.remove(l)
    L(r.outputs[0],b.inputs['Base Color'])
    if flake:
        tc=N('ShaderNodeTexCoord'); v=N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=420; bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=flake; bp.inputs['Distance'].default_value=.002; L(tc.outputs['Object'],v.inputs['Vector']); L(v.outputs['Color'],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])

def nitido(K=(('Esfera',.38),('Esfera roja',.42))):
    # bordes limpios en lo que brilla: a cámara emite menos (el borde se suaviza de verdad) y con albedo propio el limpiador de ruido lo separa del fondo
    for n,k in K:
        m=bpy.data.materials.get(n)
        if not m: continue
        nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; E=next(x for x in nt.nodes if x.type=='EMISSION'); O=next(x for x in nt.nodes if x.type=='OUTPUT_MATERIAL')
        if k and not E.inputs[0].links:
            c=tuple(E.inputs[0].default_value[:3]); x=N('ShaderNodeMixRGB'); x.inputs[1].default_value=(*c,1); x.inputs[2].default_value=(*(q*k for q in c),1); L(N('ShaderNodeLightPath').outputs['Is Camera Ray'],x.inputs[0]); L(x.outputs[0],E.inputs[0])
        d=N('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.85,.85,.85,1); a=N('ShaderNodeAddShader'); L(O.inputs[0].links[0].from_socket,a.inputs[0]); L(d.outputs[0],a.inputs[1]); L(a.outputs[0],O.inputs[0])
