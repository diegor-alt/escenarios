from lib import *
FPS=24; END=23.0; TB=9.6; N=int(END*FPS)
def sst(a,b,x): x=max(0,min(1,(x-a)/(b-a))); return x*x*(3-2*x)
def lin(p,t):
    if t<=p[0][0]: return p[0][1]
    for (a,u),(b,v) in zip(p,p[1:]):
        if t<=b: return u+(v-u)*(t-a)/(b-a)
    return p[-1][1]
def link(o): bpy.context.collection.objects.link(o)
def boxes(name,B,mat,par=None):
    v=[];f=[]
    for (x,y,z),(a,b,c) in B:
        n=len(v); v+=[(x+i*a/2,y+j*b/2,z+k*c/2) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
        f+=[tuple(n+i for i in q) for q in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    m=bpy.data.meshes.new(name); m.from_pydata(v,[],f); m.materials.append(mat); o=bpy.data.objects.new(name,m); link(o); o.parent=par; return o
def linear(o):
    a=o.animation_data.action if o.animation_data else None
def build():
    random.seed(3); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR' if hasattr(bpy.context.preferences.edit,'keyframe_new_interpolation_type') else 'LINEAR'
    root=load('Carmine'); O=bpy.data.objects
    for n_,c_ in(('Paint 1 Carmine',(1,.20,.004,1)),('Interior 3 Carmine',(.9,.16,.01,1))): setv(bpy.data.materials[n_],Base_Color=c_)
    setv(bpy.data.materials['Paint 1 Carmine'],Coat_Weight=1.,Coat_Roughness=.03,Thin_Film_Thickness=0.); camaleon(bpy.data.materials['Paint 1 Carmine'],(1,.20,.004),(1,.045,.03),(.42,.01,.55),0)
    rig=O.new('Rig',None); link(rig)
    W=[O[n] for n in('WheelFrontL','WheelFrontR','WheelRearL','WheelRearR')]
    for w in W: w.rotation_mode='XYZ'
    W[0].rotation_euler=W[2].rotation_euler; W[1].rotation_euler=W[3].rotation_euler; bpy.context.view_layer.update()
    for o in list(O):
        if 'BrakePad' in o.name: mw=o.matrix_world.copy(); o.parent=root; o.matrix_world=mw
    root.parent=rig; r0=[tuple(w.rotation_euler) for w in W]
    vel=[(0,1.5),(4,1.9),(8,3.0),(TB,4.4),(TB+.3,5.5),(14,5.5),(END,6)]; y=0; ang=0; Y=[]
    for f in range(N+2):
        t=f/FPS; Y.append(y); rig.location=(.0,y,0); rig.keyframe_insert('location',index=1,frame=f)
        for w,r in zip(W,r0): w.rotation_euler=(r[0]+ang,r[1],r[2]); w.keyframe_insert('rotation_euler',index=0,frame=f)
        y-=lin(vel,t); ang+=1.15 if t<TB else 1.15-.9*sst(TB,TB+4,t)
    YB=Y[int(TB*FPS)]; world((.0006,.001,.0022),1)
    # túnel
    B=[];C=[]; yy=14
    while yy>YB+4:
        s=random.random(); B+=[((-3.1,yy,5.02),(2.4,.22,.05)),((3.1,yy,5.02),(2.4,.22,.05))]
        if s<.85: B+=[((-6.35,yy+.0,2.6),(.05,.16,2.3)),((6.35,yy,2.6),(.05,.16,2.3))]
        yy-=random.uniform(6.2,8.6)
    boxes('Arcos',B,emis('Arco',(.55,.78,1),34))
    boxes('Linea',[((-6.42,(YB+20)/2,.55),(.04,20-YB,.07)),((6.42,(YB+20)/2,.55),(.04,20-YB,.07))],emis('Linea',(1,.26,.06),9))
    boxes('Marcas',[((x,k,.004),(.14,3,.004)) for x in(-1.95,1.95) for k in range(14,int(YB)+3,-9)],emis('Marca',(.9,.95,1),.35))
    v=[];F=[];pr=[(-6.5,0),(-6.5,4.2),(-5.2,5.1),(5.2,5.1),(6.5,4.2),(6.5,0)]
    for q in(24,YB): v+=[(a,q,b) for a,b in pr]
    F=[(i,i+1,i+7,i+6) for i in range(5)]; m=bpy.data.meshes.new('Tunel'); m.from_pydata(v,[],F); mt=bpy.data.materials.new('Tunel'); mt.use_nodes=True; setv(mt,Base_Color=(.035,.038,.046,1),Roughness=.34); nt=mt.node_tree; ND=nt.nodes.new; b=nt.nodes['Principled BSDF']; tc=ND('ShaderNodeTexCoord'); sx=ND('ShaderNodeSeparateXYZ'); ad=ND('ShaderNodeMath'); cx=ND('ShaderNodeCombineXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0]); nt.links.new(sx.outputs[0],ad.inputs[0]); nt.links.new(sx.outputs[2],ad.inputs[1]); nt.links.new(sx.outputs[1],cx.inputs[0]); nt.links.new(ad.outputs[0],cx.inputs[1])
    br=ND('ShaderNodeTexBrick'); br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=2.4; br.inputs['Row Height'].default_value=1.05; br.inputs['Mortar Size'].default_value=.022; br.inputs['Mortar Smooth'].default_value=.3; nt.links.new(cx.outputs[0],br.inputs['Vector'])
    ns=ND('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=.9; ns.inputs['Detail'].default_value=7; nt.links.new(tc.outputs['Object'],ns.inputs['Vector']); mr=ND('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.65; mr.inputs[3].default_value=.10; mr.inputs[4].default_value=.42; nt.links.new(ns.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs['Roughness'])
    bp=ND('ShaderNodeBump'); bp.invert=True; bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.05; nt.links.new(br.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal']); m.materials.append(mt); link(O.new('Tunel',m))
    f=floor(); f.scale=(13/400,(24-YB)/400,1); f.location=(0,(24+YB)/2,0); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    for n_ in('Arcos','Linea','Marcas','Tunel','Suelo'):
        for h,t in((False,0),(True,TB+.9)): O[n_].hide_render=h; O[n_].keyframe_insert('hide_render',frame=int(t*FPS))
    # espacio: Tierra bajo el coche
    bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=128,radius=900,location=(0,-300,-960)); E=bpy.context.object; E.parent=rig; bpy.ops.object.shade_smooth()
    m=bpy.data.materials.new('Tierra'); m.use_nodes=True; nt=m.node_tree; L=nt.links.new; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord')
    def noise(s,d,dist=0):
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=s; n.inputs['Detail'].default_value=d; n.inputs['Distortion'].default_value=dist; L(tc.outputs['Object'],n.inputs['Vector']); return n
    def ramp(src,p):
        r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position,e[0].color=p[0]; e[1].position,e[1].color=p[1]; L(src,r.inputs[0]); return r
    land=ramp(noise(.0075,10).outputs[0],[(.56,(.004,.032,.12,1)),(.60,(.045,.07,.028,1))]); cl=ramp(noise(.034,14,.7).outputs[0],[(.49,(0,0,0,1)),(.66,(1,1,1,1))])
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; L(cl.outputs[0],mx.inputs[0]); L(land.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.8,.85,.9,1); L(mx.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.55
    lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.22; rr=ramp(lw.outputs['Facing'],[(.35,(0,0,0,1)),(1,(.16,.42,1,1))]); L(rr.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.4; E.data.materials.append(m)
    for fr in range(int(TB*FPS),N+2,2): E.rotation_euler=(.0009*(fr-TB*FPS),0,0); E.keyframe_insert('rotation_euler',frame=fr)
    E.hide_render=True; E.keyframe_insert('hide_render',frame=0); E.keyframe_insert('hide_render',frame=int((TB-1.6)*FPS)-1); E.hide_render=False; E.keyframe_insert('hide_render',frame=int((TB-1.6)*FPS))
    # estrellas que se convierten en estelas
    SB=[]
    for i in range(1500):
        a=random.uniform(0,6.283); R=9+55*random.random()**1.7; z=R*math.sin(a)+.8; x=R*math.cos(a)
        if z<-7: z=-z
        SB.append(((x,random.uniform(-900,500)/60,z),(.012+.0011*R,1.,.012+.0011*R)))
    mats=[emis('E1',(.75,.88,1),1),emis('E2',(.35,.6,1),1),emis('E3',(1,.7,.45),1)]; S=[]
    for k in range(3):
        o=boxes('Estelas%d'%k,[(p,(a,b*random.uniform(.004,.02),c)) for p,(a,b,c) in SB[k::3]],mats[k],rig); S.append(o)
    for fr in range(0,N+2):
        t=fr/FPS; k=sst(13.6,19.6,t); on=sst(TB+.0,TB+.8,t)
        for o in S:
            o.scale=(1-.45*k,60,1-.45*k); o.location=(0,lin([(TB,-60),(13.6,-30),(16,40),(19,210),(END,560)],t),.4*k); o.keyframe_insert('location',frame=fr)
            if fr%4==0: o.keyframe_insert('scale',frame=fr)
    # segunda capa: estelas largas de velocidad luz
    LB=[]
    for i in range(520):
        a=random.uniform(0,6.283); R=4.4+20*random.random()**1.4; LB.append(((R*math.cos(a),random.uniform(-420,60),R*math.sin(a)+.7),(.012+.0011*R,random.uniform(12,70),.012+.0011*R)))
    ml=emis('Luz',(.62,.82,1),0); lo=boxes('Luz',LB,ml,rig)
    for fr in range(0,N+2): t=fr/FPS; lo.location=(0,lin([(14,0),(17,30),(20,190),(END,480)],t),0); lo.keyframe_insert('location',frame=fr)
    def kv(sock,p):
        for t,v in p: sock.default_value=v; sock.keyframe_insert('default_value',frame=t*FPS)
    kv(ml.node_tree.nodes['Emission' if 'Emission' in ml.node_tree.nodes else ml.node_tree.nodes[0].name].inputs[1],[(0,2),(13.8,2),(16.5,6),(19.5,26),(20.6,70)])
    for m_,s_ in zip(mats,(9,8,7)): kv([n for n in m_.node_tree.nodes if n.type=='EMISSION'][0].inputs[1],[(0,0),(TB-1.2,0),(TB-.2,s_),(14,s_),(19,s_*2.2)])
    for o,a in [(lo,13.8)]+[(x,TB-1.2) for x in S]:
        for h,fr in((True,0),(False,int(a*FPS))): o.hide_render=h; o.keyframe_insert('hide_render',frame=fr)
    su=bpy.data.lights.new('Sol','SUN'); su.color=(1,.95,.88); su.angle=.01; so=O.new('Sol',su); link(so); so.rotation_euler=(math.radians(35),math.radians(52),0)
    for t,v in((0,0),(TB-.9,0),(TB,4.),(15,3.5),(18,.6),(END,.3)): su.energy=v; su.keyframe_insert('energy',frame=t*FPS)
    # luces del coche (viajan con él)
    def al(*a): o=area(*a); o.parent=rig; return o
    sol=al('sol',(9,3,6),(0,0,0),(3,9),(1,.93,.84),0); aim(sol,(0,0,.5)); az=al('azul',(-6,-1,1.2),(0,math.radians(-85),0),(1,9),(.3,.55,1),0); ab=al('tierra',(0,0,-5),(math.radians(180),0,0),(9,12),(.35,.6,1),0); top=al('techo',(0,0,4.4),(0,0,0),(.8,6),(.8,.9,1),0)
    for l,p in((sol,[(0,0),(TB-.1,0),(TB+.5,500),(15,420),(18,300),(20,500)]),(az,[(0,30),(TB,60),(TB+.5,260),(17,500),(20,600)]),(ab,[(0,0),(TB,0),(TB+.6,420),(15,360),(18,150)]),(top,[(0,45),(TB,45),(TB+.5,0),(16,0),(20,420)])):
        for t,v in p: l.data.energy=v; l.data.keyframe_insert('energy',frame=t*FPS)
    m=bpy.data.materials['Headlight']; mat_in(m,'Emission Strength').default_value=22; m=bpy.data.materials['Brakelight']; mat_in(m,'Emission Strength').default_value=9
    for x in(-.62,.62):
        l=bpy.data.lights.new('faro','SPOT'); l.energy=1500; l.spot_size=math.radians(58); l.spot_blend=.8; l.shadow_soft_size=.05; l.color=(.86,.93,1); o=O.new('faro',l); o.location=(x,-2.45,.62); o.rotation_euler=(math.radians(83),0,0); o.parent=rig; link(o)
    # cono de vapor de la barrera del sonido
    v=[];F=[];n=96;rg=28
    for j in range(rg):
        u=j/(rg-1)
        for i in range(n): a=i/n*6.28318; R=1.3+2.6*u**.62; v.append((R*math.cos(a),-1.5+3.4*u,.62+R*.92*math.sin(a)))
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(rg-1) for i in range(n)]; me=bpy.data.meshes.new('Cono'); me.from_pydata(v,[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); co=O.new('Cono',me); link(co); co.parent=rig
    m=bpy.data.materials.new('Cono'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); ND=nt.nodes.new; L=nt.links.new; tc=ND('ShaderNodeTexCoord'); mp=ND('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.5,.16,1.5); no=ND('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.7; no.inputs['Detail'].default_value=4; L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],no.inputs['Vector'])
    sx=ND('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); mr=ND('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=1.9; mr.inputs[2].default_value=-.6; L(sx.outputs[1],mr.inputs[0]); r=ND('ShaderNodeMapRange'); r.inputs[1].default_value=.34; r.inputs[2].default_value=.95; L(no.outputs[0],r.inputs[0])
    mu=ND('ShaderNodeMath'); mu.operation='MULTIPLY'; L(mr.outputs[0],mu.inputs[0]); L(r.outputs[0],mu.inputs[1]); al2=ND('ShaderNodeMath'); al2.operation='MULTIPLY'; m2=ND('ShaderNodeMapRange'); m2.interpolation_type='SMOOTHSTEP'; m2.inputs[1].default_value=-1.5; m2.inputs[2].default_value=.5; L(sx.outputs[1],m2.inputs[0]); m3=ND('ShaderNodeMath'); m3.operation='MULTIPLY'; L(mu.outputs[0],m3.inputs[0]); L(m2.outputs[0],m3.inputs[1]); L(m3.outputs[0],al2.inputs[0]); em=ND('ShaderNodeEmission'); em.inputs[0].default_value=(.75,.87,1,1); em.inputs[1].default_value=5; tr=ND('ShaderNodeBsdfTransparent'); mxs=ND('ShaderNodeMixShader'); ou=ND('ShaderNodeOutputMaterial'); L(al2.outputs[0],mxs.inputs[0]); L(tr.outputs[0],mxs.inputs[1]); L(em.outputs[0],mxs.inputs[2]); L(mxs.outputs[0],ou.inputs[0]); co.data.materials.append(m)
    kv(al2.inputs[1],[(0,0),(7.75,0),(7.95,.62),(8.5,.30),(9.1,0)])
    for t,s in((7.75,.55),(8.1,1),(9.1,1.7)): co.scale=(s,s,s); co.keyframe_insert('scale',frame=t*FPS)
    for t,h in((0,True),(7.7,False),(9.15,True)): co.hide_render=h; co.keyframe_insert('hide_render',frame=int(t*FPS))
    # cámara: un solo plano
    c=cam(28); c.parent=rig
    K=[(0,(-1.15,-4.7,.34),(.12,-.6,.80),25),(2.6,(-3.5,-4.5,.50),(.1,-.85,.78),22),(5.2,(-4.9,.4,.60),(0,-.2,.80),21),(7.4,(-2.6,5.7,1.35),(0,-1.2,.85),24),(TB,(-.5,6.3,1.7),(0,-2.5,1.0),22),(11.6,(4.4,4.6,3.6),(.1,-.5,-.1),20),(14.2,(4.7,-4.6,2.7),(0,-.1,.1),21),(16.6,(1.8,-6.0,.8),(0,-.1,.7),27),(17.6,(-4.1,-5.0,1.3),(0,0,.65),25),(19.0,(-2.6,5.9,1.8),(0,-1.5,.85),22),(21.0,(0,5.6,1.25),(0,-3,.85),17),(END,(0,7.2,1.2),(0,-4,.85),13)]
    def cr(i,u,g):
        P=[g(K[max(0,min(len(K)-1,j))]) for j in(i-1,i,i+1,i+2)]; T=[K[max(0,min(len(K)-1,j))][0] for j in(i-1,i,i+1,i+2)]; h=T[2]-T[1]; m1=(P[2]-P[0])/max(1e-6,T[2]-T[0])*h; m2=(P[3]-P[1])/max(1e-6,T[3]-T[1])*h
        return P[1]*(2*u**3-3*u*u+1)+m1*(u**3-2*u*u+u)+P[2]*(3*u*u-2*u**3)+m2*(u**3-u*u)
    for fr in range(N+2):
        t=min(fr/FPS,END-1e-4); i=max(j for j in range(len(K)-1) if K[j][0]<=t); u=(t-K[i][0])/(K[i+1][0]-K[i][0])
        p=cr(i,u,lambda k:Vector(k[1])); ta=cr(i,u,lambda k:Vector(k[2])); fl=cr(i,u,lambda k:Vector((k[3],0,0))).x
        sh=.012+.05*math.exp(-abs(t-8.0)*2.2)*(t>7.75)+.05*math.exp(-abs(t-TB)*2)*(t>TB)+.035*sst(15,20,t)
        p+=Vector((math.sin(t*31)+math.sin(t*47.3),math.sin(t*37+1),math.sin(t*41+2)+math.sin(t*29.1)))*sh*.4
        c.location=p; q=(ta-p).to_track_quat('-Z','Y'); c.rotation_mode='QUATERNION'; q=q@Quaternion((0,0,1),.10*math.sin(t*.55)); 
        if fr and q.dot(pq)<0: q=-q
        pq=q.copy(); c.rotation_quaternion=q; c.data.lens=fl; c.keyframe_insert('location',frame=fr); c.keyframe_insert('rotation_quaternion',frame=fr); c.data.keyframe_insert('lens',frame=fr)
    c.data.clip_end=6000
    for m_ in bpy.data.materials:
        if m_.name in('Linea','Marca','E1','E2','E3','Luz','Dashboard','Signallight') : m_.cycles.emission_sampling='NONE'
    return None
