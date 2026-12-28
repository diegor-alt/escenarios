# escenas 3D de Gymshark y del viaje: epico.py <roca|gym|barra|logo|japon> ini fin [ancho] [muestras] [paso] → seq/<escena>/NNN.webp (48 fotogramas, 9:16)
import bpy,sys,math,os,time,cv2,re,random,bmesh
import numpy as np
from mathutils import Vector,noise
a=sys.argv[1:]; ES=a[0]; i0,i1=int(a[1]),int(a[2]); PX=int(a[3]) if len(a)>3 else 720; SP=int(a[4]) if len(a)>4 else 20; PA=int(a[5]) if len(a)>5 else 1
random.seed(4); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=SP; S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.cycles.sample_clamp_indirect=5; S.cycles.caustics_reflective=False
S.render.resolution_x=PX; S.render.resolution_y=int(PX*16/9); S.render.image_settings.color_mode='RGBA'; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; S.render.film_transparent=ES in('roca','logo')
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; BG=W.node_tree.nodes['Background']; BG.inputs[0].default_value=(.006,.007,.010,1)
def mat(c,r=.5,met=0,em=0,ruido=0,esc=6,var=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=met
    if em: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em
    if ruido or var:
        g=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=esc; n.inputs['Detail'].default_value=9; L.new(g.outputs['Object'],n.inputs['Vector'])
        if ruido: q=N.new('ShaderNodeBump'); q.inputs['Strength'].default_value=ruido; q.inputs['Distance'].default_value=.08; L.new(n.outputs[0],q.inputs['Height']); L.new(q.outputs[0],b.inputs['Normal'])
        if var: k=N.new('ShaderNodeMapRange'); k.inputs[3].default_value=max(.02,r-var); k.inputs[4].default_value=min(1,r+var); k.inputs[1].default_value=.35; k.inputs[2].default_value=.65; L.new(n.outputs[0],k.inputs[0]); L.new(k.outputs[0],b.inputs['Roughness'])
    return m
def luz(loc,al,sx,sy,e,c=(1,1,1)):
    L=bpy.data.lights.new('l','AREA'); L.shape='RECTANGLE'; L.size=sx; L.size_y=sy; L.energy=e; L.color=c; o=bpy.data.objects.new('l',L); o.location=loc; S.collection.objects.link(o); o.rotation_euler=(Vector(al)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def ob(o,m,suave=1):
    if m: o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=bool(suave)
    return o
def caja(x,y,z,sx,sy,sz,m,bv=.0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(scale=True,location=False,rotation=False)
    if bv: q=o.modifiers.new('b','BEVEL'); q.width=bv; q.segments=3
    return ob(o,m,0)
def cil(p,q,r,m,v=48,bv=0):
    p,q=Vector(p),Vector(q); bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=(q-p).length,location=(p+q)/2); o=bpy.context.object; o.rotation_euler=(q-p).to_track_quat('Z','Y').to_euler()
    if bv: z=o.modifiers.new('b','BEVEL'); z.width=bv; z.segments=4; z.limit_method='ANGLE'
    o.data.materials.append(m)
    for f in o.data.polygons: f.use_smooth=len(f.vertices)==4
    return o
def camara(loc,al,lente=50,fs=0,foco=None):
    cd=bpy.data.cameras.new('c'); cd.lens=lente; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; o=bpy.data.objects.new('c',cd); S.collection.objects.link(o); S.camera=o
    if fs: cd.dof.use_dof=True; cd.dof.aperture_fstop=fs; cd.dof.focus_distance=foco
    mira(o,loc,al); return o
def mira(o,loc,al): o.location=loc; o.rotation_euler=(Vector(al)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def marca(esc,gr,m,bev=.0):   # logo de la marca en curvas (31×24 → centrado)
    import json; P=json.load(open('/home/user/motion/v15/marca.json'))   # trazado del logo; no va en el repositorio
    c=bpy.data.curves.new('g','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=gr; c.bevel_depth=bev; c.bevel_resolution=3
    for (s,) in P:
        Q=[];
        for k,v in re.findall(r'([MLC])([^MLC]*)',s):
            v=[float(x) for x in re.findall(r'-?[\d.]+',v)]; v=list(zip(v[::2],v[1::2]))
            if k!='C': Q.append(v[0])
            else:
                p0=Q[-1]
                for j in range(1,7): u=j/6; Q.append(tuple((1-u)**3*p0[d]+3*(1-u)**2*u*v[0][d]+3*(1-u)*u*u*v[1][d]+u**3*v[2][d] for d in(0,1)))
        R=[Q[0]]
        for q in Q[1:]:
            if math.dist(q,R[-1])>.04: R.append(q)
        if math.dist(R[0],R[-1])<.04: R.pop()
        z=c.splines.new('POLY'); z.points.add(len(R)-1); z.use_cyclic_u=True
        for i,(x,y) in enumerate(R): z.points[i].co=((x-15.2)*esc,-(y-11.6)*esc,0,1)
    c.materials.append(m); o=bpy.data.objects.new('g',c); S.collection.objects.link(o); return o
N=48; PASO=lambda i:None
sm=lambda x:(lambda u:u*u*(3-2*u))(max(0,min(1,x)))
if ES=='roca':
    S.view_settings.exposure=.2; PEND=math.tan(math.radians(25)); h=lambda x,y:x*PEND+.55*noise.noise(Vector((x*.35,y*.35,1)))+.20*noise.noise(Vector((x*1.3,y*1.3,4)))+.06*noise.noise(Vector((x*4,y*4,7)))-abs(y)**1.5*.10-max(0,abs(y)-3.5)**2*.22
    n1,n2=280,170; V=[]; 
    for j in range(n2):
        for i in range(n1): x=-16+32*i/(n1-1); y=-9.5+15.5*j/(n2-1); V.append((x,y,h(x,y)*(1 if abs(y)>1.6 else 1)))
    F=[(j*n1+i,j*n1+i+1,(j+1)*n1+i+1,(j+1)*n1+i) for j in range(n2-1) for i in range(n1-1)]; me=bpy.data.meshes.new('t'); me.from_pydata(V,[],F); o=bpy.data.objects.new('t',me); S.collection.objects.link(o); ob(o,mat((.035,.032,.032),.85,0,0,.6,7))
    for k in range(150):   # piedras sueltas
        x,y=random.uniform(-9,9),random.uniform(-3,2); r=.03+.16*random.random()**3; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=(x,y,h(x,y)+r*.3)); q=bpy.context.object; [setattr(v,'co',v.co*(1+.35*noise.noise(v.co*9/r*.1+Vector((k,0,0))))) for v in q.data.vertices]; ob(q,o.data.materials[0],0)
    RR=1.75; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=RR); RO=bpy.context.object
    for v in RO.data.vertices:
        p=v.co.copy(); u=p.normalized(); d=.22*noise.noise(u*1.3)+.12*noise.noise(u*2.9+Vector((3,1,2)))+.05*noise.noise(u*7); c=noise.cell(u*2.2+Vector((5,2,8)))*.10; v.co=u*RR*(1+d+c*.35)
    m=RO.modifiers.new('s','SMOOTH'); m.iterations=3; ob(RO,mat((.060,.052,.048),.82,0,0,.9,3.2))
    PIEL=mat((.045,.030,.024),.42); ROPA=mat((.012,.012,.014),.7)
    fig=[]
    def cuerpo(px,f):   # figura que empuja; f 0..1 un paso
        for q in fig: bpy.data.objects.remove(q,do_unlink=True)
        fig.clear(); s=math.sin(f*2*math.pi); c=math.cos(f*2*math.pi); g=lambda x,y:h(px+x,y)
        cad=Vector((px-1.02,0,g(-1.02,0)+.86+.025*abs(s))); pe=Vector((px-.42,0,cad.z+.60)); cu=pe+Vector((.13,0,.11)); hd=cu+Vector((.10,0,.12))
        def pie(k,y):   # k -1 atrás, 1 adelante
            x=-1.42+.40*k*1.0; al=max(0,math.sin((f+(.5 if y<0 else 0))*2*math.pi))*.16; return Vector((px+x,y,g(x,y)+.07+al))
        P=[];E=[];R=[]
        def ad(p,r,e=None): P.append(p);R.append(r); (E.append((e,len(P)-1)) if e is not None else None); return len(P)-1
        i_=ad(cad,(.17,.13)); b=ad(cad.lerp(pe,.5),(.155,.12),i_); t=ad(pe,(.215,.15),b); n_=ad(cu,(.075,.075),t)
        for y in(-1,1):
            ho=ad(pe+Vector((.02,.20*y,.02)),(.092,.092),t); ma=Vector((px+.24,.30*y,pe.z+.06+.10*y)); co=(ho and P[ho]).lerp(ma,.5)+Vector((-.03,.10*y,-.13)); k=ad(co,(.062,.062),ho); ad(ma,(.045,.045),k)
        for y in(-1,1):
            k=-c*y; ta=pie(k,.13*y); ca=ad(cad+Vector((0,.11*y,-.04)),(.125,.115),i_); ro=P[ca].lerp(ta,.5)+Vector((.20,.02*y,.06)); r=ad(ro,(.088,.088),ca); t2=ad(ta,(.048,.048),r); ad(ta+Vector((.17,0,-.03)),(.045,.036),t2)
        me=bpy.data.meshes.new('f'); me.from_pydata(P,E,[]); o=bpy.data.objects.new('f',me); S.collection.objects.link(o); bpy.context.view_layer.objects.active=o; md=o.modifiers.new('k','SKIN'); 
        for q,r in zip(me.skin_vertices[0].data if me.skin_vertices else [],R): q.radius=r
        if not me.skin_vertices:
            bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.mesh.customdata_skin_add()
            for q,r in zip(me.skin_vertices[0].data,R): q.radius=r
        me.skin_vertices[0].data[0].use_root=True; md.use_smooth_shade=True; sb=o.modifiers.new('u','SUBSURF'); sb.levels=sb.render_levels=2; me.materials.append(PIEL); fig.append(o)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.115,location=hd,segments=32,ring_count=20); q=bpy.context.object; q.scale=(1.08,.86,1.18); q.rotation_euler=(0,.5,0); ob(q,PIEL); fig.append(q)
    luz((7,9,6),(0,0,1),7,5,5200,(1,.50,.20)); luz((-7,6,7),(0,0,1),3,5,1500,(1,.62,.36)); luz((-3,-9,5),(0,0,.5),7,7,240,(.42,.55,1)); luz((2,8,1),(0,0,1.5),12,2,1300,(1,.42,.16))
    C=camara((0,-13,1.6),(0,0,1.6),38)
    def PASO(i):
        u=i/(N-1); x=-.55+1.1*u; RO.location=(x+1.62,0,h(x+1.62,0)+RR*.93); RO.rotation_euler=(.3,.4+(x*1.0)/RR,.2); cuerpo(x+.12,u*1.5); mira(C,(.5*u-.6,-13.2+2.6*u,.6+.5*u),(1.05+.25*u,0,1.75+.2*u))
def disco(x,R,g,m,cr,y=0,z=0,padre=None,logo=None):
    L=[]; P=[(0,g*.32),(R*.22,g*.5),(R*.30,g*.5),(R*.36,g*.26),(R*.80,g*.26),(R*.86,g*.5),(R*.97,g*.5),(R,g*.40)]; P=P+[(r,-q) for r,q in P[::-1]]; n=110; V=[(q,r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n)) for r,q in P for k in range(n)]; F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(P)-1) for k in range(n)]
    me=bpy.data.meshes.new('d'); me.from_pydata(V,[],F); o=bpy.data.objects.new('d',me); S.collection.objects.link(o); ob(o,m,0); q=o.modifiers.new('b','BEVEL'); q.width=.008; q.segments=2; q.limit_method='ANGLE'; q.angle_limit=.4; [setattr(p,'use_smooth',True) for p in me.polygons]; o.location=(x,y,z); L.append(o)
    L.append(cil((x-g*.56,y,z),(x+g*.56,y,z),R*.13,cr,48,.004))
    if logo:
        s=logo; k=marca(R*.030,.004,BL_,.001); k.rotation_euler=(math.pi/2,0,s*math.pi/2); k.location=(x+s*(g*.26+.006),y,z+R*.56); L.append(k)
        k=marca(R*.030,.004,BL_,.001); k.rotation_euler=(math.pi/2,0,s*math.pi/2); k.location=(x+s*(g*.26+.006),y,z-R*.56); L.append(k)
    if padre:
        for q in L: q.parent=padre
    return L
