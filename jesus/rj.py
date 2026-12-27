# python rj.py <escena> <dir> <pct> <spp> [f1,f2]   (reanudable) -> dir/00012_a.exr, _b.exr
import os,sys,time; from escenas import *
import escenas
v,d,pct,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); os.makedirs(d,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); t=time.time(); import resource; resource.setrlimit(resource.RLIMIT_AS,(12*2**30,)*2); I=getattr(escenas,v)(); print('hecha',v,round(time.time()-t,1),flush=True)
import json; json.dump(dict(N=I['N'],paso=I['paso'],rayo=I['rayo']),open(d+'/info.json','w'))
s=setup(pct=pct,spp=spp,mb=False); s.cycles.denoising_prefilter='FAST'; s.cycles.use_light_tree=True; s.view_settings.view_transform='Standard'; s.view_settings.look='None'; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'; s.render.image_settings.exr_codec='DWAA' if 'DWAA' in s.render.image_settings.bl_rna.properties['exr_codec'].enum_items else 'ZIP'; s.render.image_settings.color_mode='RGB'; s.render.fps=24; s.cycles.max_bounces=5; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=2; s.cycles.transmission_bounces=3; s.cycles.adaptive_threshold=.05; s.cycles.use_light_tree=v in('cena','caliz','tumba')
if v=='charco': s.cycles.glossy_bounces=3
if v=='tumba': s.cycles.denoising_prefilter='ACCURATE'
if v=='caliz': s.cycles.transmission_bounces=8; s.cycles.max_bounces=9; s.cycles.glossy_bounces=4
bpy.context.scene.cycles_curves.shape='RIBBONS'
if os.environ.get('RECORTE'): s.render.use_border=s.render.use_crop_to_border=True; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=map(float,os.environ['RECORTE'].split(','))
O=list(bpy.data.objects); lu=[o for o in O if o.type=='LIGHT']; ra=[o for o in O if o.get('rayo') and o.type!='LIGHT']; bg=s.world.node_tree.nodes['Background']; w0=bg.inputs[1].default_value; hid={o.name:o.hide_render for o in O}
ci=[o.data.materials[0].node_tree.nodes for o in O if o.name=='Cielo' and 'R' in o.data.materials[0].node_tree.nodes]; alba=[o for o in O if o.get('alba')]; noche=[o for o in O if o.get('noche')]; e0=ci[0]['E'].inputs[1].default_value if ci else 0
def modo(b):
    q=I['rayo']
    for l in lu: r=l.get('rayo',0); l.hide_render=(r==1)!=(b and q is True) if r!=2 else not(b and q=='alba')
    if q=='alba':
        for l in lu:
            if not l.get('rayo'): l.hide_render=b
        for o in alba: o.hide_render=not b
        for o in noche: o.hide_render=b
        for o in O:
            if o.name=='Cielo' and not o.get('alba'): o.hide_render=b
        bg.inputs[0].default_value=(*((.40,.30,.24) if b else (.03,.04,.06)),1); return
    for o in ra: o.hide_render=not b
    bg.inputs[1].default_value=0 if b else w0
    for n in ci: n['E'].inputs[1].default_value=0 if b else e0; n['R'].inputs[1].default_value=2.6 if b else 0
F=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [int(x) for x in os.environ['LISTA'].split(',')] if 'LISTA' in os.environ else I['paso']
for f in F:
    bs=[0]
    if I['rayo'] is True and (len(sys.argv)>5 or any(escenas.luzr(v,(f+k)/24)>0 for k in(-1,0,1))): bs=[0,1]
    if I['rayo']=='alba': tt=f/24-I['T0']; bs=([0] if tt<1.25 else [])+([1] if tt>.05 else [])
    P=[(b,f'{d}/{f:05d}_{"ab"[b]}.exr') for b in bs]; P=[x for x in P if not os.path.exists(x[1])]
    if not P: continue
    t=time.time(); I['up'](f); s.cycles.seed=f
    for b,p in P: modo(bool(b)); s.render.filepath=d+'/tmp.exr'; bpy.ops.render.render(write_still=True); I.get('detalle') and __import__('retoque').pasa(d+'/tmp.exr',I['detalle'](f),d+'/tmpd.exr'); os.rename(d+'/tmp.exr',p)
    print('F',v,f,round(time.time()-t,1),flush=True)
print('FIN',v)
