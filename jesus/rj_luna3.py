# python rj_luna3.py <dir> <pct> <spp> f,f [base]   aprovecha los fotogramas ya dibujados en <base> y les incrusta el detalle
import os,sys,time,json,shutil; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from cena3 import *
d,pct,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); os.makedirs(d,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); t=time.time(); import resource; resource.setrlimit(resource.RLIMIT_AS,(12*2**30,)*2); I=cena3(); print('hecha',round(time.time()-t,1),flush=True)
json.dump(dict(N=I['N'],paso=I['paso'],rayo=I['rayo']),open(d+'/info.json','w')); ba=sys.argv[5] if len(sys.argv)>5 else ''
s=setup(pct=pct,spp=spp,mb=False); s.cycles.denoising_prefilter='FAST'; s.cycles.use_light_tree=True; s.view_settings.view_transform='Standard'; s.view_settings.look='None'; r=s.render.image_settings; r.file_format='OPEN_EXR'; r.color_depth='16'; r.exr_codec='DWAA' if 'DWAA' in r.bl_rna.properties['exr_codec'].enum_items else 'ZIP'; r.color_mode='RGB'; s.render.fps=24; s.cycles.max_bounces=5; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=2; s.cycles.transmission_bounces=3; s.cycles.adaptive_threshold=.05; s.cycles_curves.shape='RIBBONS'
F=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 and sys.argv[4]!='-' else I['paso']
for f in F:
    p=f'{d}/{f:05d}_a.exr'; q=f'{ba}/{f:05d}_a.exr'
    if os.path.exists(p): continue
    t=time.time(); I['up'](f); s.cycles.seed=f; w=d+'/tmp.exr'; bpy.context.view_layer.update()
    if ba and os.path.exists(q): shutil.copy(q,w)
    else: s.render.filepath=w; bpy.ops.render.render(write_still=True)
    Z=I['detalle'](f); retoque.pasa(w,Z,d+'/tmpd.exr') if Z else None; os.rename(w,p); print('F',f,[(z[0],z[1]) for z in Z],round(time.time()-t,1),flush=True)
print('FIN')
