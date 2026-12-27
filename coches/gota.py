# 1 unidad = 10 cm. Caída real de 1 m: 0,4515 s. Motor a 9.000 rpm = 150 vueltas/s.
from lib import *
FPS=24; END=19.0; N=int(END*FPS); TI=14.6; TF=.4515; WR=150*2*math.pi; G=98.1
R0,LR=.40,1.5; XC=[-1.62,-.54,.54,1.62]; PH=[0,math.pi,math.pi,0]; HIT=1; ZC=-2.27; PA=math.radians(-34)
def ss(x): x=max(0,min(1,x)); return x*x*(3-2*x)
V0=1.; V1=.0062
_v=[V0+(V1-V0)*ss((i/240-13.5)/1.1) for i in range(int(END*240)+500)]; _c=[0]
for a in _v: _c.append(_c[-1]+a/240)
_k=TF/_c[int(TI*240)]
def tau(t): x=max(0,t)*240; i=int(x); return _k*(_c[i]+(_c[i+1]-_c[i])*(x-i))
def th(t): return PA+WR*(tau(t)-TF)       # ángulo del cigüeñal (impacto: 34° antes del punto alto)
def pin(a): return ZC+R0*math.cos(a)+math.sqrt(LR*LR-(R0*math.sin(a))**2)
ZH=pin(PA)+.35+.05                          # altura del choque
def zdrop(t): return ZH+.5*G*(TF**2-min(tau(t),TF)**2)
def link(o,p=None): bpy.context.collection.objects.link(o); o.parent=p; return o
def mesh(n,v,f,m,smooth=True,par=None):
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); me.materials.append(m); me.validate()
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return link(bpy.data.objects.new(n,me),par)
def lathe(n,pr,m,axis='z',seg=96,a0=0,a1=2*math.pi,par=None,sharp=True):
    v=[];f=[]; full=abs(a1-a0-2*math.pi)<1e-6; c=seg if full else seg+1; k=len(pr)
    for i in range(c):
        a=a0+(a1-a0)*i/seg
        for r,z in pr: v.append((r*math.cos(a),r*math.sin(a),z) if axis=='z' else (z,r*math.cos(a),r*math.sin(a)))
    for i in range(seg):
        for j in range(k-1): p,q=i*k+j,((i+1)%c)*k+j; f.append((p,q,q+1,p+1))
    o=mesh(n,v,f,m,True,par)
    if sharp: e=o.modifiers.new('b','EDGE_SPLIT'); e.split_angle=math.radians(35)
    return o
def box(n,a,b,m,par=None,bev=.02):
    v=[(x,y,z) for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])]; o=mesh(n,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False,par); w=o.modifiers.new('b','BEVEL'); w.width=bev; w.segments=3; return o
