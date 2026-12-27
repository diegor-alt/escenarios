from lib import *
root=load(); floor(); world()
area('top',(0,.1,3.4),(0,0,0),(1.1,5.5),(1,.97,.93),260)
area('izq',(-3.6,0,1.5),(0,math.radians(-80),0),(.35,6),(.45,.7,1),190)
area('der',(3.6,.5,1.3),(0,math.radians(80),0),(.25,6),(1,.45,.25),170)
area('tras',(0,5,2),(math.radians(-70),0,0),(5,.4),(.6,.8,1),260)
c=cam(42); c.location=(-3.6,-6.6,1.15); aim(c,(0,-.2,.55)); s=setup(pct=67,spp=16,mb=False); s.render.image_settings.file_format='PNG'
S=sys.argv[1]
def go(n,**k):
    for a,b in k.items(): setattr(s.cycles,a,b)
    s.render.filepath=f'{S}/p_{n}.png'; c.location.x+=.02; bpy.ops.render.render(write_still=True); t=time.time(); c.location.x+=.02; bpy.ops.render.render(write_still=True); print('T',n,round(time.time()-t,1),flush=True)
go('16spp'); go('16rebotes4',max_bounces=4,transmission_bounces=4,glossy_bounces=3,diffuse_bounces=1); go('8spp',samples=8); 
s.cycles.use_denoising=False; go('8sinden'); s.render.use_motion_blur=True; go('mb')
