from lib import *
root=load(); floor(); world()
area('top',(0,.1,3.4),(0,0,0),(1.1,5.5),(1,.97,.93),260)
area('izq',(-3.6,0,1.5),(0,math.radians(-80),0),(.35,6),(.45,.7,1),190)
area('der',(3.6,.5,1.3),(0,math.radians(80),0),(.25,6),(1,.45,.25),170)
area('tras',(0,5,2),(math.radians(-70),0,0),(5,.4),(.6,.8,1),260)
c=cam(42); c.location=(-3.6,-6.6,1.15); aim(c,(0,-.2,.55)); s=setup(pct=int(sys.argv[1]),spp=int(sys.argv[2]),mb=False)
s.render.image_settings.file_format='PNG'
s.render.filepath='/tmp/claude-0/s/805329790446/scratchpad/car/t2.png'
t=time.time(); bpy.ops.render.render(write_still=True); print('T1',time.time()-t); t=time.time(); c.location.x+=.05; bpy.ops.render.render(write_still=True); print('T2',time.time()-t)