def metal(n,c,r,bump=0,an=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; setv(m,Base_Color=(*c,1),Metallic=1.,Roughness=r,Anisotropic=an); nt=m.node_tree; b=nt.nodes['Principled BSDF']
    t=nt.nodes.new('ShaderNodeTexCoord'); q=nt.nodes.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=9; q.inputs['Detail'].default_value=8; mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=r*.7; mr.inputs[4].default_value=r*1.5
    nt.links.new(t.outputs['Object'],q.inputs['Vector']); nt.links.new(q.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs['Roughness']); return m
def build():
    random.seed(11); bpy.ops.wm.read_factory_settings(use_empty=True); world((.0012,.002,.0035),1)
    AL=metal('Alu',(.80,.81,.83),.20); ST=metal('Acero',(.55,.57,.60),.13); DK=metal('Negro',(.05,.052,.058),.32); GO=metal('Dorado',(.95,.55,.20),.18)
    def anillos(m,sc,st): # marcas de torno concéntricas
        nt=m.node_tree; N=nt.nodes.new; tc=N('ShaderNodeTexCoord'); w=N('ShaderNodeTexWave'); w.wave_type='RINGS'; w.rings_direction='Z'; w.inputs['Scale'].default_value=sc; w.inputs['Distortion'].default_value=.4; bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=st; bp.inputs['Distance'].default_value=.004; nt.links.new(tc.outputs['Object'],w.inputs['Vector']); nt.links.new(w.outputs[1],bp.inputs['Height']); nt.links.new(bp.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
    PIS=metal('Piston',(.80,.81,.83),.17); anillos(PIS,14,.35); anillos(GO,18,.25)
    # titanio azulado por el calor
    TI2=metal('Titanio',(.4,.4,.6),.16); nt=TI2.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); q=nt.nodes.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=1.6; q.inputs['Detail'].default_value=3; cr=nt.nodes.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.3; e[0].color=(.05,.16,.75,1); e[1].position=.72; e[1].color=(.95,.55,.15,1); x=e.new(.5); x.color=(.42,.08,.55,1); nt.links.new(tc.outputs['Object'],q.inputs['Vector']); nt.links.new(q.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    HOT=bpy.data.materials.new('Rojo vivo'); HOT.use_nodes=True; nt=HOT.node_tree; setv(HOT,Base_Color=(.12,.05,.03,1),Roughness=.5,Metallic=1.); b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=7; cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[0].color=(.30,.004,.0,1); cr.color_ramp.elements[1].position=.72; cr.color_ramp.elements[1].color=(1,.13,.008,1); nt.links.new(tc.outputs['Object'],nz.inputs['Vector']); nt.links.new(nz.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.5
    W=bpy.data.materials.new('Agua'); W.use_nodes=True; setv(W,Base_Color=(1,1,1,1),Roughness=0.,IOR=1.333,Transmission_Weight=1.)
    # cigüeñal: gira alrededor de X
    CK=link(bpy.data.objects.new('Cig',None)); CK.location=(0,0,ZC); xs=[-2.16,-1.08,0,1.08,2.16]
    for x in xs: lathe('Apoyo',[(0,x-.13),(.2,x-.13),(.2,x+.13),(0,x+.13)],ST,'x',par=CK)
    lathe('Eje',[(0,2.1),(.16,2.1),(.16,3.1),(0,3.1)],ST,'x',par=CK)
    for x,ph in zip(XC,PH):
        g=link(bpy.data.objects.new('codo',None),CK); g.rotation_euler=(-ph,0,0)
        o=lathe('Muñon',[(0,-.2),(.18,-.2),(.18,.2),(0,.2)],ST,'x',par=g); o.location=(x,0,R0)
        for s in(-1,1):
            v=[];n=48; P=[]
            for i in range(n):
                a=2*math.pi*i/n; z=math.cos(a); y=math.sin(a); P.append((.27*y,R0+.27*z) if z>.25 else (.66*y,-.12+.62*z) if z<-.02 else (.36*y,.18+.3*z))
            x0=x+s*.27-.075; v=[(x0,y,z) for y,z in P]+[(x0+.15,y,z) for y,z in P]; f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
            o=mesh('Contrapeso',v,f,TI2,False,g); w=o.modifiers.new('b','BEVEL'); w.width=.025; w.segments=3
    # volante dentado
    v=[];f=[];T=88; pr=[]
    for i in range(T*4): r=1.02 if i%4 in(0,1) else 1.10; a=2*math.pi*(i+(.0))/(T*4); pr.append((r*math.sin(a),r*math.cos(a)))
    n=len(pr); v=[(2.55,y,z) for y,z in pr]+[(2.75,y,z) for y,z in pr]+[(2.55,.62*y/math.hypot(y,z),.62*z/math.hypot(y,z)) for y,z in pr]+[(2.75,.62*y/math.hypot(y,z),.62*z/math.hypot(y,z)) for y,z in pr]
    for i in range(n): j=(i+1)%n; f+=[(i,j,n+j,n+i),(i,2*n+i,2*n+j,j),(n+i,n+j,3*n+j,3*n+i),(2*n+i,3*n+i,3*n+j,2*n+j)]
    mesh('Volante',v,f,DK,False,CK)
    for i in range(5): a=i*2*math.pi/5; o=box('Radio',(2.58,-.08,.1),(2.72,.08,.68),GO,CK); o.rotation_euler=(a,0,0)
    # pistones y bielas
    PS=[];BI=[]
    for k,x in enumerate(XC):
        p=[(0,.32),(.26,.32),(.31,.35),(.418,.35),(.424,.344),(.424,.30),(.395,.30),(.395,.275),(.424,.275),(.424,.235),(.395,.235),(.395,.21),(.424,.21),(.424,.17),(.395,.17),(.395,.14),(.424,.14),(.424,-.16),(.40,-.16),(.40,.1),(0,.1)]
        o=lathe('Piston%d'%k,p,PIS); o.location.x=x; PS.append(o); lathe('Bulon',[(0,-.36),(.1,-.36),(.1,.36),(0,.36)],GO,'x',par=o)
        e=link(bpy.data.objects.new('Biela%d'%k,None)); e.location.x=x; BI.append(e)
        for r0,r1,z in((.185,.28,0),(.1,.17,LR)):
            q=lathe('Ojo',[(r0,-.13),(r1,-.13),(r1,.13),(r0,.13),(r0,-.13)],ST,'x',par=e); q.location.z=z
        box('Alma',(-.045,-.12,.2),(.045,.12,LR-.12),ST,e); 
        for s in(-1,1): box('Ala',(-.1,s*.13-.028,.22),(.1,s*.13+.028,LR-.13),ST,e)
        # camisa abierta por delante + aro superior
        o=lathe('Camisa',[(.435,-1.5),(.435,0),(.50,0),(.50,-1.5),(.435,-1.5)],TI2,'z',96,math.radians(5),math.radians(175)); o.location.x=x
        o=lathe('Aro',[(.435,-.05),(.435,.03),(.515,.03),(.515,-.05),(.435,-.05)],GO,'z'); o.location.x=x
        # colector al rojo
        cu=bpy.data.curves.new('Tubo','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.17; cu.bevel_resolution=8; cu.resolution_u=24; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(2)
        for bp,co in zip(sp.bezier_points,((x,.5,-.30),(x*.96,1.25,-.62),(x*.45,1.75,-2.1))): bp.co=co; bp.handle_left_type=bp.handle_right_type='AUTO'
        cu.materials.append(HOT); link(bpy.data.objects.new('Tubo',cu))
        lathe('Brida',[(.17,-.04),(.27,-.04),(.27,.04),(.17,.04)],DK,'z',par=None).matrix_world=Matrix.Translation((x,.56,-.32))@Matrix.Rotation(math.radians(90),4,'X')
    box('Bloque',(-2.3,.50,-1.6),(2.3,.62,-.02),DK,bev=.03); box('Bancada',(-2.4,.35,-3.35),(2.4,.75,-2.75),DK,bev=.05)
    for x in xs: box('Cojinete',(x-.1,-.06,-3.1),(x+.1,.6,-2.45),DK,bev=.03)
    f=floor(); f.location.z=-3.4; f.scale=(.3,.3,1); setv(f.data.materials[0],Roughness=.24,Base_Color=(.006,.007,.009,1))
    # gota protagonista y compañeras
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=.062); D=bpy.context.object; D.name='Gota'; D.data.materials.append(W); bpy.ops.object.shade_smooth()
    C=[]
    for i in range(46):
        a=random.uniform(0,6.283); r=random.uniform(.62,2.6); o=bpy.data.objects.new('g',D.data); link(o); s=random.uniform(.10,.42); o.scale=(s,s,s); C.append((o,r*math.cos(a),r*math.sin(a),random.uniform(-1.5,3.4)))
    # corona del impacto: lámina con ondulaciones + salpicaduras
    crown=bpy.data.meshes.new('Corona'); nu,nv=240,22; crown.from_pydata([(0,0,0)]*(nu*nv),[],[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)]); crown.materials.append(W); crown.polygons.foreach_set('use_smooth',[True]*len(crown.polygons)); CO=link(bpy.data.objects.new('Corona',crown)); so=CO.modifiers.new('s','SOLIDIFY'); so.thickness=.012; so.offset=0
    TI_=[]; 
    for i in range(26): TI_.append((2*math.pi*(i+random.uniform(-.28,.28))/26,random.uniform(.55,1.15),random.uniform(.05,.085)))
    def cshape(g):
        out=[]; R=.05+.30*g; H=.02+.30*g
        for j in range(nv):
            u=j/(nv-1)
            for i in range(nu):
                a=2*math.pi*i/nu; tip=sum(h*math.exp(-((a-b+math.pi)%(2*math.pi)-math.pi)**2/(2*w*w)) for b,h,w in TI_)
                rr=R*(.55+.45*u**.8+.16*u*u)*(1+.018*math.sin(a*9+4*u)*u); zz=H*(u**1.5)*(.62+.62*tip*u*u); rr*=1+.12*tip*u**3; out+=[rr*math.cos(a),rr*math.sin(a),zz]
        return out
    keys=[0,.25,.5,.75,1.]; kb0=CO.shape_key_add(name='b')
    for g in keys:
        kb=CO.shape_key_add(name=str(g)); kb.data.foreach_set('co',cshape(g))
    KB=CO.data.shape_keys.key_blocks; SP=[]
    for i in range(330):
        b,h,_=random.choice(TI_); a=b+random.gauss(0,.05) if i<210 else random.uniform(0,6.283); sp=random.uniform(.75,1.9); el=random.uniform(.55,1.25); o=bpy.data.objects.new('s',D.data); link(o); s=.05+.26*random.random()**3; SP.append((o,a,sp,el,s))
    def hide(o,h,f): o.hide_render=h; o.keyframe_insert('hide_render',frame=f)
    fi=int(TI*FPS)
    for o in [CO]+[s[0] for s in SP]: hide(o,True,0); hide(o,False,fi)
    hide(D,False,0); hide(D,True,fi+1)
    # luces
    k=area('tira1',(-3.2,-3.6,3.2),(0,0,0),(.5,5),(.80,.90,1),420); aim(k,(0,0,-1)); k=area('tira2',(3.8,-2.2,1.5),(0,0,0),(.4,5),(.55,.75,1),300); aim(k,(0,0,-1)); k=area('cenital',(0,1,6.5),(0,0,0),(5,.7),(.9,.95,1),110); k=area('contra',(0,4.5,1.5),(0,0,0),(6,1.2),(1,.42,.14),420); aim(k,(0,0,-.6))
    bk=[area('gotaL',(0,0,0),(0,0,0),(.12,1.3),(.7,.86,1),0,True),area('gotaR',(0,0,0),(0,0,0),(.12,1.3),(1,.55,.25),0,True)]
    for l in bk: l.visible_camera=False
    c=cam(30); c.rotation_mode='QUATERNION'; c.data.clip_start=.02; c.data.dof.use_dof=True; pq=None; X0=XC[HIT]
    for fr in range(N+2):
        t=fr/FPS; a=th(t); CK.rotation_euler=(-a,0,0); CK.keyframe_insert('rotation_euler',index=0,frame=fr)
        for q,(p,b,x,ph) in enumerate(zip(PS,BI,XC,PH)):
            an=a+ph if q!=99 else a; zz=pin(an-PH[HIT]); y=R0*math.sin(an-PH[HIT]); zj=ZC+R0*math.cos(an-PH[HIT]); p.location.z=zz; b.location=(x,y,zj); b.rotation_euler=(math.atan2(y,zz-zj),0,0)
            p.keyframe_insert('location',index=2,frame=fr); b.keyframe_insert('location',frame=fr); b.keyframe_insert('rotation_euler',index=0,frame=fr)
        z=zdrop(t); w=.07*math.sin(2*math.pi*tau(t)*24); D.location=(X0,0,z); D.scale=(1+w,1+w,1-2*w); D.keyframe_insert('location',frame=fr); D.keyframe_insert('scale',frame=fr)
        for o,dx,dy,dz in C: o.location=(X0+dx,dy,z+dz*(.35+.65*min(1,tau(t)/TF))+.0); o.keyframe_insert('location',index=-1,frame=fr)
        zc_=pin(th(t))+.32; dt=max(0,tau(t)-TF); g=min(1,(dt/_dt)**.62) if dt>0 else 0
        CO.location=(X0,0,zc_); CO.keyframe_insert('location',frame=fr)
        if fr>=fi-1:
            for i,gk in enumerate(keys): KB[i+1].value=max(0,1-abs(g-gk)/.25); KB[i+1].keyframe_insert('value',frame=fr)
            for o,aa,sp,el,s in SP:
                r=.05+.40*sp*g*math.cos(el); o.location=(X0+r*math.cos(aa),r*math.sin(aa),zc_+.03+.62*sp*g*math.sin(el)); q=s*min(1,g*4); o.scale=(q,q,q*1.12); o.keyframe_insert('location',frame=fr); o.keyframe_insert('scale',frame=fr)
        u=t/TI; an=math.radians(-62+58*ss(u)+ (18*(t-TI)/(END-TI) if t>TI else 0)); e=math.radians(74-52*ss((t-10.2)/4.0)+ (6*ss((t-TI)/3) if t>TI else 0)); d=.62+.55*ss((t-1)/6)-.10*ss((t-9)/4)+.95*ss((t-13.2)/2.2)
        tz=z if t<TI else zc_+.10*ss((t-TI)/1.5); T=Vector((X0,0,tz)); of=Vector((math.sin(an)*math.cos(e),-math.cos(an)*math.cos(e),math.sin(e))); c.location=T+of*d; lk=T-Vector((0,0,.13*(1-ss((t-13)/2)))); aim(c,lk); q=c.rotation_quaternion.copy()
        if pq and q.dot(pq)<0: q=-q; c.rotation_quaternion=q
        pq=q; c.keyframe_insert('location',frame=fr); c.keyframe_insert('rotation_quaternion',frame=fr); c.data.dof.focus_distance=d; c.data.dof.keyframe_insert('focus_distance',frame=fr); c.data.dof.aperture_fstop=5.5+9*ss((t-6)/8); c.data.dof.keyframe_insert('aperture_fstop',frame=fr)
        sd=Vector((math.cos(an),math.sin(an),0))
        for l,s in zip(bk,(-1,1)): l.location=T+sd*s*1.0-of*.7+Vector((0,0,.2)); aim(l,T); l.keyframe_insert('location',frame=fr); l.keyframe_insert('rotation_quaternion',frame=fr); l.data.energy=9; 
    return [67,[]]
_dt=tau(END)-TF
if __name__=='__main__': print('dt tras impacto ms',_dt*1000,'grados',math.degrees(WR*_dt),'vueltas',150*TF,'ZH',ZH,'z0',zdrop(0))
