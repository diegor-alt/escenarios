# animática rápida: python anima.py <escena> <dir> <paso> [pct] [spp] -> comprueba el movimiento antes de dibujar de verdad
import sys,os,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from estreno import *; import estreno
v,d,st=sys.argv[1],sys.argv[2],int(sys.argv[3]); pct=int(sys.argv[4]) if len(sys.argv)>4 else 25; spp=int(sys.argv[5]) if len(sys.argv)>5 else 4; os.makedirs(d,exist_ok=True); t=time.time(); I=getattr(estreno,v)(); print('hecha',v,round(time.time()-t,1),flush=True)
s=setup(pct=pct,spp=spp,mb=False); s.cycles.denoising_prefilter='FAST'; s.cycles.use_light_tree=True; s.cycles.max_bounces=3; s.cycles.glossy_bounces=2; s.render.fps=24; s.view_settings.look='AgX - Medium High Contrast'; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=92
s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('HILOS','4'))
for f in range(0,I['N'],st):
    p=f'{d}/{f:05d}.jpg'
    if os.path.exists(p): continue
    t=time.time(); s.frame_set(f); s.render.filepath=d+'/tmp.jpg'; bpy.ops.render.render(write_still=True); os.rename(d+'/tmp.jpg',p); print('F',f,round(time.time()-t,1),flush=True)
print('FIN',v)