if ES in('gym','barra'):
    S.view_settings.exposure=.35; NE=mat((.012,.012,.013),.42,0,0,.15,30); CR=mat((.55,.56,.58),.16,1); HI=mat((.035,.036,.040),.38,.9); BL_=mat((.92,.93,.95),.4,0,.25); SU=mat((.020,.020,.022),.20,0,0,.10,3,.16); PAR=mat((.030,.031,.035),.75,0,0,.5,2.2)
    caja(0,8,-.05,16,34,.1,SU); caja(-4.2,8,3,.2,34,6.2,PAR); caja(4.2,8,3,.2,34,6.2,PAR); caja(0,21,3,9,.2,6.2,PAR)
    def barra(p,pr=.225,gg=.075,cg=3):
        cil((-1.10,0,0),(1.10,0,0),.0145,CR,32).parent=p
        for s in(-1,1):
            cil((s*.66,0,0),(s*1.10,0,0),.026,CR,40,.003).parent=p; cil((s*.645,0,0),(s*.66,0,0),.040,CR,40,.003).parent=p
            for k in range(cg): disco(s*(.71+k*(gg+.004)),pr,gg,NE,CR,padre=p,logo=s if k==cg-1 else None)
            cil((s*(.71+cg*(gg+.004)-.03),0,0),(s*(.71+cg*(gg+.004)+.02),0,0),.045,HI,40,.004).parent=p
    B=bpy.data.objects.new('B',None); S.collection.objects.link(B); barra(B)
