import bpy,sys,math,numpy as np
from mathutils import Vector
n=sys.argv[1]; D='/home/user/keijiro/threedscans/Assets/ThreeDScans/'; f={'ShepherdBoy':'SphepherdBoy/ShepherdBoy'}.get(n,f'{n}/{n}')
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='io_scene_fbx') if 'io_scene_fbx' not in bpy.context.preferences.addons else None
bpy.ops.import_scene.fbx(filepath=D+f+'.fbx'); os=[o for o in bpy.context.scene.objects if o.type=='MESH']; S=bpy.context.scene
K=[1.]
for _ in(0,1):
  P=np.concatenate([np.array([tuple(o.matrix_world@v.co) for v in o.data.vertices]) for o in os]); a,b=P.min(0),P.max(0); k_=1/(b[2]-a[2]); [o.data.transform(__import__('mathutils').Matrix.Scale(k_,4)@o.matrix_world) for o in os]; [setattr(o,'matrix_world',__import__('mathutils').Matrix.Identity(4)) for o in os]; bpy.context.view_layer.update()
print(n,[ (o.name,len(o.data.vertices),len(o.data.polygons),[u.name for u in o.data.uv_layers]) for o in os],a.round(3),b.round(3))
im=bpy.data.images.load(D+f+'_normals.png'); print(im.size[:]); im.colorspace_settings.name='Non-Color'
m=bpy.data.materials.new('m'); m.use_nodes=True; t=m.node_tree; bs=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED'); bs.inputs['Base Color'].default_value=(.62,.58,.53,1); bs.inputs['Roughness'].default_value=.45; i=t.nodes.new('ShaderNodeTexImage'); i.image=im; nm=t.nodes.new('ShaderNodeNormalMap'); t.links.new(i.outputs[0],nm.inputs[1]); t.links.new(nm.outputs[0],bs.inputs['Normal'])
for o in os: o.data.materials.clear(); o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
c=(a+b)/2; h=b[2]-a[2]; w=max(b[0]-a[0],b[1]-a[1]); full=len(sys.argv)<3
def luz(l,e,s): d=bpy.data.lights.new('l','AREA'); d.energy=e; d.size=s; o=bpy.data.objects.new('l',d); S.collection.objects.link(o); o.location=l; o.rotation_euler=(Vector(tg)-Vector(l)).to_track_quat('-Z','Y').to_euler()
if full: tg=tuple(c); dist=h*1.9; 
else: z,r=float(sys.argv[2]),float(sys.argv[3]); cx,cy=float(sys.argv[4])*w+c[0],float(sys.argv[5])*w+c[1]; tg=(cx,cy,a[2]+z*h); dist=r*h*4
luz((tg[0]-dist*.7,tg[1]-dist*.6,tg[2]+dist*.8),dist*dist*30,dist*.5); luz((tg[0]+dist,tg[1]-dist*.2,tg[2]+dist*.2),dist*dist*9,dist*.6)
S.world=bpy.data.worlds.new('w'); S.world.use_nodes=True; S.world.node_tree.nodes['Background'].inputs[0].default_value=(.02,.02,.025,1)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co; cam.angle=math.radians(30); cam.clip_start=.001
S.render.engine='CYCLES'; S.cycles.samples=12; S.cycles.use_denoising=True; S.render.resolution_x,S.render.resolution_y=(360,480) if full else (520,620); S.render.threads_mode='FIXED'; S.render.threads=2; S.view_settings.view_transform='Standard'
for k,an in enumerate((0,90,180,270) if full else [float(x) for x in sys.argv[6].split(',')]):
    q=math.radians(an); co.location=(tg[0]+dist*math.sin(q),tg[1]-dist*math.cos(q),tg[2]); co.rotation_euler=(Vector(tg)-co.location).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'/home/user/medusa/blender/v_{n}_{k}.png'; bpy.ops.render.render(write_still=True)
