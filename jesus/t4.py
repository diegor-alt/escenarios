from tunica import *; import time,sys
J='/tmp/claude-0/s/805329790446/scratchpad/jesus/'; bpy.ops.wm.read_factory_settings(use_empty=True); t=time.time(); c=Cuerpo(FORMA); bf=[f for f,g in zip(c.F,c.G) if g=='body']
T,F,pin=simula_tunica(c,[(poses.carga(.0),(0,0,0))],14,14); print('tela',len(T[0]),round(time.time()-t))
for i,u in enumerate((0,.5,1)): v=c.pose(poses.carga(u)); obj('C',v+np.array([i*1.1,0,0]),bf,mat('p',(.5,.28,.18))[0],1); print(u,c.H['foot.L'].round(2),c.H['foot.R'].round(2))
o=obj('T',T[0],F,tejido('Tun',(.45,.40,.33)),1); q=o.modifiers.new('g','SOLIDIFY'); q.thickness=.003; world((.25,.27,.32),1)
for n,l,p in(('k',(-2.5,-2.5,3.5),200),('r',(2.5,2,2.5),120)): a=area(n,l,(0,0,0),(.6,.6),(1,1,1),p); aim(a,(0.8,0,1))
k=cam(38); s=setup(1300,900,60,8,False); s.render.image_settings.file_format='JPEG'; k.location=(-2.2,-3.4,1.3); aim(k,(.75,0,.8)); s.render.filepath=J+'g.jpg'; bpy.ops.render.render(write_still=True); print('fin',round(time.time()-t))