if ES=='gym':
    for s in(-1,1):   # jaulas y discos a los lados
        for k in range(6):
            y=2.5+k*3.0; x=s*2.9
            for dx in(-.6,.6):
                for dy in(-.6,.6): caja(x+dx,y+dy,1.25,.075,.075,2.5,HI,.006)
            for dy in(-.6,.6): caja(x,y+dy,2.46,1.2,.07,.07,HI,.006)
            for dx in(-.6,.6): caja(x+dx,y,2.46,.07,1.2,.07,HI,.006)
            for z in(.55,1.15,1.75):
                for g in range(2): disco(x-s*(.74+g*.075),.215 if z<1.5 else .17,.07,NE,CR,y-.55,z)
    LU=[]
    for k in range(6):
        y=1.6+k*3.3; e=mat((1,.97,.92),.5,0,1); c1=caja(0,y,4.6,3.4,.10,.05,e); l=luz((0,y,4.5),(0,y,0),3.4,.25,1,(1,.95,.88)); LU.append((e,l))
    pared=marca(.115,.05,mat((1,1,1),.4,0,6),.004); pared.rotation_euler=(math.pi/2,0,0); pared.location=(0,20.7,2.55); lp=luz((0,19.4,2.6),(0,0,1.2),3,2.4,260,(.86,.92,1)); B.location=(0,1.3,.225); C=camara((0,-3,.8),(0,6,1.2),30,2.0,4.4)
    def PASO(i):
        for k,(e,l) in enumerate(LU):
            on=1 if i>=(5-k)*6+3 else 0; ch=.35 if i==(5-k)*6+3 else 1; e.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=16*on*ch; l.data.energy=330*on*ch
        u=i/(N-1); mira(C,(0,-3.4+1.5*u,.52+.10*u),(0,8,1.62-.12*u)); C.data.dof.focus_distance=4.4-1.3*u
