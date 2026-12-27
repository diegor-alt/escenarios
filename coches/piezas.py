from lib import *
ARBOL=False; FPS=24; END=20.0; N=int(END*FPS)
def e3(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def e5(x): x=max(0,min(1,x)); return 1-(1-x)**4
def build():
    random.seed(7); root=load()
    for w in('WheelFrontL','WheelFrontR','WheelRearL','WheelRearR'): bpy.data.objects[w].rotation_mode='XYZ'
    for a,b in(('WheelFrontL','WheelRearL'),('WheelFrontR','WheelRearR')): bpy.data.objects[a].rotation_euler=bpy.data.objects[b].rotation_euler
    bpy.context.view_layer.update()
    P=[o for o in bpy.data.objects if o.type=='MESH']; W={o:o.matrix_world.copy() for o in P}
    for o in P: o.parent=None; o.matrix_world=W[o]
    bpy.context.view_layer.update()
    for o in P: # origen al centro de cada pieza para que gire sobre sí misma
        c=sum((Vector(b) for b in o.bound_box),Vector())/8; o.data=o.data.copy(); o.data.transform(Matrix.Translation(-c)); o.matrix_world=W[o]@Matrix.Translation(c)
    bpy.context.view_layer.update()
    car=bpy.data.objects.new('Coche',None); bpy.context.collection.objects.link(car)
    def rank(n):
        T=[('BodyUnderside',0),('Axles',1),('Engine',2),('InteriorFloor',3),('BrakeDisc',4),('BrakePad',5),('Rim',6),('Mesh_',7),('InteriorPedal',8),('InteriorMid',9),('InteriorPillar',9.5),('InteriorCage',10),('InteriorDash',11),('InteriorSteering',12),('InteriorSeats',13),('BodyPanelsColor2',14),('BodyPillars',15),('InteriorRear',16),('BodyRearPanels',17),('BodyTail',18),('BodyTurn',18.5),('BodyRearwindow',19),('BodyWindowsRear',19.5),('InteriorDoor',20),('BodyDoor',21),('BodyRoof',24),('BodyHoodInt',22),('BodyHoodUnder',22.3),('BodyHood',23),('BodyWindshieldG',25),('BodyWindshield',26),('BodyHeadlights',99)]
        for k,v in sorted(T,key=lambda t:-len(t[0])):
            if k in n: return v
        return 20
    P.sort(key=lambda o:(rank(o.name),o.matrix_world.translation.y)); n=len(P); seatq={}; T0,T1=2.1,12.6; seat=[]
    for i,o in enumerate(P):
        rest=o.matrix_world.copy(); c=rest.translation.copy(); q0=rest.to_quaternion(); sc=rest.to_scale(); r=rank(o.name)
        last=o.name=='BodyHeadlights'
        lay={0:.25}.get(r, .55 if r<4 else .45 if r<8 else 1.25 if r<14 else 1.0 if r<15 else 2.2 if r<20 else 1.6 if r<22 else 2.7 if r<24 else 3.3)
        up=c.z*2.0+lay*1.22+random.uniform(-.2,.4); out=Vector((c.x*1.75+random.uniform(-.22,.22),c.y*1.22+random.uniform(-.2,.2),up))
        if 4<=r<8: out=Vector((c.x*(1.45+.28*(r-4)),c.y*1.25,c.z+.55+.12*(r-4)))
        ax=Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1))).normalized(); am=random.uniform(.12,.42) if r else .04
        u=i/(n-2) if n>2 else 0; ts=T0+(T1-T0)*(1-(1-u)**.86) if not last else 14.75; d=1.1 if not last else 1.0; seat.append(ts+d*.80); seatq[o]=q0
        ph=random.uniform(0,6.28); o.rotation_mode='QUATERNION'; o.parent=car; fl=range(0,int((ts+d)*FPS)+2)
        for f in fl:
            t=f/FPS; k=(t-ts)/d; k=0 if k<0 else 1 if k>1 else k; g=(k**2.2)*(1+.0) if k<1 else 1; g=1-(1-k)**3 if last else k*k*(3-2*k) if k<1 else 1
            fly=out+Vector((.05*math.sin(t*.9+ph),.05*math.cos(t*.7+ph),.07*math.sin(t*1.1+ph)))
            if last:
                h=e3((t-11.2)/2.0); fly=fly.lerp(Vector((0,-2.35,1.36+.04*math.sin(t*2))),h)
            p=fly.lerp(c,g); p+= (Vector((0,0,.55)) if r>=8 and not last else Vector((c.x*.4,0,0)))*math.sin(math.pi*g)*.35
            a=(am+.10*math.sin(t*.8+ph))*(1-g)*(1 if not last else 1-.85*e3((t-11.2)/2.0)); q=Quaternion(ax,a)@q0
            o.location=p; o.rotation_quaternion=q; o.scale=sc
            if f==0 or f<fl[-1]+1:
                o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    f=floor(); world()
    L={}
    L['top']=area('top',(0,.1,5.6),(0,0,0),(1.3,6),(1,.96,.92),420)
    L['izq']=area('izq',(-4.2,0,2.0),(0,math.radians(-80),0),(.4,7),(.40,.66,1),300)
    L['der']=area('der',(4.2,.5,1.8),(0,math.radians(80),0),(.3,7),(1,.42,.2),260)
    L['tras']=area('tras',(0,6,3.2),(math.radians(-70),0,0),(6,.5),(.6,.8,1),420)
    L['frente']=area('frente',(-2.5,-7.5,4.6),(0,0,0),(3.2,3.2),(.85,.92,1),0); aim(L['frente'],(0,0,1.6))
    L['barra']=area('barra',(0,-7,3.0),(0,0,0),(5,.22),(1,.98,.95),0)
    # fondo: resplandor muy tenue para dar profundidad
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,22,7),rotation=(math.radians(90),0,0)); w=bpy.context.object; w.scale=(60,22,1); m=bpy.data.materials.new('Fondo'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    tc=nt.nodes.new('ShaderNodeTexCoord'); g=nt.nodes.new('ShaderNodeTexGradient'); g.gradient_type='SPHERICAL'; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(0,.55,0); mp.inputs['Scale'].default_value=(2.6,2.1,1); cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(0,0,0,1); cr.color_ramp.elements[1].color=(.05,.085,.14,1); em=nt.nodes.new('ShaderNodeEmission'); ou=nt.nodes.new('ShaderNodeOutputMaterial')
    for a,b in((tc.outputs['Object'],mp.inputs[0]),(mp.outputs[0],g.inputs[0]),(g.outputs[0],cr.inputs[0]),(cr.outputs[0],em.inputs[0]),(em.outputs[0],ou.inputs[0])): nt.links.new(a,b)
    w.data.materials.append(m)
    for t,v in((0,1.),(12.3,1.),(13.6,.35),(15.6,.3),(15.68,0),(15.95,0),(16.0,1.2),(19,1.),(19.7,0)): em.inputs[1].default_value=v; em.inputs[1].keyframe_insert('default_value',frame=t*FPS)
    # faros
    H=[]
    for x in(-.62,.62):
        l=bpy.data.lights.new('faro','SPOT'); l.energy=0; l.spot_size=math.radians(62); l.spot_blend=.8; l.shadow_soft_size=.05; l.color=(.86,.93,1); o=bpy.data.objects.new('faro',l); o.location=(x,-2.45,.62); o.rotation_euler=(math.radians(82),0,0); o.parent=car; bpy.context.collection.objects.link(o); H.append(o)
    def key(l,pts):
        for t,v in pts: l.data.energy=v; l.data.keyframe_insert('energy',frame=t*FPS)
    dim=lambda v:[(0,v),(12.3,v),(13.6,v*.16),(15.6,v*.12),(15.68,0),(15.95,0),(16.0,v*1.1),(18.6,v*.9),(19.6,0)]
    for k,v in(('top',420),('izq',300),('der',260),('tras',420)): key(L[k],dim(v))
    key(L['frente'],[(0,330),(9,300),(13.2,45),(15.6,24),(15.68,0),(16.1,40),(19.5,0)])
    key(L['barra'],[(15.9,0),(16.0,520),(18.2,520),(18.8,0)])
    b=L['barra']
    for t,y,z in((15.9,-6.5,2.6),(18.4,4.5,2.9)): b.location=(0,y,z); b.keyframe_insert('location',frame=t*FPS)
    for h in H: key(h,[(0,0),(15.95,0),(16.0,900),(16.08,120),(16.16,1300),(END,2200)])
    m=bpy.data.materials['Headlight']; es=mat_in(m,'Emission Strength'); base=es.default_value or 1
    for t,v in((0,2.5),(12,2.5),(13.4,7),(15.6,7),(15.68,0),(15.95,0),(16.0,14),(16.08,3),(16.16,20),(END,30)): es.default_value=v; es.keyframe_insert('default_value',frame=t*FPS)
    m=bpy.data.materials['Brakelight']; es=mat_in(m,'Emission Strength')
    for t,v in((0,.3),(15.95,.0),(16.0,8),(END,8)): es.default_value=v; es.keyframe_insert('default_value',frame=t*FPS)
    WH=[(o,o.animation_data.action and seatq[o]) for o in P if 'Mesh_' in o.name or 'Rim' in o.name]
    for fr in range(int(17.9*FPS),N+2):
        t=fr/FPS; an=2.6*max(0,t-18.0)**2.3/.38
        for o,q in WH: o.rotation_quaternion=Quaternion((1,0,0),an)@q; o.keyframe_insert('rotation_quaternion',frame=fr)
    for fr in range(int(18*FPS),N+2):
        t=fr/FPS; k=max(0,t-18.0); car.location=(0,-2.6*k**2.3,0); car.keyframe_insert('location',frame=fr)
    c=cam(30); 
    for fr in range(0,N+2,2):
        t=fr/FPS; a=math.radians(-34+3.1*t-(0 if t<12 else 0)); k=e3((t-1.0)/11.5); D=7.7*(1-k)+6.4*k; z=1.7*(1-k)+1.0*k; tz=1.85*(1-k)+.75*k
        k2=e3((t-12.3)/1.7); a=a*(1-k2)+math.radians(-10+2.0*(t-14))*k2; D=D*(1-k2)+5.5*k2; z=z*(1-k2)+.85*k2; tz=tz*(1-k2)+.72*k2
        k3=e3((t-16)/2.0); a-=math.radians(16)*k3; D+=1.2*k3; z-=.25*k3
        c.location=(math.sin(a)*D,-math.cos(a)*D-.2,z); aim(c,(0,-.25-.5*k2,tz)); c.keyframe_insert('location',frame=fr); c.keyframe_insert('rotation_quaternion',frame=fr)
    c.data.lens=30
    return n,seat
