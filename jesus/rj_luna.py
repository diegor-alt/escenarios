# python rj_luna.py <dir> <pct> <spp> [f1,f2|-] [hilos]   (reanudable) -> dir/00012_a.exr
import os,sys,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from cena_luna import *
import cena_luna
d,pct,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); os.makedirs(d,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); t=time.time(); import resource; resource.setrlimit(resource.RLIMIT_AS,(12*2**30,)*2); I=cena_luna.cena(); print('hecha',round(time.time()-t,1),flush=True)
json.dump(dict(N=I['N'],paso=I['paso'],rayo=I['rayo']),open(d+'/info.json','w'))
s=setup(pct=pct,spp=spp,mb=False); s.cycles.denoising_prefilter='FAST'; s.cycles.use_light_tree=True; s.view_settings.view_transform='Standard'; s.view_settings.look='None'; r=s.render.image_settings; r.file_format='OPEN_EXR'; r.color_depth='16'; r.exr_codec='DWAA' if 'DWAA' in r.bl_rna.properties['exr_codec'].enum_items else 'ZIP'; r.color_mode='RGB'; s.render.fps=24; s.cycles.max_bounces=5; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=2; s.cycles.transmission_bounces=3; s.cycles.adaptive_threshold=.05; s.cycles_curves.shape='RIBBONS'
if len(sys.argv)>5: s.render.threads_mode='FIXED'; s.render.threads=int(sys.argv[5])
F=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 and sys.argv[4]!='-' else I['paso']
for f in F:
    p=f'{d}/{f:05d}_a.exr'
    if os.path.exists(p): continue
    t=time.time(); I['up'](f); s.cycles.seed=f; s.render.filepath=d+'/tmp.exr'; bpy.ops.render.render(write_still=True); os.rename(d+'/tmp.exr',p); print('F',f,round(time.time()-t,1),flush=True)
print('FIN')
