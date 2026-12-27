# versión pulida: prologo, piezas, escape, salida y carretera. Cada función devuelve dict(N=..)
from taller import *
FPS=24
def e3(x,a=0.,b=1.): x=max(0,min(1,(x-a)/(b-a))); return x*x*(3-2*x)
def mz(a,b,k): return Vector(a).lerp(Vector(b),k)
PASO=4.
def nave(mov=False): # nave larga de hormigón con líneas de luz; suelo mojado
    R=bpy.data.objects.new('Nave',None); bpy.context.collection.objects.link(R); Y0,Y1=(-320,60) if mov else (-44,28); L=[]
    g=nuevo('Suelo mojado',(.030,.031,.034),.3,0.,IOR=1.45); o=g.obj(); q=g.ruido(o,.42,6); h=g.rango(q,.44,.60,0,1); gr=g.ruido(o,95,4,.7); g.l(g.M('ADD',g.M('MULTIPLY',h,.34),g.M('ADD',.035,g.M('MULTIPLY',g.M('MULTIPLY',h,gr),.12))),g.b.inputs['Roughness']); g.l(g.rampa(g.M('ADD',g.M('MULTIPLY',g.ruido(o,3.1,8,.65),.6),g.M('MULTIPLY',h,.4)),[(.25,(.010,.011,.013)),(.8,(.055,.056,.060))]),g.b.inputs['Base Color'])
    sp=g.n('SeparateXYZ'); g.l(o,sp.inputs[0]); ju=g.M('LESS_THAN',g.M('ABSOLUTE',g.M('SUBTRACT',g.M('FRACT',g.M('ADD',g.M('DIVIDE',sp.outputs[1],PASO),.25)),.5)),.0020); g.bump(g.M('SUBTRACT',g.M('MULTIPLY',g.M('MULTIPLY',gr,h),.45),ju),.5,.004)
    f=malla('Suelo',[(-9,Y0,0),(9,Y0,0),(9,Y1,0),(-9,Y1,0)],[(0,1,2,3)],g.m,False); L.append(f)
    g=nuevo('Hormigon',(.10,.10,.105),.7); o=g.obj(); q=g.ruido(o,1.3,9,.62); g.l(g.rampa(q,[(.3,(.030,.031,.034)),(.7,(.105,.105,.11))]),g.b.inputs['Base Color']); sp=g.n('SeparateXYZ'); g.l(o,sp.inputs[0]); a=g.M('LESS_THAN',g.M('ABSOLUTE',g.M('SUBTRACT',g.M('FRACT',g.M('DIVIDE',sp.outputs[1],PASO)),.5)),.004); b=g.M('LESS_THAN',g.M('ABSOLUTE',g.M('SUBTRACT',g.M('FRACT',g.M('DIVIDE',sp.outputs[2],1.6)),.5)),.008); g.bump(g.M('SUBTRACT',g.M('MULTIPLY',g.ruido(o,24,6),.25),g.M('MAXIMUM',a,b)),.7,.012)
    for s in(-1,1): L.append(malla('Pared',[(s*6.4,Y0,0),(s*6.4,Y1,0),(s*6.4,Y1,5.4),(s*6.4,Y0,5.4)],[(0,1,2,3)],g.m,False))
    L.append(malla('Techo',[(-6.4,Y0,5.4),(6.4,Y0,5.4),(6.4,Y1,5.4),(-6.4,Y1,5.4)],[(0,1,2,3)],bpy.data.materials['Plastico'],False))
    v=[];fa=[]; vg=[]; fg=[]; vp=[];fp=[]; vs=[];fs=[]; vt=[];ft=[]
    def caj(V,F,c,t):
        k=len(V); V+=[(c[0]+i*t[0]/2,c[1]+j*t[1]/2,c[2]+m*t[2]/2) for i in(-1,1) for j in(-1,1) for m in(-1,1)]; F+=[tuple(k+i for i in q) for q in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    y=Y0+2
    while y<Y1:
        caj(v,fa,(0,y,5.02),(7.6,.10,.05)); k_=len(vt); vt+=[(a*3.9,y+b*.75,4.99) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; ft.append((k_+3,k_+2,k_+1,k_)); caj(vg,fg,(0,y,5.10),(7.9,.20,.10))
        for s in(-1,1): caj(vg,fg,(s*6.25,y,2.7),(.34,.34,5.4)); caj(vp,fp,(s*6.06,y,2.3),(.035,.05,3.2)); k_=len(vs); vs+=[(s*6.0,y+a*.80,2.35+b*2.0) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; fs.append((k_,k_+1,k_+2,k_+3) if s<0 else (k_+3,k_+2,k_+1,k_))
        y+=PASO
    for s in(-1,1): caj(vp,fp,(s*6.33,(Y0+Y1)/2,.10),(.03,Y1-Y0,.03))
    E=emis('Tira',(.80,.90,1.),14.); E.cycles.emission_sampling='NONE'; a=malla('Tiras',v,fa,E,False); L+=[malla('Tiras pared',vp,fp,E,False),panel(vs,fs,Y0+2),panel(vt,ft,Y0+2,True),a,malla('Vigas',vg,fg,bpy.data.materials['Satinado'],False)]
    for o in L: o.parent=R
    fin=malla('Fondo',[(x,y,z) for y in(Y0,Y1) for x,z in((-6.4,0),(6.4,0),(6.4,5.4),(-6.4,5.4))],[(0,1,2,3),(7,6,5,4)],puerta_luz(),False); fin.parent=R; world((.010,.013,.020),1); return R,E
def panel(V,F,y0,techo=False): # paneles de luz anchos y difuminados: sólo los refleja el coche
    m=emis('Panel techo' if techo else 'Panel suave',(.86,.93,1.),1.); m.cycles.emission_sampling='NONE'; nt=m.node_tree; g=G.__new__(G); g.m=m; g.nt=nt; sp=g.n('SeparateXYZ'); g.l(g.obj(),sp.inputs[0]); d=g.M('MULTIPLY',g.M('SUBTRACT',g.M('FRACT',g.M('ADD',g.M('DIVIDE',g.M('SUBTRACT',sp.outputs[1],y0),PASO),.5)),.5),PASO/(.19 if techo else .36)); e=g.M('EXPONENT',g.M('MULTIPLY',g.M('MULTIPLY',d,d),-1.)); z=g.rango(g.M('ABSOLUTE',sp.outputs[0]),3.9,2.9,0,1) if techo else g.M('MULTIPLY',g.rango(sp.outputs[2],.35,1.5,0,1),g.rango(sp.outputs[2],4.35,3.1,0,1))
    tc=g.n('TexCoord'); tc.object=bpy.data.objects.get('Coche'); sc_=g.n('SeparateXYZ'); g.l(tc.outputs['Object'],sc_.inputs[0]); z=g.M('MULTIPLY',z,g.rango(g.M('ABSOLUTE',sc_.outputs[1]),17.,7.,0,1)) # lejos del coche se apagan: sin rayitas apretadas
    E=next(x for x in nt.nodes if x.type=='EMISSION'); g.l(g.M('MULTIPLY',g.M('MULTIPLY',e,z),6.5 if techo else 4.2),E.inputs[1]); ou=next(x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'); su=g.n('AddShader'); tr=g.n('BsdfTransparent'); g.l(E.outputs[0],su.inputs[0]); g.l(tr.outputs[0],su.inputs[1]); g.l(su.outputs[0],ou.inputs[0]); o=malla('Techo coche' if techo else 'Tiras coche',V,F,m,False); o.visible_camera=False; o.visible_shadow=False; o.visible_transmission=False; o.visible_diffuse=False; return o
def amanecer(): # salida del túnel: ventana a un amanecer; el sol y las montañas quedan en su sitio aunque la salida se acerque
    m=emis('Amanecer',(1,1,1),1.); g=G.__new__(G); g.m=m; g.nt=m.node_tree; sp=g.n('SeparateXYZ'); g.l(g.n('NewGeometry').outputs['Incoming'],sp.inputs[0]); X,Y,Z=(g.M('MULTIPLY',o,-1.) for o in sp.outputs); w=lambda f,k:g.M('MULTIPLY',f,k)
    def suma(*L):
        a=L[0]
        for b in L[1:]: a=g.M('ADD',a,b)
        return a
    dx=g.M('SUBTRACT',X,-.030); dz=g.M('SUBTRACT',Z,.052); r=g.M('SQRT',suma(w(dx,dx),w(dz,dz))); ex=lambda f,k:g.M('EXPONENT',w(f,k)); az=g.M('ABSOLUTE',Z); sol=g.rango(r,.0235,.0200,0,1); h1,h2,hz=ex(r,-15.),ex(r,-4.6),ex(az,-13.)
    n=g.n('CombineXYZ'); g.l(w(X,3.4),n.inputs[0]); g.l(w(Z,26.),n.inputs[2]); nu=g.rango(g.ruido(n.outputs[0],2.4,7,.62),.46,.66,0,1)
    c1=g.n('CombineXYZ'); g.l(X,c1.inputs[0]); mo=suma(w(g.ruido(c1.outputs[0],7.,6,.55),.085),-.028); mt=g.M('LESS_THAN',Z,mo); c2=g.n('CombineXYZ'); g.l(X,c2.inputs[0]); c2.inputs[1].default_value=4.; m2=g.M('LESS_THAN',Z,suma(w(g.ruido(c2.outputs[0],12.,7,.6),.060),-.026)); su=g.M('LESS_THAN',Z,-.001)
    b=g.n('CombineXYZ'); g.l(w(X,60.),b.inputs[0]); g.l(g.M('DIVIDE',1.,g.M('ADD',az,.004)),b.inputs[2]); bri=w(ex(g.M('ABSOLUTE',dx),-26.),g.rango(g.ruido(b.outputs[0],.5,4,.7),.35,.7,.15,1.))
    cc=g.n('CombineColor')
    for i,(s_,a,b_,c,nb,ba,l1,l2,br,sl) in enumerate(((70.,7.0,.80,.95,.62,.045,.150,.030,7.0,.020),(44.,2.9,.215,.30,.17,.060,.058,.014,3.2,.014),(20.,.62,.080,.085,.10,.150,.060,.018,.95,.015))):
        cielo=suma(w(sol,s_),w(h1,a),w(h2,b_),w(hz,c),w(w(nu,g.M('ADD',h2,.10)),nb),ba); f=g.n('Mix',data_type='FLOAT'); q=cielo
        for k_,v in((mt,suma(w(h1,a*.30),l1)),(m2,suma(w(h1,a*.10),l2)),(su,suma(w(bri,br),sl))):
            f=g.n('Mix',data_type='FLOAT'); g.l(k_,f.inputs[0]); g.l(q,f.inputs[2]); g.l(v,f.inputs[3]); q=f.outputs[0]
        g.l(q,cc.inputs[i])
    E=next(q for q in g.nt.nodes if q.type=='EMISSION'); g.l(cc.outputs[0],E.inputs[0]); E.inputs[1].default_value=1.; m.cycles.emission_sampling='FRONT'; return malla('Salida del tunel',[(-6.4,0,0),(6.4,0,0),(6.4,0,5.4),(-6.4,0,5.4)],[(3,2,1,0)],m,False)
def llamas(car): # fogonazos por las cuatro salidas: núcleo azul, lengua naranja
    m=emis('Llama',(1,1,1),1.); m.cycles.emission_sampling='FRONT'; g=G.__new__(G); g.m=m; g.nt=m.node_tree; o=g.obj(); sp=g.n('SeparateXYZ'); g.l(o,sp.inputs[0]); z=sp.outputs[2]; oi=g.n('ObjectInfo'); mp=g.n('Mapping'); mp.inputs['Scale'].default_value=(9,9,3.2); g.l(o,mp.inputs[0]); cv=g.n('CombineXYZ'); va=g.n('Value'); va.name='paso'; g.l(g.M('ADD',va.outputs[0],g.M('MULTIPLY',oi.outputs['Random'],9.)),cv.inputs[2]); g.l(cv.outputs[0],mp.inputs['Location']); q=g.ruido(mp.outputs[0],1.,5,.6)
    lw=g.n('LayerWeight'); lw.inputs[0].default_value=.35; ce=g.M('POWER',g.M('SUBTRACT',1.,lw.outputs['Facing']),1.7); fu=g.M('MULTIPLY',g.M('MULTIPLY',ce,g.rango(q,.38,.62,.12,1.)),g.M('POWER',g.rango(z,1.,.0,0,1),1.2)); E=next(x for x in g.nt.nodes if x.type=='EMISSION'); g.l(g.rampa(z,[(0,(.10,.26,1.)),(.16,(.16,.30,1.)),(.30,(1.,.42,.12)),(.65,(1.,.26,.035)),(1,(1.,.12,.01))]),E.inputs[0]); g.l(g.M('MULTIPLY',fu,34.),E.inputs[1])
    ou=next(x for x in g.nt.nodes if x.type=='OUTPUT_MATERIAL'); su=g.n('AddShader'); tr=g.n('BsdfTransparent'); g.l(E.outputs[0],su.inputs[0]); g.l(tr.outputs[0],su.inputs[1]); g.l(su.outputs[0],ou.inputs[0]); L=[]
    for s in(-1,1):
        for j in(-1,1): f=torno('Llama',[(.036,0),(.052,.10),(.060,.25),(.054,.45),(.036,.72),(.014,.93),(0,1.)],m,(0,0,0),(0,0,1),40,180); f.parent=car; f.rotation_mode='XYZ'; f.rotation_euler=(math.radians(-91),0,0); f.location=(s*.440+j*.068,1.975,.239); f.visible_shadow=False; L.append(f)
    return L,va
def puerta_luz(): # testero de la nave: hormigón oscuro con un portal de luz
    m=emis('Niebla',(1,1,1),1.); m.cycles.emission_sampling='NONE'; g=G.__new__(G); g.m=m; g.nt=m.node_tree; sp=g.n('SeparateXYZ'); g.l(g.obj(),sp.inputs[0]); x=g.M('ABSOLUTE',sp.outputs[0]); z=sp.outputs[2]
    d=g.M('MAXIMUM',g.M('SUBTRACT',x,2.7),g.M('SUBTRACT',z,3.7)); li=g.M('LESS_THAN',g.M('ABSOLUTE',d),.055); de=g.M('LESS_THAN',d,0); ha=g.M('MULTIPLY',de,g.M('ADD',.05,g.M('MULTIPLY',g.rango(z,3.8,0.,0,1),.42))); fu=g.M('MULTIPLY',g.M('EXPONENT',g.M('MULTIPLY',g.M('MAXIMUM',d,0),-1.6)),.055)
    cc=g.n('CombineColor'); [cc.inputs.__getitem__(i).__setattr__('default_value',v) for i,v in enumerate((.62,.80,1.))]; E=next(q for q in g.nt.nodes if q.type=='EMISSION'); g.l(cc.outputs[0],E.inputs[0]); g.l(g.M('ADD',g.M('ADD',g.M('MULTIPLY',li,13.),ha),g.M('ADD',fu,.006)),E.inputs[1]); return m
def enlaza(): # la chapa no ve las tiras finas de pared; los paneles suaves sólo los ve el coche
    B=bpy.data.objects; q=[o for o in B if o.type=='MESH' and any(m and m.name.startswith(('Pintura','Carbono')) for m in o.data.materials)]
    for n,st,ob in(('SinChapa','EXCLUDE','Tiras pared'),('SinChapa2','EXCLUDE','Tiras'),('SoloChapa','INCLUDE','Tiras coche'),('SoloChapa2','INCLUDE','Techo coche')):
        if ob not in B: continue
        c=bpy.data.collections.new(n)
        for o in q: c.objects.link(o)
        for x in c.collection_objects: x.light_linking.link_state=st
        B[ob].light_linking.receiver_collection=c
def sin_portal(): # la zaga no refleja el marco de luz del testero: en la chapa parecía un arañazo
    B=bpy.data.objects; c=bpy.data.collections.new('SinChapa3')
    for o in B:
        if o.type=='MESH' and any(m and m.name.startswith(('Pintura','Carbono')) for m in o.data.materials): c.objects.link(o)
    for x in c.collection_objects: x.light_linking.link_state='EXCLUDE'
    B['Fondo'].light_linking.receiver_collection=c
def difumina(o): # borde degradado: el reflejo de cada foco se funde en la chapa en vez de cortar
    l=o.data; l.use_nodes=True; nt=l.node_tree; E=next(x for x in nt.nodes if x.type=='EMISSION'); g=G.__new__(G); g.nt=nt; g.m=None; sp=g.n('SeparateXYZ'); g.l(g.n('NewGeometry').outputs['Parametric'],sp.inputs[0]); f=lambda q,e:g.M('POWER',g.M('SUBTRACT',1.,g.M('POWER',g.M('ABSOLUTE',g.M('SUBTRACT',g.M('MULTIPLY',q,2.),1.)),e),clamp=True),1.6)
    a,b=(2.,6.) if l.size<l.size_y else (6.,2.); g.l(g.M('MULTIPLY',g.M('MULTIPLY',f(sp.outputs[0],a),f(sp.outputs[1],b)),1.9),E.inputs['Strength']); l.size*=1.7 if a<b else 1.12; l.size_y*=1.7 if b<a else 1.12
def luces(k=1.):
    enlaza()
    L={}
    L['top']=area('top',(0,-.2,4.7),(0,0,0),(1.5,6.5),(1,.98,.95),330*k)
    for n,x,c,p in(('izq',-4.6,(.72,.86,1),230),('der',4.6,(1,.80,.60),210)): L[n]=area(n,(x,-.8,1.9),(0,0,0),(.55,6.5),c,p*k); aim(L[n],(0,-.2,.45))
    L['del']=area('del',(-1.5,-6.6,3.6),(0,0,0),(3.2,1.1),(.92,.96,1),260*k); aim(L['del'],(0,-1.2,.6)); L['tra']=area('tra',(0,6.4,3.4),(0,0,0),(4.5,.7),(.75,.88,1),260*k); aim(L['tra'],(0,1,.6))
    for o in L.values(): difumina(o)
    c=bpy.data.collections.new('SinSuelo'); c.objects.link(bpy.data.objects['Suelo'])
    for o in bpy.data.objects: # las lunas no ven los focos de estudio: solo reflejan el túnel de verdad
        if o.type=='MESH' and any(m and m.name=='Glass' for m in o.data.materials): c.objects.link(o)
    for q in c.collection_objects: q.light_linking.link_state='EXCLUDE'
    if 'Glass' in bpy.data.materials: mat_in(bpy.data.materials['Glass'],'Base Color').default_value=(.62,.655,.67,1) # luna algo ahumada
    for o in L.values(): o.light_linking.receiver_collection=c
    return L
def suelta(): # coche con piezas sueltas y centradas
    root,N=monta(); bpy.context.view_layer.update(); P=[o for o in bpy.data.objects if o.type=='MESH']; W={o:o.matrix_world.copy() for o in P}
    for o in P: o.parent=None; o.matrix_world=W[o]
    for o in P:
        c=sum((Vector(b) for b in o.bound_box),Vector())/8; o.data=o.data.copy(); o.data.transform(Matrix.Translation(-c)); o.matrix_world=W[o]@Matrix.Translation(c)
    bpy.context.view_layer.update(); car=bpy.data.objects.new('Coche',None); bpy.context.collection.objects.link(car)
    for o in P: o.rotation_mode='QUATERNION'; o.parent=car
    return car,P
def faros(car,p=0):
    H=[]
    for x in(-.62,.62):
        l=bpy.data.lights.new('faro','SPOT'); l.energy=p; l.spot_size=math.radians(62); l.spot_blend=.8; l.shadow_soft_size=.05; l.color=(.86,.93,1); o=bpy.data.objects.new('faro',l); o.location=(x,-2.45,.62); o.rotation_euler=(math.radians(-82),0,0); o.visible_glossy=False; o.parent=car; bpy.context.collection.objects.link(o); H.append(o)
    return H
def brilla(n,v):
    m=bpy.data.materials[n]; mat_in(m,'Emission Strength').default_value=v
    if n=='Brakelight': mat_in(m,'Emission Color').default_value=(1,.012,.010,1); mat_in(bpy.data.materials['Piloto'],'Emission Strength').default_value=v*1.6
def kf(o,p,pts):
    for t,v in pts: setattr(o,p,v); o.keyframe_insert(p,frame=t*FPS)
ETAPAS=[(1.75,2.5,('BodyUnderside','InteriorFloor','Axles','Escape','Marco')),(2.45,4.35,('Motor bloque','Culata','Colector','Admision','Correa','Radiador')),(4.55,6.0,('Suspension','BrakeDisc','BrakePad','Rim','Mesh_')),(5.95,7.35,('InteriorPedal','InteriorMid','InteriorPillar','InteriorDash','InteriorSteering','InteriorSeats','InteriorCage','InteriorRear')),(7.30,9.35,('BodyPanels','BodyPillars','BodyRearPanels','BodyTail','BodyTurn','BodyRearw','BodyWindowsRear','InteriorDoor','BodyDoor','BodyHoodInt','BodyHoodUnder','BodyWindshieldG','BodyWindshieldW','BodyWindshield','BodyRoof','BodyMatricula','BodyRejilla','BodyMarco','BodyHood'))]
def orden(n):
    best=(-1,None)
    for e,(a,b,K) in enumerate(ETAPAS):
        for i,k in enumerate(K):
            if n.startswith(k) or (k in('BrakeDisc','BrakePad','Rim') and k in n):
                if len(k)>best[0]: best=(len(k),(e,i))
    return best[1] or (4,3)
def piezas():
    random.seed(7); car,P=suelta(); nave(); L=luces(); END=11.6; N=int(END*FPS); seat=[]; Q={}
    J={e:sorted([o for o in P if o.name!='BodyHeadlights' and orden(o.name)[0]==e],key=lambda o:(orden(o.name)[1],o.matrix_world.translation.y)) for e in range(5)}
    ini={}
    for e,(a,b,_) in enumerate(ETAPAS):
        for i,o in enumerate(J[e]): ini[o]=a+(b-a-.55)*(i/max(1,len(J[e])-1))
    for o in P:
        e,i=orden(o.name); last=o.name=='BodyHeadlights'; rest=o.matrix_world.copy(); c=rest.translation.copy(); q0=rest.to_quaternion(); sc=rest.to_scale(); u=random.uniform
        up=c.z*1.9+[.35,1.05+.17*i,0,.62+.05*i,2.6+.03*i][e]+u(-.15,.3); out=Vector((c.x*1.75+u(-.2,.2),c.y*1.22+u(-.2,.2),up))
        if e==1: out=Vector((c.x*2.0,c.y-.25+u(-.1,.1),c.z+.62+.16*i))
        if e==2: out=Vector((c.x*(1.40+.22*i),c.y*1.18,c.z+.50+.10*i))
        ax=Vector((u(-1,1),u(-1,1),u(-1,1))).normalized(); am=u(.12,.42) if e or i else .04; d=.95 if e!=1 else .80; ts=ini.get(o,9.95); seat.append(ts+d*.8); ph=u(0,6.28); Q[o]=q0
        for f in range(0,int((ts+d)*FPS)+2):
            t=f/FPS; k=max(0,min(1,(t-ts)/d)); g=1-(1-k)**3 if last else k*k*(3-2*k); g=min(1.,g*1.0); fly=out+Vector((.05*math.sin(t*.9+ph),.05*math.cos(t*.7+ph),.07*math.sin(t*1.1+ph)))
            if last: fly=fly.lerp(Vector((0,-2.35,1.36+.04*math.sin(t*2))),e3(t,8.4,9.8))
            p=fly.lerp(c,g)+(Vector((0,0,.5)) if e>=3 and not last else Vector((c.x*.35,0,0)) if e==2 else Vector())*math.sin(math.pi*g)*.35; a=(am+.10*math.sin(t*.8+ph))*(1-g)*(1 if not last else 1-.85*e3(t,8.4,9.8))
            o.location=p; o.rotation_quaternion=Quaternion(ax,a)@q0; o.scale=sc; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    TI=10.75 # encendido
    H=faros(car)
    for h in H: kf(h.data,'energy',[(0,0),(TI-.04,0),(TI,900),(TI+.08,120),(TI+.16,1300),(END,1700)])
    kf(mat_in(bpy.data.materials['Headlight'],'Emission Strength'),'default_value',[(0,2.5),(8.6,2.5),(9.6,8),(TI-.2,8),(TI-.12,0),(TI-.04,0),(TI,14),(TI+.08,3),(TI+.16,20),(END,30)]); kf(mat_in(bpy.data.materials['Brakelight'],'Emission Strength'),'default_value',[(0,.3),(TI-.04,0),(TI,8)]); kf(mat_in(bpy.data.materials['Piloto'],'Emission Strength'),'default_value',[(0,.6),(TI-.04,0),(TI,14)])
    for n,o in L.items(): v=o.data.energy; kf(o.data,'energy',[(0,v),(8.9,v),(9.8,v*.42),(TI-.2,v*.36),(TI-.12,v*.03),(TI-.02,v*.03),(TI+.05,v*1.05)])
    E=bpy.data.materials['Tira'].node_tree.nodes; E=[x for x in E if x.type=='EMISSION'][0].inputs[1]; kf(E,'default_value',[(0,14.),(8.9,14.),(9.8,5.),(TI-.2,4.5),(TI-.12,.2),(TI-.02,.2),(TI+.05,15.)])
    k=cam(30); C=[(0,2.40,(-4.55,-6.35,1.65),(-2.3,-5.35,1.30),(0,-.25,2.05),(0,-.5,1.45),30,30),(2.40,4.60,(1.45,-3.95,1.40),(.72,-3.22,1.16),(0,-1.98,.62),(.02,-1.95,.45),50,52),(4.60,6.05,(3.15,-2.75,.62),(2.45,-2.55,.52),(.98,-1.48,.44),(.95,-1.48,.38),52,55),(6.05,7.45,(3.25,-2.0,1.75),(2.45,-1.55,1.42),(0,-.10,.85),(0,-.05,.68),36,40),(7.45,END,(-3.6,-5.2,1.35),(-.95,-6.0,.80),(0,-.25,.95),(0,-.3,.68),31,33)]
    k.data.dof.use_dof=True
    for f in range(0,N+2):
        t=f/FPS; a,b,p0,p1,t0,t1,l0,l1=next(c for c in C if t<c[1]) if t<END else C[-1]; u=(t-a)/(b-a); w=.35*u+.65*e3(u); tg=mz(t0,t1,w); k.location=mz(p0,p1,w); aim(k,tg); k.data.lens=l0+(l1-l0)*w; k.data.dof.focus_distance=(tg-k.location).length-(.25 if 2.4<=t<6.05 else 0); k.data.dof.aperture_fstop=5.6 if 2.4<=t<6.05 else 9.
        k.keyframe_insert('location',frame=f); k.keyframe_insert('rotation_quaternion',frame=f); k.data.keyframe_insert('lens',frame=f); k.data.dof.keyframe_insert('focus_distance',frame=f); k.data.dof.keyframe_insert('aperture_fstop',frame=f)
    return dict(N=N,n=len(P),seat=seat,car=car,P=P)
def _anda(v,w=True): # coche montado para rodar
    car,P=suelta(); bpy.context.view_layer.update(); R=[(o,o.rotation_quaternion.copy()) for o in P if o.name.startswith('Mesh_') or 'Rim' in o.name or 'BrakeDisc' in o.name]; return car,P,R
def gira(R,f,a,tras=None):
    for o,q in R:
        if tras is None or (o.location.y>0)==tras: o.rotation_quaternion=Quaternion((1,0,0),a)@q; o.keyframe_insert('rotation_quaternion',frame=f)
def escape():
    N=88; car,P,R=_anda(0); nave(); luces(.62); sin_portal(); brilla('Brakelight',9); brilla('Headlight',20); faros(car,1200)
    l=area('rojo',(0,1.97,.74),(math.radians(90),0,0),(1.6,.03),(1,.02,.012),14); k=cam(50); k.data.dof.use_dof=True; k.data.dof.aperture_fstop=6.
    for f in range(-1,N+2):
        t=f/FPS; u=e3(t/(N/FPS)); rev=math.exp(-max(0,t-.35)/.35)*(t>.35)+.9*math.exp(-max(0,t-2.0)/.4)*(t>2.0); car.location=(.0010*math.sin(t*171)*(1+3*rev),0,.0010*math.sin(t*149+1)*(1+3*rev)); car.keyframe_insert('location',frame=f)
        tg=mz((.44,1.95,.27),(.30,1.9,.42),u); k.location=mz((.98,3.35,.30),(1.55,4.75,.55),u); aim(k,tg); k.data.dof.focus_distance=(Vector((.44,1.98,.24))-k.location).length; k.keyframe_insert('location',frame=f); k.keyframe_insert('rotation_quaternion',frame=f); k.data.dof.keyframe_insert('focus_distance',frame=f)
    return dict(N=N)
def avance(t): x=max(0,t-1.55); return 5.6*x**2
def salida():
    N=92; car,P,R=_anda(0); nave(); luces(.75); sin_portal(); brilla('Brakelight',9); brilla('Headlight',20); faros(car,1400); r=area('rojo',(0,1.97,.74),(math.radians(90),0,0),(1.6,.03),(1,.02,.012),14); r.parent=car; k=cam(36); a=0; k.data.dof.use_dof=True; k.data.dof.aperture_fstop=8.
    for f in range(-1,N+2):
        t=f/FPS; y=avance(t); car.location=(.012*math.sin(t*23)*e3(t,.2,.6)*(1-e3(t,1.8,2.6)),-y,.0015*math.sin(t*160)); car.rotation_euler=(math.radians(-1.3)*e3(t,1.5,1.8),0,math.radians(.9)*math.sin(t*6)*e3(t,.2,.6)*(1-e3(t,1.8,2.5))); car.keyframe_insert('location',frame=f); car.keyframe_insert('rotation_euler',frame=f)
        a-=(95*e3(t,.15,.6)*(1-.4*e3(t,2.,3.)))/FPS; gira(R,f,a,True); gira(R,f,-y/.38,False); u=e3(t/(N/FPS)); k.location=mz((2.75,4.35,.42),(2.05,3.9,.62),u)+Vector((math.sin(t*61),0,math.sin(t*73)))*.006*e3(t,.3,.8); tg=mz((.55,1.1,.50),(0,-3.5,.62),e3(t,1.5,3.4)); aim(k,tg); k.data.dof.focus_distance=(Vector((.9,1.3-y,.4))-k.location).length; k.keyframe_insert('location',frame=f); k.keyframe_insert('rotation_quaternion',frame=f); k.data.dof.keyframe_insert('focus_distance',frame=f)
    return dict(N=N)
def carretera():
    N=112; car,P,R=_anda(0); T,_=nave(True); luces(.55); brilla('Brakelight',7); brilla('Headlight',26); faros(car,1800); k=cam(34); V=37.; k.data.dof.use_dof=True; k.data.dof.aperture_fstop=9.
    W=[((-1.7,-6.3,.42),(0,-.9,.56)),((-3.9,-3.6,.50),(0,-.3,.55)),((-4.3,1.3,.60),(0,0,.52)),((-1.05,6.5,1.02),(-.18,-2.2,.80))]; TF=N/FPS; SA=amanecer(); y_=lambda t:-9.*max(0,t-3.70)**2; LL,va=llamas(car); rl=random.Random(3); YF=y_(TF)-5.
    for f in range(-1,N+2):
        t=f/FPS; T.location=(0,V*t,0); T.keyframe_insert('location',frame=f); gira(R,f,(-V*t+y_(t))/.38); SA.location=(0,YF-V*1.25*(TF-t),0); SA.keyframe_insert('location',frame=f); fu_=e3(t,3.62,3.74)*(1-.35*e3(t,4.1,4.6)); va.outputs[0].default_value=-t*26.; va.outputs[0].keyframe_insert('default_value',frame=f)
        for x in LL: x.scale=(.8+.5*fu_*rl.uniform(.8,1.2),)*2+(max(.001,fu_*rl.uniform(.42,.80)),); x.keyframe_insert('scale',frame=f); x.hide_render=fu_<=.01; x.keyframe_insert('hide_render',frame=f)
        car.location=(.010*math.sin(t*3.1),y_(t)+.05*math.sin(t*1.7),.003*math.sin(t*37)+.002*math.sin(t*61)); car.rotation_euler=(math.radians(.18)*math.sin(t*9),math.radians(.25)*math.sin(t*5),0); car.keyframe_insert('location',frame=f); car.keyframe_insert('rotation_euler',frame=f)
        s=min(2.999,3*(.25*t/(N/FPS)+.75*e3(t/(N/FPS)))); i=int(s); g=s-i; h=lambda j,q:Vector(W[max(0,min(3,j))][q]); cr=lambda q:.5*((2*h(i,q))+(h(i+1,q)-h(i-1,q))*g+(2*h(i-1,q)-5*h(i,q)+4*h(i+1,q)-h(i+2,q))*g*g+(3*h(i,q)-h(i-1,q)-3*h(i+1,q)+h(i+2,q))*g**3); k.location=cr(0)+Vector((math.sin(t*31),math.sin(t*27),math.sin(t*41)))*.006; aim(k,cr(1)); k.data.dof.focus_distance=max(1,(Vector((0,y_(t),.5))-k.location).length-1); k.keyframe_insert('location',frame=f); k.keyframe_insert('rotation_quaternion',frame=f); k.data.dof.keyframe_insert('focus_distance',frame=f)
    return dict(N=N)
def prologo():
    N=72; TX=.55; ss=e3; inf=piezas(); s=bpy.context.scene; car=bpy.data.objects['Coche']; c=s.camera
    P=[o for o in car.children if o.type=='MESH']
    s.frame_set(0); A={o:(o.location.copy(),o.rotation_quaternion.copy()) for o in P}; ca=(c.location.copy(),c.rotation_quaternion.copy())
    s.frame_set(276); B={o:(o.location.copy(),o.rotation_quaternion.copy()) for o in P}
    s.frame_set(0)
    for o in P+[c,car]: o.animation_data_clear()
    car.location=(0,0,0); rnd=random.Random(5)
    F={}
    for o in P:
        l0,l1=B[o][0],A[o][0]; sz=max(o.dimensions); F[o]=(Vector((rnd.uniform(-1,1),rnd.uniform(-1,1),rnd.uniform(-1,1))).normalized(),rnd.uniform(-2.2,2.2)*(1.3-min(1,sz/2.5)),rnd.uniform(.3,1.5)*(1.25-min(1,sz/2.2)))
        if A[o][1].dot(B[o][1])<0: A[o]=(l1,-A[o][1])
    toC=Vector((-.45,-.85,.12))
    for f in range(N+2):
        t=f/FPS; u=t-TX; g=0 if u<=0 else .80*(1-math.exp(-u/.075))+.20*ss(u/2.4)
        for o in P:
            ax,am,cl=F[o]; j=Vector((0,0,0)) if u>0 else Vector((0,0,.004*math.sin(t*190))); w=math.sin(math.pi*min(1,g))
            o.location=B[o][0].lerp(A[o][0],g)+toC*cl*w+j; q=B[o][1].slerp(A[o][1],g); o.rotation_quaternion=Quaternion(ax,am*w)@q; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
        k=0 if u<=0 else 1-math.exp(-u/.33); k=k+(1-k)*ss(u/2.2); r=min(1,t/TX)**2.2; l0=Vector((-1.25+.35*r,-6.7+1.75*r,.50)); q0=(Vector((.0,-1.5,.80))-l0).to_track_quat('-Z','Y')
        c.location=l0.lerp(ca[0],k); q1=ca[1] if ca[1].dot(q0)>0 else -ca[1]; sh=.02*math.exp(-abs(u)*3)*(u>0)+.004; c.location+=Vector((math.sin(t*71),math.sin(t*83+1),math.sin(t*97+2)))*sh*(1-ss((t-1.6)/1.2)); c.rotation_quaternion=q0.slerp(q1,k); c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_quaternion',frame=f)
    def kv(o,p,pts):
        o.animation_data_clear() if isinstance(o,bpy.types.ID) else None
        for t,v in pts: setattr(o,p,v); o.keyframe_insert(p,frame=t*FPS)
    # faros a tope hasta la explosión
    m=bpy.data.materials['Headlight']; m.node_tree.animation_data_clear(); kv(mat_in(m,'Emission Strength'),'default_value',[(0,30),(TX,45),(TX+.12,12),(1.6,2.5)])
    for o in car.children:
        if o.type=='LIGHT': o.data.animation_data_clear(); kv(o.data,'energy',[(0,900),(TX,1500),(TX+.1,0)])
    # fogonazo
    for n,loc,p,col in(('boom',(0,-.6,.75),2600,(1,.55,.22)),('boom2',(0,1.4,1.0),1800,(1,.75,.5))):
        l=bpy.data.lights.new(n,'POINT'); l.shadow_soft_size=.35; l.color=col; o=bpy.data.objects.new(n,l); o.location=loc; o.visible_camera=False; bpy.context.collection.objects.link(o); kv(l,'energy',[(0,0),(TX,0),(TX+.05,p),(TX+.22,p*.35),(TX+.8,p*.06),(2.2,0)])
    def body(n,v,f,mat): me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); me.materials.append(mat); return me
    ch=[emis('chispa%d'%i,col,1) for i,col in enumerate(((1,.42,.08),(1,.70,.30),(1,.22,.03)))]
    for m in ch:
        m.cycles.emission_sampling='NONE'; kv([x for x in m.node_tree.nodes if x.type=='EMISSION'][0].inputs[1],'default_value',[(0,60),(TX+.3,60),(1.5,22),(2.5,6)])
    cv=[(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]; cf=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    SM=[body('ch',cv,cf,m) for m in ch]; GL=bpy.data.materials.new('Cristal'); GL.use_nodes=True; setv(GL,Base_Color=(.75,.88,1,1),Roughness=.02,IOR=1.45,Transmission_Weight=.6,Metallic=.0); VM=body('vid',[(-1,-.6,0),(1,-.8,.05),(.2,1,0),(-1,-.6,.12),(1,-.8,.17),(.2,1,.12)],[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],GL)
    D=[]
    for i in range(520):
        gl=i>=360; o=bpy.data.objects.new('p',VM if gl else rnd.choice(SM)); bpy.context.collection.objects.link(o); d=Vector((rnd.gauss(0,1),rnd.gauss(-.35,1),rnd.gauss(.35,.75))).normalized(); st=Vector((rnd.uniform(-.8,.8),rnd.uniform(-1.8,1.4),rnd.uniform(.3,.95))); o.rotation_mode='QUATERNION'
        for h,t in((True,0),(False,TX+.01)): o.hide_render=h; o.keyframe_insert('hide_render',frame=math.ceil(t*FPS))
        D.append((o,gl,d,st,rnd.uniform(1.2,6.5)*(.75 if gl else 1),rnd.uniform(.010,.030) if gl else rnd.uniform(.003,.007),rnd.uniform(2,9),Vector((rnd.random(),rnd.random(),rnd.random())).normalized()))
    for f in range(int(TX*FPS),N+2):
        u=max(0,f/FPS-TX); e=.82*(1-math.exp(-u/.10))+.18*min(1,u/2.4); v=math.exp(-u/.16); fin=1-ss((u-1.35)/1.0)
        for o,gl,d,st,R,sz,sp,ax in D:
            p=st+d*R*e; p.z=max(p.z-.25*u*u*.5,.012); o.location=p
            if gl: o.rotation_quaternion=Quaternion(ax,sp*e*2.2); o.scale=(sz*fin,)*3
            else: o.rotation_quaternion=d.to_track_quat('Z','Y'); o.scale=(sz*fin,sz*fin,sz*(2+26*v)*fin)
            o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f); o.keyframe_insert('scale',frame=f)
    return dict(N=N,n=inf['n'],seat=inf['seat'])
