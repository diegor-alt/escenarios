# distancia y cámara respecto al coche para el cielo de luz2. python prof2.py <dir> [f,..]
import sys,os,json; sys.path.insert(0,os.environ.get('SRC',os.path.dirname(os.path.abspath(__file__)))); from lib import *; import luz2
d=sys.argv[1]; os.makedirs(d,exist_ok=True); luz2.build(); s=setup(pct=50,spp=4,mb=False); s.cycles.use_denoising=False; s.cycles.use_adaptive_sampling=False; s.cycles.max_bounces=0; s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('HILOS','1'))
m=bpy.data.materials.new('Dist'); m.use_nodes=True; m.cycles.emission_sampling='NONE'; nt=m.node_tree; nt.nodes.clear(); c=nt.nodes.new('ShaderNodeCameraData'); q=nt.nodes.new('ShaderNodeMath'); q.operation='DIVIDE'; q.inputs[0].default_value=1; e=nt.nodes.new('ShaderNodeEmission'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(c.outputs['View Distance'],q.inputs[1]); nt.links.new(q.outputs[0],e.inputs[1]); nt.links.new(e.outputs[0],o.inputs[0])
bpy.context.view_layer.material_override=m; world((0,0,0),0); s.camera.data.dof.use_dof=False; s.view_settings.view_transform='Raw'; s.view_settings.look='None'; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='32'; s.render.image_settings.color_mode='RGB'
for o_ in bpy.data.objects:
    if o_.type=='LIGHT' or o_.name in('Atmosfera','Cono','Nucleo','Cola roja') or o_.name.startswith('Estelas'): o_.hide_render=True; o_.animation_data_clear()
R=bpy.data.objects['Rig']
for f in ([int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(192,luz2.N)):
    p=f'{d}/{f:05d}.exr'
    if os.path.exists(p): continue
    M=[]
    for k in(-.17,0,.17): x=f+k; s.frame_set(math.floor(x),subframe=x-math.floor(x)); M.append([list(r) for r in R.matrix_world.inverted()@s.camera.matrix_world])
    s.frame_set(f); s.render.filepath=d+'/tmp.exr'; json.dump(dict(M=M,l=s.camera.data.lens),open(p[:-4]+'.json','w')); bpy.ops.render.render(write_still=True); os.rename(d+'/tmp.exr',p); print('P',f,flush=True)
print('FIN prof2')