if ES=='barra':   # la barra cae: toca el suelo en el fotograma 14
    luz((0,3.4,3.6),(0,.2,.2),4,.5,900,(.86,.92,1)); luz((-3.2,-.6,2.2),(-.7,0,.2),.5,3,420,(1,.72,.45)); luz((3.0,1.4,1.4),(.9,0,.2),.5,2.4,420,(.45,.62,1)); luz((0,-4,3),(0,0,.2),4,2,60); C=camara((1.9,-2.2,.35),(.72,0,.25),42,2.4,2.4)
    def PASO(i):
        T=14; z=.225
        if i<T: z+=1.9*(1-(i/T)**2)
        else: q=(i-T)/11; z+=.15*abs(math.sin(q*math.pi))*math.exp(-q*1.5)
        B.location=(0,0,z); B.rotation_euler=(i*.05 if i<T else T*.05+(i-T)*.012,0,.02*math.sin(i*.9)*math.exp(-max(0,i-T)*.12) if i>=T else 0); u=i/(N-1); k=.03*math.exp(-max(0,i-T)*.35)*math.sin(i*2.6) if i>=T else 0; mira(C,(2.02-.35*u,-2.05+.25*u,.30+k),(.74,0,.30+k*.6))
if ES=='logo':
    S.view_settings.exposure=.45; AC=mat((.56,.57,.60),.24,1); G=marca(.112,.20,AC,.022); G.rotation_euler=(math.pi/2,0,0); G.location=(0,0,1.75); BG.inputs[0].default_value=(.02,.022,.03,1)
    L1=luz((-4,-3.5,4),(0,0,1.7),.5,5,700); luz((3.8,2.6,3.2),(0,0,1.7),.8,5,900,(.45,.60,1)); luz((-3.8,2.6,1.4),(0,0,1.7),.8,4,700,(1,.55,.30)); luz((0,-2,6),(0,0,1.7),5,.6,420); luz((0,-6,-.6),(0,0,1.7),4,.6,70); C=camara((0,-9,1.75),(0,0,1.75),43)
    def PASO(i):
        u=i/(N-1); L1.location=(-5+10*u,-3.6,3.2); L1.rotation_euler=(Vector((0,0,1.75))-L1.location).to_track_quat('-Z','Y').to_euler(); G.rotation_euler=(math.pi/2,0,-.55+.62*sm(u*1.15)); mira(C,(0,-10.4+.7*u,1.75),(0,0,1.75))
