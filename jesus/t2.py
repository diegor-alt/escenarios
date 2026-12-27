from tela import *; import poses,time
J='/tmp/claude-0/s/805329790446/scratchpad/jesus/'; bpy.ops.wm.read_factory_settings(use_empty=True); t=time.time()
Q=poses.cruz((11,-8,-8)); c=Cuerpo(FORMA)
for s_ in 'LR': gira_palma(c,Q,s_,(0,-1,0)); dedos(c,Q,s_)
import json; json.dump({k:{a:(np.array(b).tolist() if a=='d' else b if a=='t' else [[np.array(e).tolist(),g] for e,g in (b if isinstance(b,list) else [b])]) for a,b in v.items()} for k,v in Q.items()},open('cruz.json','w'))
v=c.pose(Q); bf=[f for f,g in zip(c.F,c.G) if g=='body']; hip=(c.H['upperleg01.L']+c.H['upperleg01.R'])/2; print('cadera',hip,time.time()-t)
gv,gf=tubo((hip[0],hip[1]+.012),.150,.118,hip[2]+.085,hip[2]-.20,240,42,.16,31,.10); th=np.arange(240)/240*6.283; pin=np.zeros(len(gv)); pin[:480]=1
for j in range(43): gv[j*240:(j+1)*240,2]-=(j/42)*(.05*np.sin(th-1.2)+.03*np.sin(2*th+.4))-.035*(1-j/42)*np.cos(th+.9)
# cintura pegada al cuerpo
bv=BVHTree.FromPolygons(v.tolist(),bf)
for i in range(720):
    ce=Vector((hip[0],hip[1]+.012,gv[i][2])); d=Vector(gv[i])-ce; d.z=0; d.normalize(); h=bv.ray_cast(ce+d*.5,-d)
    if h[0]: r=(h[0]-ce).length+.007+.005*math.sin(i%240/240*6.28*41+2*math.sin(i%240*.08)); r=min(r,.2); gv[i][:2]=(ce+d*r)[:2]
T=simula(gv,gf,[v],bf,pin,45,flex=.03,masa=.35); 
# lazo que cuelga del nudo, en su costado derecho
kx=Vector((-.165,hip[1]-.03,hip[2]+.07)); nx,ny=26,60; lv=[];lf=[]
for j in range(ny+1):
    for i in range(nx+1): u=i/nx-.5; lv.append((kx.x-.012-.004*math.sin(u*40)-.02*j/ny,kx.y+u*(.035+.11*min(1,j/12)),kx.z-j/ny*.36-.03*u))
for j in range(ny):
    for i in range(nx): a=j*(nx+1)+i; lf.append((a,a+1,a+nx+2,a+nx+1))
lp=np.zeros(len(lv)); lp[:(nx+1)*2]=1; tt=[a for f in gf for a in((f[0],f[1],f[2],f[3]),)]; todo=np.concatenate([v,T]); Lz=simula(np.array(lv),lf,[todo],bf+[tuple(x+len(v) for x in f) for f in tt],lp,40,flex=.02,masa=.35)
nv=[];nf=[]
for q_ in range(3): # nudo
    A=[kx+Vector((-.012+.013*math.cos(a+q_)*(1 if q_ else .8),.022*math.sin(a+q_*2.1),.016*math.sin(2*a+q_)+.004*q_)) for a in np.linspace(0,6.28,24,endpoint=False)]; j0=len(nv)
    for i,a in enumerate(A):
        d=(A[(i+1)%24]-A[i-1]).normalized(); e=d.cross(Vector((1,.2,.1))).normalized(); g_=d.cross(e); nv+=[tuple(a+(e*math.cos(x)+g_*math.sin(x))*.011*(1+.25*math.sin(3*x+i))) for x in np.arange(10)*.6283]
    nf+=[(j0+i*10+x,j0+i*10+(x+1)%10,j0+((i+1)%24)*10+(x+1)%10,j0+((i+1)%24)*10+x) for i in range(24) for x in range(10)]
n1=len(T); n2=n1+len(Lz); gf=gf+[tuple(x+n1 for x in f) for f in lf]+[tuple(x+n2 for x in f) for f in nf]; T=np.concatenate([T,Lz,np.array(nv)]); np.savez('pano.npz',v=T,f=np.array(gf)); print('tela',time.time()-t)
obj('C',v,bf,mat('p',(.5,.28,.18))[0],1); o=obj('P',T,gf,tejido('Lino',(.42,.36,.27),.8,.5),1); q=o.modifiers.new('g','SOLIDIFY'); q.thickness=.003
world((.05,.06,.08),1)
for n,l,p in(('k',(-1.5,-1.5,2.5),50),('r',(1.5,1,2.5),60)): a=area(n,l,(0,0,0),(.6,.6),(1,1,1),p); aim(a,(0,0,1))
k=cam(50); s=setup(800,1000,60,12,False); s.render.image_settings.file_format='JPEG'
for i,(q,g,le) in enumerate((((-.5,-1.9,1.0),(0,0,.95),75),((.75,-.8,1.75),tuple(c.H['finger3-1.L']),90))):
    k.location=q; k.data.lens=le; aim(k,g); s.render.filepath=J+f'd{i}.jpg'; bpy.ops.render.render(write_still=True)
print('fin',time.time()-t)
