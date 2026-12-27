# recorte y distancia de la chapa para meter cielo, polvo y niebla. python prof3.py <dir> [f,..]
import sys,os,json; sys.path.insert(0,os.environ.get('SRC',os.path.dirname(os.path.abspath(__file__)))); from lib import *; import macro3
d=sys.argv[1]; os.makedirs(d,exist_ok=True); macro3.build(); s=setup(pct=int(os.environ.get('PCT','100')),spp=12,mb=False); s.cycles.use_denoising=False; s.cycles.use_adaptive_sampling=False; s.cycles.max_bounces=0; s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('HILOS','1'))
m=bpy.data.materials.new('Dist'); m.use_nodes=True; m.cycles.emission_sampling='NONE'; nt=m.node_tree; nt.nodes.clear(); c=nt.nodes.new('ShaderNodeCameraData'); q=nt.nodes.new('ShaderNodeMath'); q.operation='DIVIDE'; q.inputs[0].default_value=1; cc=nt.nodes.new('ShaderNodeCombineColor'); cc.inputs[0].default_value=1; cc.inputs[2].default_value=0; e=nt.nodes.new('ShaderNodeEmission'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(c.outputs['View Distance'],q.inputs[1]); nt.links.new(q.outputs[0],cc.inputs[1]); nt.links.new(cc.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],o.inputs[0])
bpy.context.view_layer.material_override=m; w=s.world.node_tree; w.animation_data_clear(); world((0,0,0),0); s.view_settings.view_transform='Raw'; s.view_settings.look='None'; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'; s.render.image_settings.color_mode='RGB'
for o_ in bpy.data.objects:
    if o_.type=='LIGHT': o_.animation_data_clear(); o_.hide_render=True
for f in ([int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(int(macro3.REV*24))):
    p=f'{d}/{f:05d}.exr'
    if os.path.exists(p): continue
    s.frame_set(f); json.dump(dict(M=[list(r) for r in s.camera.matrix_world],l=s.camera.data.lens),open(p[:-4]+'.json','w')); s.render.filepath=d+'/tmp.exr'; bpy.ops.render.render(write_still=True); os.rename(d+'/tmp.exr',p); print('P',f,flush=True)
print('FIN prof3')
