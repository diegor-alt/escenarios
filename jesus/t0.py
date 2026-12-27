import sys; sys.path.insert(0,'/home/user/coches')
from lib import *; from cuerpo import *
import numpy as np
FORMA={'macrodetails/caucasian-male-young':.7,'macrodetails/african-male-young':.12,'macrodetails/asian-male-young':.18,
'macrodetails/universal-male-young-averagemuscle-averageweight':.30,'macrodetails/universal-male-young-averagemuscle-minweight':.40,'macrodetails/universal-male-young-maxmuscle-minweight':.30,
'head/head-oval':.3,'head/head-fat-decr':.5,'nose/nose-hump-incr':.35,'nose/nose-scale-vert-incr':.35,'chin/chin-width-decr':.2,'torso/torso-vshape-incr':.3,'stomach/stomach-tone-incr':.6}
bpy.ops.wm.read_factory_settings(use_empty=True)
c=Cuerpo(FORMA); 
CR={'spine03':dict(r=((1,0,0),6)),'spine01':dict(r=((0,1,0),-3)),
'clavicle.L':dict(r=((0,1,0),-14)),'clavicle.R':dict(r=((0,1,0),14)),
'neck01':dict(r=[((1,0,0),24),((0,1,0),-9)]),'neck03':dict(r=[((1,0,0),14),((0,1,0),-8)]),'head':dict(r=[((1,0,0),14),((0,1,0),-9),((0,0,1),-14)])}
for s,x in(('L',1),('R',-1)):
    CR|={f'upperarm01.{s}':dict(d=(x,.02,.34)),f'upperarm02.{s}':dict(d=(x,.03,.36)),f'lowerarm01.{s}':dict(d=(x,.05,.46)),f'lowerarm02.{s}':dict(d=(x,.07,.46),t=0),f'wrist.{s}':dict(d=(x,.05,.36)),
     f'upperleg01.{s}':dict(d=(.12*x,-.42,-1)),f'upperleg02.{s}':dict(d=(-.10*x,-.46,-1)),f'lowerleg01.{s}':dict(d=(-.22*x,.40,-1)),f'lowerleg02.{s}':dict(d=(-.22*x,.40,-1)),f'foot.{s}':dict(d=(-.0*x,-.42,-1))}
for nm,Q in(('rest',{}),('cruz',CR)):
    v=c.pose(Q); fs=[f for f,g in zip(c.F,c.G) if g in('body','helper-l-eye','helper-r-eye')]
    m=bpy.data.meshes.new(nm); m.from_pydata(v.tolist(),[],fs); [setattr(p,'use_smooth',True) for p in m.polygons]; o=bpy.data.objects.new(nm,m); bpy.context.collection.objects.link(o); o.location.x=0 if nm=='rest' else 1.6
    mo=o.modifiers.new('s','SUBSURF'); mo.levels=mo.render_levels=1
    print(nm,{k:c.H[k].round(3).tolist() for k in('head','wrist.L','wrist.R','foot.L','foot.R','finger3-1.L')})
world((.3,.32,.36),.5); area('a',(-2,-3,3),(0,0,0),(1,1),(1,.9,.8),200); aim(bpy.data.objects['a'],(.8,0,1)); area('b',(3,2,3),(0,0,0),(1,1),(.6,.8,1),300); aim(bpy.data.objects['b'],(.8,0,1))
k=cam(35); k.location=(1.3,-4.6,1.1); aim(k,(1.1,0,1.0)); s=setup(1200,900,60,16,False); s.render.image_settings.file_format='JPEG'; s.render.filepath='/tmp/claude-0/s/805329790446/scratchpad/jesus/t0.jpg'; bpy.ops.render.render(write_still=True)
k.data.lens=150; k.location=(.55,-3.4,1.62); aim(k,(0,0,1.57)); s.render.filepath='/tmp/claude-0/s/805329790446/scratchpad/jesus/t1.jpg'; bpy.ops.render.render(write_still=True)
