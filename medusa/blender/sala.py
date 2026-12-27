# Salón de noche frente al mar, sin lámpara (la lámpara se dibuja en vivo). Dos capas de luz: lámpara y luna.
import bpy,bmesh,sys,math,numpy as np
from mathutils import Vector,noise
ar=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]; W,H,SPP,OUT,CAPAS=int(ar[0]),int(ar[1]),int(ar[2]),ar[3],ar[4]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=bpy.context.collection; rng=np.random.default_rng(7)
def lin(h): c=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return[(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in c]+[1]
def mat(n,c,ro=.6,esp=.4,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=lin(c); b.inputs['Roughness'].default_value=ro; b.inputs['Specular IOR Level'].default_value=esp
    for a,v in k.items(): b.inputs[a].default_value=v
    return m,t,b
def nod(t,tp,**k):
    n=t.nodes.new(tp)
    for a,v in k.items():
        if hasattr(n,a) and a not in n.inputs: setattr(n,a,v)
        else: n.inputs[a.replace('_',' ')].default_value=v
    return n
def ruido(t,esc,det=6,ro=.55,est=(1,1,1),dis=0): # ruido en coordenadas de objeto
    c=nod(t,'ShaderNodeTexCoord'); m=nod(t,'ShaderNodeMapping'); m.inputs['Scale'].default_value=est; n=nod(t,'ShaderNodeTexNoise'); n.inputs['Scale'].default_value=esc; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=ro; n.inputs['Distortion'].default_value=dis; t.links.new(c.outputs['Object'],m.inputs[0]); t.links.new(m.outputs[0],n.inputs['Vector']); return n
def rampa(t,s,ps):
    r=nod(t,'ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(ps): e.new(.5)
    for x,(p,c) in zip(e,ps): x.position=p; x.color=lin(c)
    t.links.new(s,r.inputs[0]); return r.outputs[0]
def relieve(t,b,s,f,d=.01,prev=None):
    n=nod(t,'ShaderNodeBump'); n.inputs['Strength'].default_value=f; n.inputs['Distance'].default_value=d; t.links.new(s,n.inputs['Height'])
    if prev: t.links.new(prev,n.inputs['Normal'])
    t.links.new(n.outputs[0],b.inputs['Normal']); return n.outputs[0]
def obj(n,v,f,m,su=0,suave=True,bi=0):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(x) for x in v],[],f); me.update(); o=bpy.data.objects.new(n,me); C.objects.link(o); me.materials.append(m)
    if suave: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if bi: x=o.modifiers.new('b','BEVEL'); x.width=bi; x.segments=4; x.limit_method='ANGLE'
    if su: x=o.modifiers.new('s','SUBSURF'); x.levels=x.render_levels=su
    return o
def rej(nu,nv,fn,cu=False,cv=False): # rejilla paramétrica
    v=[fn(i/(nu if cu else nu-1),j/(nv if cv else nv-1)) for i in range(nu) for j in range(nv)]; f=[]
    for i in range(nu if cu else nu-1):
        for j in range(nv if cv else nv-1): a,b=(i+1)%nu,(j+1)%nv; f.append((i*nv+j,a*nv+j,a*nv+b,i*nv+b))
    return v,f
def caja(n,c,d,m,bi=.01):
    x,y,z=c; a,b,e=[q/2 for q in d]; v=[(x+i*a,y+j*b,z+k*e) for i in(-1,1) for j in(-1,1) for k in(-1,1)]; return obj(n,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,suave=bi>0,bi=bi)
def torno(n,p,m,c=(0,0,0),s=96,de=0):
    k=len(p); r=rng.normal(size=4); v,f=rej(s,k,lambda a,b:(lambda q,an:(c[0]+q[0]*(1+de*math.sin(3*an+r[0]))*math.cos(an),c[1]+q[0]*(1+de*math.sin(2*an+r[1]))*math.sin(an),c[2]+q[1]))(p[round(b*(k-1))],a*2*math.pi),cu=True); return obj(n,v,f,m,1)
# --- materiales
cal,t,b=mat('cal','#cdbba9',.82,.25); a=ruido(t,1.1,8,.6); b2=ruido(t,7.,9,.62,(1,1,.55)); t.links.new(rampa(t,a.outputs[0],[(.32,'#bfa993'),(.5,'#cfbeac'),(.72,'#dccfbf')]),b.inputs['Base Color']); e=relieve(t,b,b2.outputs[0],.35,.02); c=ruido(t,2.2,3,.5); relieve(t,b,c.outputs[0],.55,.05,e)
suelo,t,b=mat('suelo','#7a5a42',.42,.5); co=nod(t,'ShaderNodeTexCoord'); br=nod(t,'ShaderNodeTexBrick'); br.offset=.5; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=.62; br.inputs['Row Height'].default_value=.62; br.inputs['Mortar Size'].default_value=.004; br.inputs['Mortar Smooth'].default_value=.3; br.inputs['Color1'].default_value=lin('#8a6a55'); br.inputs['Color2'].default_value=lin('#775644'); br.inputs['Mortar'].default_value=lin('#3e2f27'); t.links.new(co.outputs['Object'],br.inputs['Vector']); r1=ruido(t,3.,9,.62,dis=.6); mx=nod(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=.75; t.links.new(br.outputs[0],mx.inputs[6]); t.links.new(rampa(t,r1.outputs[0],[(.3,'#a99c92'),(.7,'#ffffff')]),mx.inputs[7]); t.links.new(mx.outputs[2],b.inputs['Base Color']); r2=ruido(t,9.,6); e=relieve(t,b,br.outputs['Fac'],-.5,.004); relieve(t,b,r2.outputs[0],.12,.01,e); mr=nod(t,'ShaderNodeMapRange'); mr.inputs[3].default_value=.26; mr.inputs[4].default_value=.55; t.links.new(r1.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],b.inputs['Roughness'])
def tela(n,c1,c2,esc=260,f=.5):
    m,t,b=mat(n,c1,.95,.15); b.inputs['Sheen Weight'].default_value=.35; v=nod(t,'ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=esc; co=nod(t,'ShaderNodeTexCoord'); t.links.new(co.outputs['Object'],v.inputs['Vector']); a=ruido(t,esc*.25,5,.7); mz=nod(t,'ShaderNodeMath',operation='ADD'); t.links.new(v.outputs[0],mz.inputs[0]); t.links.new(a.outputs[0],mz.inputs[1]); t.links.new(rampa(t,a.outputs[0],[(.3,c2),(.65,c1)]),b.inputs['Base Color']); w=ruido(t,5.,4,.5); e=relieve(t,b,w.outputs[0],.3,.03); relieve(t,b,mz.outputs[0],f,.004,e); return m
boucle=tela('boucle','#d9cdbf','#b8a898',150,.9); lino=tela('lino','#c98f7c','#a8705e',420,.4); lino2=tela('lino2','#5f7472','#4a5d5c',420,.4); lana=tela('lana','#cbbdab','#a99a87',120,1.)
trav,t,b=mat('trav','#cdb79c',.5,.4); a=ruido(t,3.5,9,.65,(1,1,5),.8); t.links.new(rampa(t,a.outputs[0],[(.3,'#a88f73'),(.5,'#cbb497'),(.7,'#e0cfb8')]),b.inputs['Base Color']); v=ruido(t,26.,4,.6,(1,1,3)); q=nod(t,'ShaderNodeMapRange'); q.inputs[1].default_value=.30; q.inputs[2].default_value=.40; t.links.new(v.outputs[0],q.inputs[0]); relieve(t,b,q.outputs[0],.7,.006)
cer,t,b=mat('cer','#3a3230',.55,.4); a=ruido(t,14.,7,.6); t.links.new(rampa(t,a.outputs[0],[(.35,'#2a2423'),(.7,'#5a4c45')]),b.inputs['Base Color']); relieve(t,b,a.outputs[0],.35,.01)
cer2,t,b=mat('cer2','#e6dccf',.35,.5); a=ruido(t,20.,5); relieve(t,b,a.outputs[0],.12,.01)
rama,t,b=mat('rama','#8f7a63',.9,.2); mad,t,b=mat('mad','#4d3527',.45,.4); a=ruido(t,5.,8,.6,(1,1,9),1.2); t.links.new(rampa(t,a.outputs[0],[(.3,'#33221a'),(.7,'#6b4b38')]),b.inputs['Base Color'])
pap,_,_=mat('pap','#efe6d8',.85,.2); lib1,_,_=mat('lib1','#7d3b33',.7,.3); lib2,_,_=mat('lib2','#24434a',.7,.3)
# --- arquitectura: pared con hueco en arco, suelo, techo con vigas
yP,xa,wa,ha=1.75,-1.62,.62,2.25 # pared, centro del arco, semiancho, altura
cu=bpy.data.curves.new('pared','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=.17; cu.bevel_depth=.012; cu.bevel_resolution=3
def linea(ps): s=cu.splines.new('POLY'); s.points.add(len(ps)-1); [setattr(p,'co',(x,z,0,1)) for p,(x,z) in zip(s.points,ps)]; s.use_cyclic_u=True
linea([(-6,-.02),(6,-.02),(6,3.2),(-6,3.2)]); z0=ha-wa; linea([(xa-wa,.0)]+[(xa-wa*math.cos(a),z0+wa*math.sin(a)) for a in np.linspace(0,math.pi,60)]+[(xa+wa,.0)])
o=bpy.data.objects.new('pared',cu); C.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(0,yP+.17,0); cu.materials.append(cal)
obj('suelo',[(-6,-6,0),(6,-6,0),(6,2.2,0),(-6,2.2,0)],[(0,1,2,3)],suelo,suave=False); obj('techo',[(-6,-6,2.96),(-6,2.2,2.96),(6,2.2,2.96),(6,-6,2.96)],[(0,1,2,3)],cal,suave=False)
for x in np.arange(-4.4,5,1.1): caja('viga',(x,-2,2.90),(.13,8,.15),mad,.012)
obj('ladoI',[(-4.2,-6,0),(-4.2,2,0),(-4.2,2,3),(-4.2,-6,3)],[(0,1,2,3)],cal,suave=False); obj('ladoD',[(4.2,-6,0),(4.2,-6,3),(4.2,2,3),(4.2,2,0)],[(0,1,2,3)],cal,suave=False); obj('tras',[(-4.2,-6,0),(-4.2,-6,3),(4.2,-6,3),(4.2,-6,0)],[(0,1,2,3)],cal,suave=False)
# --- mar y terraza
agua,t,b=mat('agua','#04141c',.06,.6); a=ruido(t,1.2,7,.6,(1,.35,1)); a2=ruido(t,9.,5,.6,(1,.4,1)); e=relieve(t,b,a.outputs[0],.6,.25); relieve(t,b,a2.outputs[0],.35,.03,e); obj('mar',[(-90,6,-1.4),(60,6,-1.4),(60,160,-1.4),(-90,160,-1.4)],[(0,1,2,3)],agua,suave=False); caja('terraza',(-1.6,3.1,-.06),(9,2.6,.1),trav,.01)
# --- cortina de lino
cort,t,b=mat('cort','#d8cbbb',.9,.2); tr=nod(t,'ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value=lin('#d8cbbb'); ms=nod(t,'ShaderNodeMixShader'); ms.inputs[0].default_value=.42; sal=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL'); t.links.new(b.outputs[0],ms.inputs[1]); t.links.new(tr.outputs[0],ms.inputs[2]); t.links.new(ms.outputs[0],sal.inputs[0]); w=ruido(t,160.,3,.6,(1,1,.4)); relieve(t,b,w.outputs[0],.35,.003)
def cor(x0,x1,s): fr=9; v,f=rej(260,40,lambda a,b:(x0+(x1-x0)*a+.012*math.sin(a*61+s),yP-.16+(.045+.03*(1-b))*math.sin(a*fr*6.283+.8*math.sin(a*9+s)+.35*(1-b)*math.sin(a*23+s))+.02*math.sin(a*5+s),.02+2.62*b)); obj('cort',v,f,cort)
cor(-2.62,-2.02,1.); cor(-1.16,-.86,3.)
# --- sofá redondo
def bloque(n,c,d,m,r=.12,ab=0.,s=0):
    k=14; bm=bmesh.new(); bmesh.ops.create_cube(bm,size=2); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=k,use_grid_fill=True); rr=min(r,min(d)/2*.98); q=[x/2-rr for x in d]
    for v in bm.verts: p=Vector((v.co.x*d[0]/2,v.co.y*d[1]/2,v.co.z*d[2]/2)); i=Vector([max(-q[j],min(q[j],p[j])) for j in range(3)]); u=p-i; u=u.normalized()*rr if u.length>1e-6 else u; w=i+u; nn=noise.noise(Vector((w.x*2.3+s,w.y*2.3,w.z*2.3)))*.02+noise.noise(Vector((w.x*6+s,w.y*6,w.z*6)))*.007; w+=(u.normalized() if u.length else Vector((0,0,1)))*nn; w.z+=ab*(1-(2*w.x/d[0])**2)*(1-(2*w.y/d[1])**2)*(1 if w.z>0 else -.3); v.co=w+Vector(c)
    me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); o=bpy.data.objects.new(n,me); C.objects.link(o); x=o.modifiers.new('s','SUBSURF'); x.levels=x.render_levels=1; return o
bloque('base',(1.05,1.02,.22),(2.5,1.0,.36),boucle,.13,0,1); bloque('as1',(.46,.92,.47),(1.2,.86,.22),boucle,.10,.03,2); bloque('as2',(1.66,.92,.47),(1.2,.86,.22),boucle,.10,.03,3); bloque('res',(1.05,1.42,.62),(2.56,.30,.62),boucle,.15,0,4)
def cojin(c,l,m,rot,s):
    v=[];n=36
    for sg in(1,-1):
        for i in range(n):
            for j in range(n):
                a,b=2*i/(n-1)-1,2*j/(n-1)-1; e=(max(0,1-a**4)*max(0,1-b**4))**.55; q=1-.07*(1-abs(a))*abs(b)**3-.0; p=1-.07*(1-abs(b))*abs(a)**3; z=sg*(l*.23*e+.010*noise.noise(Vector((a*3+s,b*3,sg)))*e+.012*math.sin(a*9+b*5+s)*e*abs(a*b)); v.append((a*l/2*p,b*l/2*q,z))
    f=[(k+i*n+j,k+(i+1)*n+j,k+(i+1)*n+j+1,k+i*n+j+1) for k in(0,n*n) for i in range(n-1) for j in range(n-1)]; o=obj('cojin',v,f,m); o.rotation_euler=rot; o.location=c
cojin((.30,1.12,.80),.50,lino,(1.22,.08,.12),1); cojin((.72,1.10,.76),.42,lino2,(1.15,-.10,-.18),5)
# --- mesa de travertino, cuenco, libros, jarrón con ramas
torno('mesa',[(0,.33),(.40,.33),(.445,.345),(.455,.372),(.445,.398),(.42,.405),(0,.405)],trav,(0,0,0)); torno('pata',[(.24,0),(.25,.02),(.17,.17),(.21,.33)],trav,(0,0,0))
torno('cuenco',[(0,.012),(.05,.010),(.06,.0),(.075,.012),(.125,.05),(.145,.092),(.139,.094),(.115,.055),(.06,.024),(0,.02)],cer,(-.17,-.10,.405),de=.02)
caja('l1',(.17,-.05,.421),(.24,.17,.030),lib2,.004).rotation_euler=(0,0,0); caja('p1',(.172,-.052,.421),(.236,.172,.022),pap,.001); caja('l2',(.165,-.04,.449),(.21,.15,.024),lib1,.004)
jx,jy=.98-1.95,.92; torno('jarron',[(0,.0),(.10,.0),(.15,.05),(.185,.16),(.18,.28),(.12,.40),(.062,.46),(.055,.52),(.075,.555),(.066,.555),(.046,.52),(.05,.46),(0,.44)],cer2,(jx,jy,0),de=.012)
rc=bpy.data.curves.new('ramas','CURVE'); rc.dimensions='3D'; rc.bevel_depth=1; rc.bevel_resolution=2
def rama_(p,d,l,r,n):
    k=int(6+l*14); s=rc.splines.new('POLY'); s.points.add(k); q=Vector(p); d=Vector(d).normalized()
    for i in range(k+1):
        s.points[i].co=(*q,1); s.points[i].radius=r*(1-.75*i/k)
        if n>0 and i>k*.25 and rng.random()<.42: rama_(q,d+Vector(rng.normal(0,.55,3)),l*rng.uniform(.28,.5),r*(1-.6*i/k)*.7,n-1)
        q=q+d*(l/k); d=(d+Vector(rng.normal(0,.10,3))+Vector((0,0,.015))).normalized()
for i in range(7): rama_((jx,jy,.45),(rng.normal(0,.24),rng.normal(-.05,.16),1),rng.uniform(.7,1.15),.0052,2)
o=bpy.data.objects.new('ramas',rc); C.objects.link(o); rc.materials.append(rama)
v,f=rej(180,140,lambda a,b:(-1.35+2.9*a,-1.35+2.05*b,.012+.006*noise.noise(Vector((a*9,b*9,0)))+.004*noise.noise(Vector((a*60,b*60,1))))); obj('alfombra',v,f,lana)
# --- luces por capas
wd=bpy.data.worlds.new('w'); S.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes['Background']; co=nod(wd.node_tree,'ShaderNodeTexCoord'); sp=nod(wd.node_tree,'ShaderNodeSeparateXYZ'); wd.node_tree.links.new(co.outputs['Generated'],sp.inputs[0]); wd.node_tree.links.new(rampa(wd.node_tree,sp.outputs[2],[(.0,'#54788f'),(.06,'#2c4d69'),(.35,'#0d2038')]),bg.inputs[0])
def luz(n,tp,l,e,c,**k):
    d=bpy.data.lights.new(n,tp); d.energy=e; d.color=lin(c)[:3]
    for a,v in k.items(): setattr(d,a,v)
    o=bpy.data.objects.new(n,d); C.objects.link(o); o.location=l; return o
LX=(0,0,1.62); L1=[luz('foco','POINT',LX,46,'#ffe2c8',shadow_soft_size=.075),luz('halo','POINT',(0,0,1.50),16,'#ffe2c8',shadow_soft_size=.26)]
lu=luz('luna','SUN',(0,0,5),1.5,'#b9d2ff',angle=.012); lu.rotation_euler=Vector((.62,-1,-.62)).to_track_quat('-Z','Y').to_euler(); rel=luz('rel','AREA',(xa,yP+.5,1.5),16,'#7ea6d8',shape='RECTANGLE',size=1.2,size_y=2.0); rel.rotation_euler=(-math.pi/2,0,0); rel.visible_camera=False; L2=[lu,rel]
for o in L1+L2: o.visible_camera=False
cam=bpy.data.cameras.new('c'); co_=bpy.data.objects.new('c',cam); C.objects.link(co_); co_.location=(0,-3.9,1.32); co_.rotation_euler=(math.pi/2,0,0); cam.sensor_fit='VERTICAL'; cam.angle_y=math.radians(46); S.camera=co_
S.render.engine='CYCLES'; c=S.cycles; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=7; c.diffuse_bounces=4; c.glossy_bounces=3; c.sample_clamp_indirect=4; c.caustics_reflective=c.caustics_refractive=False; S.render.resolution_x,S.render.resolution_y=W,H; S.render.threads_mode='FIXED'; S.render.threads=4; S.view_settings.view_transform='Standard'; S.render.image_settings.file_format='OPEN_EXR'; S.render.image_settings.color_depth='16'; S.render.use_persistent_data=True
for n in CAPAS:
    for o in L1: o.hide_render=n!='l'
    for o in L2: o.hide_render=n!='m'
    bg.inputs[1].default_value=.30 if n=='m' else 0; S.render.filepath=f'{OUT}_{n}.exr'; bpy.ops.render.render(write_still=True)
