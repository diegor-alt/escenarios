# profundidad (1/distancia) para meter el humo entre el coche y la nave. python prof.py <escena> <dir> [f,..]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from estreno import *; import estreno
v,d=sys.argv[1:3]; os.makedirs(d,exist_ok=True); I=getattr(estreno,v)(); s=setup(pct=50,spp=6); s.cycles.use_denoising=False; s.cycles.use_adaptive_sampling=False; s.cycles.max_bounces=0
m=bpy.data.materials.new('Dist'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); c=nt.nodes.new('ShaderNodeCameraData'); q=nt.nodes.new('ShaderNodeMath'); q.operation='DIVIDE'; q.inputs[0].default_value=1; e=nt.nodes.new('ShaderNodeEmission'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(c.outputs['View Distance'],q.inputs[1]); nt.links.new(q.outputs[0],e.inputs[1]); nt.links.new(e.outputs[0],o.inputs[0])
bpy.context.view_layer.material_override=m; world((0,0,0),0); s.camera.data.dof.use_dof=False; s.view_settings.view_transform='Raw'; s.view_settings.look='None'; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='32'; s.render.image_settings.color_mode='RGB'
for o_ in bpy.data.objects:
    if o_.type=='LIGHT': o_.hide_render=True
for f in ([int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(I['N'])):
    p=f'{d}/{f:05d}.exr'
    if os.path.exists(p): continue
    s.frame_set(f); s.render.filepath=d+'/tmp.exr'; bpy.ops.render.render(write_still=True); os.rename(d+'/tmp.exr',p); json_=__import__('json'); json_.dump(dict(M=[list(r) for r in s.camera.matrix_world],l=s.camera.data.lens),open(p[:-4]+'.json','w'))
print('FIN prof',v)
