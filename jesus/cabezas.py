# python cabezas.py <cruz|subida> <dir> <spp> [f1,f2]   (reanudable) -> dir/00080_a_0.exr: solo la cabeza (a resolución completa) con la melena nueva
import os,sys,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import corona2; from corona2 import *; import escenas; from corona2 import _m
from mathutils import Matrix
v,d,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]); os.makedirs(d,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); t=time.time(); import resource; resource.setrlimit(resource.RLIMIT_AS,(12*2**30,)*2); PELOS=[]
def melena3(s,guias=1500,hijos=22,**k):
    if k.get('largo')==.12: # los ladrones: pelo corto y tupido en vez de cuatro mechones
        _m(s,guias,hijos,**k); viejo=s.rg; s.rg=np.random.default_rng(41+guias); bpy.data.objects.remove(s.pel); _m(s,1650,12,largo=.155); s.rg=viejo
    else: melena2(s,guias,hijos,**k)
    PELOS.append(s.pel); return s.pel
Jesus.melena=melena3; I=getattr(escenas,v)(); Jesus.melena=_m
for m in bpy.data.materials: # cuero cabelludo mate
    if not m.name.startswith('Piel') or not m.node_tree: continue
    nt=m.node_tree; L=nt.links.new; b=nt.nodes['Principled BSDF']; ve=nd(nt,'Attribute',attribute_name='vello').outputs['Fac']; no=math_(nt,'SUBTRACT',1.,ramp(nt,ve,.05,.75)); c0=b.inputs['Coat Weight'].default_value
    if not b.inputs['Coat Weight'].is_linked: L(math_(nt,'MULTIPLY',no,c0),b.inputs['Coat Weight'])
    if not b.inputs['Specular IOR Level'].is_linked: L(math_(nt,'MULTIPLY',no,.5),b.inputs['Specular IOR Level'])
print('hecha',v,round(time.time()-t,1),[ (p.name,len(p.data.curves)) for p in PELOS],flush=True)
s=setup(pct=100,spp=spp,mb=False); s.cycles.denoising_prefilter='FAST'; s.cycles.use_light_tree=False; s.view_settings.view_transform='Standard'; s.view_settings.look='None'; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'; s.render.image_settings.exr_codec='ZIP'; s.render.image_settings.color_mode='RGB'; s.render.fps=24; s.cycles.max_bounces=5; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=2; s.cycles.transmission_bounces=3; s.cycles.adaptive_threshold=.05; bpy.context.scene.cycles_curves.shape='RIBBONS'
O=list(bpy.data.objects); lu=[o for o in O if o.type=='LIGHT']; ra=[o for o in O if o.get('rayo') and o.type!='LIGHT']; bg=s.world.node_tree.nodes['Background']; w0=bg.inputs[1].default_value; ci=[o.data.materials[0].node_tree.nodes for o in O if o.name=='Cielo' and 'R' in o.data.materials[0].node_tree.nodes]; e0=ci[0]['E'].inputs[1].default_value if ci else 0
def modo(b): # igual que rj.py: a = luz de siempre, b = relámpago
    for l in lu: l.hide_render=(l.get('rayo',0)==1)!=b
    for o in ra: o.hide_render=not b
    bg.inputs[1].default_value=0 if b else w0
    for n in ci: n['E'].inputs[1].default_value=0 if b else e0; n['R'].inputs[1].default_value=2.6 if b else 0
PT=[]
for p in PELOS:
    q=np.empty(len(p.data.points)*3,np.float32); p.data.points.foreach_get('position',q); q=q.reshape(-1,3); PT.append(q[::max(1,len(q)//4000)])
W,H=1080,1920; MG=70
def caja(k): # rectángulo de la cabeza en píxeles, con margen; None si no se ve
    cam_=s.camera; bpy.context.view_layer.update(); P=PT[k]@np.array(PELOS[k].matrix_world)[:3,:3].T+np.array(PELOS[k].matrix_world)[:3,3]; M=np.array(cam_.matrix_world.inverted()); C=P@M[:3,:3].T+M[:3,3]; z=-C[:,2]; f=cam_.data.lens/cam_.data.sensor_width*max(W,H) if cam_.data.sensor_fit in('AUTO','VERTICAL') else cam_.data.lens/cam_.data.sensor_width*W
    if (z<.05).any(): return None
    x=W/2+C[:,0]/z*f; y=H/2-C[:,1]/z*f; x0,x1,y0,y1=x.min()-MG,x.max()+MG,y.min()-MG,y.max()+MG
    if x1<MG+6 or x0>W-MG-6 or y1<MG+6 or y0>H-MG-6: return None
    return max(0,int(x0)),min(W,int(x1)),max(0,int(y0)),min(H,int(y1))
BD=os.environ.get('ORIG','/tmp/claude-0/s/805329790446/scratchpad/jesus/f_'+v); F=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else sorted({int(x[:5]) for x in os.listdir(BD) if x.endswith('_a.exr')},key=lambda f:(f%2,f))
s.render.use_border=True; s.render.use_crop_to_border=True
for f in F:
    I['up'](f); s.cycles.seed=f; t=time.time(); n=0
    for k in range(len(PELOS)):
        c=caja(k)
        if c is None: continue
        for b in 'ab':
            p=f'{d}/{f:05d}_{b}_{k}.exr'
            if os.path.exists(p) or not os.path.exists(f'{BD}/{f:05d}_{b}.exr'): continue
            x0,x1,y0,y1=c; s.render.border_min_x=x0/W; s.render.border_max_x=x1/W; s.render.border_min_y=1-y1/H; s.render.border_max_y=1-y0/H; modo(b=='b'); s.render.filepath=d+'/tmp.exr'; bpy.ops.render.render(write_still=True); json.dump(c,open(p[:-4]+'.json','w')); os.rename(d+'/tmp.exr',p); n+=1
    if n: print('F',v,f,n,c,round(time.time()-t,1),flush=True)
print('FIN',v,flush=True)
