from figura import *; import poses,time
J='/tmp/claude-0/s/805329790446/scratchpad/jesus/'
bpy.ops.wm.read_factory_settings(use_empty=True); t=time.time()
j=Jesus(poses.cruz((11,-8,-8))); j.melena(2200,14); j.barba(5000); j.corona(); T=j.sangre_frente(); j.cuerpo(T); print('hecho',time.time()-t)
world((.02,.03,.05),1); H=j.hw+j.up*.05
for n,l,sz,c_,p in(('k',(-.9,-.5,.9),(.5,.5),(.75,.87,1),16),('r',(.8,.7,.6),(.5,.8),(.6,.8,1),13),('f',(-.5,-1.0,-.7),(1,1),(1,.72,.5),14)):
    o=area(n,Vector(H)+Vector(l),(0,0,0),sz,c_,p); aim(o,H)
k=cam(85); s=setup(720,900,75,14,False); s.render.image_settings.file_format='JPEG'
for i,(q,le) in enumerate((((-.42,-.75,-.40),75),)):
    k.location=Vector(H)+Vector(q); k.data.lens=le; aim(k,Vector(H)+Vector((0,0,-.03))); s.render.filepath=J+f'c{i}.jpg'; bpy.ops.render.render(write_still=True)
