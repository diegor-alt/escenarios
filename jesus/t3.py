from calvario import *; import time,sys
J='/tmp/claude-0/s/805329790446/scratchpad/jesus/'; bpy.ops.wm.read_factory_settings(use_empty=True); t=time.time()
j=crucificado(1500,10,4000,1); print('cristo',time.time()-t); suelo(); me,nt,mv=cielo(); world((.03,.04,.06),.6); print('mundo',time.time()-t)
c=Vector((0,0,Z0+1.1))
for n,l,sz,c_,p in(('k',(-3.2,-3.2,3.2),(1.6,1.6),(.70,.82,1),260),('r',(2.4,2.6,2.2),(1,2),(1,.55,.28),190),('r2',(-2.6,2.6,2.4),(1,2),(.45,.62,1),220),('f',(.6,-3,-1.2),(2,2),(1,.6,.35),30)): a=area(n,c+Vector(l),(0,0,0),sz,c_,p); aim(a,c)
k=cam(50); s=setup(720,1280,60,10,False); s.render.image_settings.file_format='JPEG'
V=[((-.9,-4.3,.75),(0,0,1.95),50),((-.35,-1.25,2.2),tuple(j.hw),60),((.35,-1.0,.62),tuple(j.pf+np.array([0,0,.05])),50),((-.75,-1.0,2.35),tuple(j.pal['R']),70)]
for i in [int(x) for x in sys.argv[1]]:
    q,g,le=V[i]; k.location=q; k.data.lens=le; aim(k,g); s.render.filepath=J+f'e{i}.jpg'; bpy.ops.render.render(write_still=True); print('v',i,round(time.time()-t))
