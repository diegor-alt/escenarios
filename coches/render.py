# render reanudable: python render.py <vídeo> <dir> <pct> <spp> [segundos,..]
import importlib,sys,os,time
from lib import *
v,d,pct,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); m=importlib.import_module(v); os.makedirs(d,exist_ok=True)
info=m.build()
nitido(); s=setup(pct=pct,spp=spp); s.cycles.denoising_prefilter='FAST'; AR=getattr(m,'ARBOL',True); s.cycles.samples=getattr(m,'MUESTRAS',spp); s.render.fps=m.FPS; s.render.motion_blur_shutter=getattr(m,'OBTURADOR',.5); s.render.image_settings.file_format='PNG'; s.render.image_settings.color_depth='16'; s.render.image_settings.color_mode='RGB'
import json; json.dump(info,open(d+'/info.json','w'),default=float)
fr=[round(float(x)*m.FPS) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else getattr(m,'RANGO',range(m.N))
for f in fr:
    p=f'{d}/{f:05d}.png'
    if os.path.exists(p): continue
    t=time.time(); s.frame_set(f); s.cycles.seed=f; s.cycles.use_light_tree=AR(f) if callable(AR) else AR; s.render.filepath=d+'/tmp.png'; bpy.ops.render.render(write_still=True); os.rename(d+'/tmp.png',p); print('F',f,round(time.time()-t,1),flush=True)
print('FIN',info[0] if info else '')