if ES=='japon':
    S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.35; T=W.node_tree; L=T.links; n=T.nodes; g=n.new('ShaderNodeTexCoord'); s=n.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Generated'],s.inputs[0]); r=n.new('ShaderNodeValToRGB'); e=r.color_ramp; e.elements[0].position=.0; e.elements[0].color=(.95,.42,.22,1); e.elements[1].position=1; e.elements[1].color=(.035,.05,.19,1)
    for p,c in((.07,(1.0,.46,.30,1)),(.17,(.78,.30,.38,1)),(.36,(.24,.14,.36,1))): q=e.elements.new(p); q.color=c
    L.new(s.outputs[2],r.inputs[0]); L.new(r.outputs[0],BG.inputs[0]); BG.inputs[1].default_value=1.0
    ag=mat((.010,.022,.040),.045,0,0,.045,1.6); bpy.ops.mesh.primitive_plane_add(size=900,location=(0,300,0)); ob(bpy.context.object,ag); ag.node_tree.nodes['Noise Texture'].inputs['Scale'].default_value=1.1; DIS=ag.node_tree.nodes['Noise Texture']
    # monte nevado
    n1=320; V=[]; H=lambda q:62*math.exp(-q/42)*(1/(1+math.exp((q-150)/14)))
    for j in range(n1):
        for i in range(n1):
            x=-190+380*i/(n1-1); y=-190+380*j/(n1-1); d=math.hypot(x,y); an=math.atan2(y,x); z=H(max(d,5.5+1.2*math.sin(an*3))); z*=1+.10*noise.noise(Vector((an*5,d*.012,2)))*min(1,d/22); z+=2.2*noise.fractal(Vector((x*.045,y*.045,3)),1,2,5)*min(1,d/30)*(z/40+.15); V.append((x,y,z-1.2))
    F=[(j*n1+i,j*n1+i+1,(j+1)*n1+i+1,(j+1)*n1+i) for j in range(n1-1) for i in range(n1-1)]; me=bpy.data.meshes.new('m'); me.from_pydata(V,[],F); o=bpy.data.objects.new('m',me); S.collection.objects.link(o); o.location=(0,430,0); m=mat((.05,.05,.10),.9); ob(o,m); N_=m.node_tree.nodes; K=m.node_tree.links; tc=N_.new('ShaderNodeTexCoord'); sp=N_.new('ShaderNodeSeparateXYZ'); K.new(tc.outputs['Object'],sp.inputs[0]); nz=N_.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.10; nz.inputs['Detail'].default_value=9; K.new(tc.outputs['Object'],nz.inputs['Vector']); A=N_.new('ShaderNodeMath'); A.operation='MULTIPLY_ADD'; A.inputs[1].default_value=30; K.new(nz.outputs[0],A.inputs[0]); K.new(sp.outputs[2],A.inputs[2]); mr=N_.new('ShaderNodeMapRange'); mr.inputs[1].default_value=41; mr.inputs[2].default_value=50; K.new(A.outputs[0],mr.inputs[0]); mx=N_.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.055,.050,.115,1); mx.inputs[7].default_value=(.90,.80,.86,1); K.new(mr.outputs[0],mx.inputs[0]); K.new(mx.outputs[2],N_['Principled BSDF'].inputs['Base Color'])
    b=N_['Principled BSDF']; b.inputs['Emission Color'].default_value=(.42,.18,.26,1); b.inputs['Emission Strength'].default_value=.13
    # torii
    RJ=mat((.62,.045,.018),.42,0,0,.12,8); NG=mat((.012,.011,.012),.5)
    for s in(-1,1): cil((s*2.12,0,-.5),(s*1.86,0,5.0),.215,RJ,56); cil((s*2.12,0,-.5),(s*2.085,0,.42),.255,NG,56)
    caja(0,0,3.85,5.1,.24,.36,RJ,.02); caja(0,0,4.42,.42,.16,.78,RJ,.02)
    def viga(z,l,an,al,m,curva):
        q=24; V=[]; 
        for i in range(q+1):
            u=i/q*2-1; x=u*l; zz=z+curva*abs(u)**2.6; V+= [(x,-an,zz-al),(x,an,zz-al),(x*1.03,an*1.12,zz+al),(x*1.03,-an*1.12,zz+al)]
        F=[(4*i+k,4*i+(k+1)%4,4*i+4+(k+1)%4,4*i+4+k) for i in range(q) for k in range(4)]+[(0,1,2,3),(4*q+3,4*q+2,4*q+1,4*q)]; me=bpy.data.meshes.new('v'); me.from_pydata(V,[],F); o=bpy.data.objects.new('v',me); S.collection.objects.link(o); ob(o,m,0)
    viga(5.0,3.15,.22,.20,RJ,.30); viga(5.36,3.40,.30,.16,NG,.36)
    su=bpy.data.lights.new('s','SUN'); su.energy=3.4; su.color=(1,.52,.32); su.angle=.03; o=bpy.data.objects.new('s',su); S.collection.objects.link(o); o.rotation_euler=(math.radians(66),0,math.radians(-52)); luz((-5,-7,4),(0,0,3),4,4,420,(1,.62,.5)); C=camara((0,-15,1.3),(0,0,4),34)
    def PASO(i): u=i/(N-1); DIS.inputs['W' if 'W' in DIS.inputs and DIS.noise_dimensions=='4D' else 'Distortion'].default_value=.0; mira(C,(1.5-1.5*u,-17.5+7.0*u,1.0+.5*u),(0,20,5.6-.5*u)); bpy.data.objects
