# python rp.py <escena> <dir> <pct> <spp> [f,f]  reanudable. PNG 16 bits + profundidad donde hay humo
import sys,os,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from estreno import *; import estreno
v,d,pct,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); os.makedirs(d,exist_ok=True); t=time.time(); I=getattr(estreno,v)(); print('hecha',v,round(time.time()-t,1),flush=True)
json.dump({k:x for k,x in I.items() if k in('N','n','seat')},open(d+'/info.json','w'),default=float)
s=setup(pct=pct,spp=spp); s.cycles.denoising_prefilter='FAST'; s.cycles.use_light_tree=True; s.cycles.max_bounces=5; s.cycles.glossy_bounces=3; s.cycles.adaptive_threshold=.05; s.render.fps=24; s.view_settings.look='AgX - Medium High Contrast'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_depth='16'; s.render.image_settings.color_mode='RGB'
s.render.motion_blur_shutter=.36 if v=='carretera' else .5
for f in ([int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else range(I['N'])):
    p=f'{d}/{f:05d}.png'
    if os.path.exists(p): continue
    t=time.time(); s.frame_set(f); s.cycles.seed=f; k=s.camera; s.render.filepath=d+'/tmp.png'; bpy.ops.render.render(write_still=True); json.dump(dict(M=[list(r) for r in k.matrix_world],l=k.data.lens),open(p[:-4]+'.json','w')); os.rename(d+'/tmp.png',p); print('F',f,round(time.time()-t,1),flush=True)
print('FIN',v)