D=f'/home/user/motion/v15/seq/{ES}'; os.makedirs(D,exist_ok=True); tmp=f'/tmp/claude-0/s/805329790446/scratchpad/v15/ep_{ES}_{i0}.png'; t=time.time()
for i in sorted({*range(i0,i1,PA),i1-1}):
    PASO(i); S.render.filepath=tmp; bpy.ops.render.render(write_still=True); cv2.imwrite(f'{D}/{i:03d}.webp',cv2.imread(tmp,-1),[cv2.IMWRITE_WEBP_QUALITY,93])
print(ES,'ok',i0,i1,round((time.time()-t)/max(1,len(range(i0,i1,PA))),1),'s/f')

if PA>1 and not os.environ.get("SINRELLENO"):
    lee=lambda i:cv2.imread(f'{D}/{i:03d}.webp',-1)
    def prem(m): m=m.astype(np.float32); return np.dstack([m[...,:3]*m[...,3:]/255,m[...,3]])
    he=sorted({*range(i0,i1,PA),i1-1}); dis=cv2.DISOpticalFlow_create(2)
    for a_,b_ in zip(he,he[1:]):
        if b_-a_<2: continue
        A,B=lee(a_),lee(b_); g=lambda m:cv2.cvtColor(m[...,:3],cv2.COLOR_BGR2GRAY); f=dis.calc(g(A),g(B),None); r=dis.calc(g(B),g(A),None); y,x=np.mgrid[0:A.shape[0],0:A.shape[1]].astype(np.float32); k4=A.shape[2]==4; PAa,PB=(prem(A),prem(B)) if k4 else (A.astype(np.float32),B.astype(np.float32))
        for i in range(a_+1,b_):
            u=(i-a_)/(b_-a_); q=cv2.remap(PAa,x-f[...,0]*u,y-f[...,1]*u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*(1-u)+cv2.remap(PB,x-r[...,0]*(1-u),y-r[...,1]*(1-u),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*u
            if k4: q=np.dstack([q[...,:3]*255/np.maximum(q[...,3:],1),q[...,3]])
            cv2.imwrite(f'{D}/{i:03d}.webp',np.clip(q,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,93])
    print(ES,'relleno ok')
