from cena import *
FPS=24
RAYOS={'gancho':[(-.03,1.5),(1.22,.9)],'corona':[(.55,1.),(2.45,.6)],'subida':[(.95,1.1),(3.25,.9)],'cruz':[(1.1,.6),(3.9,.7),(5.25,1.5),(6.3,.6)],'charco':[]}
def luzr(v,t): # intensidad del relámpago
    r=0.
    for a,k in RAYOS.get(v,[]):
        d=t-a
        if 0<=d<.62: r+=k*(math.exp(-d/.07)+.85*math.exp(-((d-.17)/.035)**2)+.5*math.exp(-max(0,d-.24)/.11)*(d>.24))
    return r if r>.012 else 0.
def sm(x,a=0.,b=1.): x=max(0,min(1,(x-a)/(b-a))); return x*x*x*(x*(6*x-15)+10)
def lz(k,q,g,le,foco=None,ap=None): k.location=q; k.data.lens=le; aim(k,g); (setattr(k.data.dof,'use_dof',True),setattr(k.data.dof,'focus_distance',(Vector(foco)-Vector(q)).length),setattr(k.data.dof,'aperture_fstop',ap)) if foco is not None else None
def mx(a,b,u): return Vector(a)*(1-u)+Vector(b)*u
def L_(n,c,l,sz,col,p,r=0):
    a=area(n,Vector(c)+Vector(l),(0,0,0),sz,col,p); aim(a,c); a['rayo']=r; return a
# ---------- la corona ----------
def _corona():
    j=Jesus(poses.ecce(),raiz=(0,0,0)); j.melena(1900,24); j.barba(8000); j.corona(nsp=110); T=j.sangre_frente(11)
    for x in(-.09,.02,.10,-.14): 
        h=j.bvh.ray_cast(Vector((x,-.6,1.33+abs(x)*.25)),Vector((0,1,0)))[0]
        if h: T.append(j.reguero(h,.10+.15*j.rg.random(),.0030))
    j.cuerpo(T,2); cielo(calido=(.9,.33,.12),claro=.30); world((.03,.04,.06),.5); c=j.hw+np.array([0,0,.03])
    L_('k',c,(-.75,-.75,.65),(.35,.5),(.70,.83,1),6); L_('c',c,(.75,.55,.12),(.25,.7),(1,.50,.22),16); L_('b',c,(-.7,.65,.5),(.3,.7),(.55,.70,1),8); L_('f',c,(-.3,-.8,-.7),(.8,.8),(1,.66,.42),3.2)
    L_('R1',c,(1.0,-.75,1.1),(.2,.2),(.78,.86,1),75,1); L_('R2',c,(-.9,.9,.6),(.3,.6),(.78,.86,1),55,1); return j
def gancho():
    j=_corona(); k=cam(85); c=Vector(j.hw)+Vector((0,-.02,.035)); N=46
    def up(f): u=f/N; lz(k,mx(c+Vector((-.34,-.60,-.30)),c+Vector((-.27,-.50,-.24)),u),c+Vector((0,-.03,-.005)),62,c+Vector((-.03,-.09,0)),5.6)
    return dict(N=N,paso=[f for f in range(0,N,2)],rayo=True,up=up)
def corona():
    j=_corona(); k=cam(85); c=Vector(j.hw)+Vector((0,-.02,.03)); N=100
    # la gota nace en la espina más baja del frente
    e=min((e for e in j.espinas if e[0][1]<j.hw[1]-.10 and abs(e[0][0]-j.hw[0]+.03)<.05),key=lambda e:e[0][2]); p0=Vector(e[0]); m,nt,b=mat('Gota',(.040,.0006,.0009),.24,Coat_Weight=.35,Coat_Roughness=.16,IOR=1.36,Subsurface_Weight=.12)
    b.inputs['Subsurface Radius'].default_value=(1,.12,.08); b.inputs['Subsurface Scale'].default_value=.0015
    R=.0034; an=np.linspace(0,2.0,16); zc=-1.16*R*np.cos(an[-1]); rc=R*math.sin(an[-1]); q=np.linspace(0,1,10)[1:]
    g=pieza([(R*math.sin(a),-1.16*R*math.cos(a)) for a in an]+[(rc*(1-v)**1.5+.00035*v,zc+.0050*v) for v in q],40,m,p0,'Gota')
    for o in bpy.data.objects: # focos redondos (sin reflejos cuadrados) y poro más fino en el primer plano
        if o.type=='LIGHT' and (o.name[0] in 'fbc' or o.name.startswith('R1')): o.visible_glossy=False # el relleno no deja un disco en la gota
        if o.type=='LIGHT' and o.data.type=='AREA': o.data.shape='ELLIPSE' if o.data.shape in('RECTANGLE','ELLIPSE') else 'DISK'
    for m_ in bpy.data.materials:
        if m_.node_tree and 'iel' in m_.name:
            for n in m_.node_tree.nodes:
                if n.type=='BUMP': n.inputs['Strength'].default_value*=.4
    def up(f):
        t=f/FPS; u=sm(f/N,0,.95); lz(k,mx(c+Vector((.20,-.68,-.24)),p0+Vector((-.09,-.235,-.035)),u),mx(c+Vector((0,-.04,.02)),p0+Vector((0,0,-.004)),sm(f/N,.05,.8)),50+35*u,mx(c+Vector((.02,-.08,.03)),p0,sm(f/N,.1,.7)),4.5)
        cr=.25+.75*sm(t,.3,3.05); g.scale=(cr**.8,cr**.8,cr); z=max(0,t-3.12); g.location=p0+Vector((0,0,-(.0050+zc)*cr*.94-.55*z*z))
    return dict(N=90,paso=list(range(0,72,2))+list(range(72,90)),rayo=True,up=up)
# ---------- el vino ----------
def caliz():
    LL.clear(); mesa(3.0,1.6,-1.2,(.30,.23,.155)); bz=bronce(); vi=vino(); br=barro_(); fino(pieza(CALIZ,64,bz,(0,0,ZM+.002),'Caliz')); N=80; zv=ZM+.112
    n=150; nr=46; R=np.linspace(0,.0435,nr); th=np.arange(n)*2*np.pi/n; X=np.outer(R,np.cos(th)).ravel(); Y=np.outer(R,np.sin(th)).ravel(); F=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for a in range(nr-1) for i in range(n)]; su=obj('Vino',np.stack([X,Y,0*X],1),F,vi); su.location=(0,0,zv); cx,cy=.010,.004; D=np.hypot(X-cx,Y-cy)
    ns=36; ks=120; ch=obj('Chorro',np.zeros((ns*ks,3)),[(a*ns+i,a*ns+(i+1)%ns,(a+1)*ns+(i+1)%ns,(a+1)*ns+i) for a in range(ks-1) for i in range(ns)],vi); st=np.linspace(0,1,ks); an=np.arange(ns)*2*np.pi/ns; H=.24; gr=np.random.default_rng(4)
    jr=pieza([(0,0),(.05,0),(.085,.05),(.09,.12),(.05,.19),(.030,.215),(.031,.245),(.040,.262),(.036,.262),(.027,.245),(.024,.215),(0,.20)],64,br,(.10,.03,zv+.315),'Jarra',.02); jr.rotation_euler=(0,math.radians(-118),0); jr.location=(.285,.012,zv+.355)
    gs=[]
    for i in range(46): a=gr.random()*6.28; v=.10+.22*gr.random(); o=pieza([(0,-1)]+[(math.sin(q),-math.cos(q)) for q in np.linspace(.3,2.84,9)]+[(0,1)],16,vi,(0,0,-5),'Gt'); r=.0007+.0017*gr.random()**2; o.scale=(r,r,r); gs.append((o,a,v*.42,.45+.40*gr.random(),gr.random()*1.0))
    for x,y in((-.42,.55),(.35,.8),(-.12,1.15),(.62,1.3),(-.75,1.2),(.12,1.7),(-.35,1.75)): lampara((x,y,ZM),2.6,bz)
    pan((-.24,.23,ZM+.04),.10,.036,4,panm()); world((.010,.009,.010),1); sala_=area('fondo',(0,2.6,1.6),(0,0,0),(3,2),(1,.42,.16),14); aim(sala_,(0,0,1)); 
    c=Vector((0,0,zv)); L_('k',c,(-.55,.45,.45),(.25,.4),(1,.70,.40),5); L_('r',c,(.6,.35,.15),(.12,.5),(1,.55,.25),4); L_('f',c,(-.3,-.8,.5),(.6,.6),(1,.72,.5),2.2); k=cam(100); dt=.40  # cámara lenta
    def up(f):
        t=f/FPS; tt=t*dt; titila(t); d=D; ond=.0016*np.exp(-d/.018)*np.cos(d*520-tt*95)+.0009*np.exp(-d/.03)*np.cos(d*330-tt*70+1)+.0042*np.exp(-(d/.0062)**2)*-1+.0024*np.exp(-((d-.0098)/.0032)**2)*(1+.35*np.sin(7*np.arctan2(Y-cy,X-cx)+tt*20)); su.data.vertices.foreach_set('co',np.stack([X,Y,ond+.0009*np.sin(X*90+tt*30)],1).astype(np.float32).ravel()); su.data.update()
        z=H*(1-st); cxs=cx+.115*(1-np.sqrt(st))*(1-st)**.3*.62; r=.0062/(1+2.6*st)**.45; V=[]; ph=st*26-tt*60
        rr=r[:,None]*(1+.16*np.sin(2*an[None]+st[:,None]*9+tt*4)+.10*np.sin(ph[:,None])+.07*np.sin(3*an[None]-st[:,None]*31+tt*50)); P=np.stack([cxs[:,None]+rr*np.cos(an)[None],cy+rr*np.sin(an)[None]*.8+.0012*np.sin(st*17-tt*30)[:,None],np.repeat(z[:,None]-.001,ns,1)],-1); ch.location=(0,0,zv); ch.data.vertices.foreach_set('co',P.astype(np.float32).ravel()); ch.data.update()
        for o,a,v,vz,ph0 in gs:
            q=((tt*1.0+ph0*.30)%.30)/.30*.115; o.location=(cx+v*q*math.cos(a),cy+v*q*math.sin(a),zv+.004+vz*q-4.9*q*q) if q<.12 else (0,0,-5)
        u=sm(f/N,0,1); lz(k,mx((-.10,-.40,zv+.13),(-.16,-.55,zv+.085),u),mx((.004,0,zv+.012),(.0,0,zv+.018),u),70,(0,-.02,zv+.005),3.2)
    return dict(N=N,paso=list(range(N)),rayo=False,up=up)
# ---------- la cena ----------
def cena():
    j=cena_completa(); k=cam(40); N=138
    for m_ in bpy.data.materials: # pelo castaño oscuro neutro: a contraluz no se tiñe de rojo
        if m_.node_tree and 'Pelo' in m_.node_tree.nodes: h_=m_.node_tree.nodes['Pelo']; c_=h_.inputs['Base Color'].default_value; l_=(c_[0]+c_[1]+c_[2])/3; h_.inputs['Base Color'].default_value=(l_*1.12,l_*1.02,l_*.86,1); h_.inputs['Specular IOR Level'].default_value=.22
    vz=(.0,1.62,ZM+.13)
    L_('jk',(0,2.55,1.1),(-.7,-1.1,.8),(.5,.5),(1,.70,.42),24); L_('gen',(0,0,1.),(0,-3.5,2.2),(2,1),(1,.60,.34),24)
    def up(f):
        t=f/FPS; titila(t); u=sm(f/96,0,1); d=sm(f/N,.62,1.); p=mx((.10,-3.75,1.62),(.05,.35,1.30),u); q=mx((0,1.5,1.02),(0,2.45,1.13),sm(f/96)); p=mx(p,(.0,1.545,ZM+.30),d); q=mx(q,(0,1.62,ZM+.125),sm(f/N,.62,.90)); lz(k,p,q,35+13*u-4*d,mx((0,2.4,1.1),vz,sm(f/N,.64,.86)),4.)
    return dict(N=N,paso=list(range(0,N,2)),rayo=False,up=up)
# ---------- camino del Calvario ----------
def subida():
    z=np.load(A0+'tela_carga.npz'); raiz=np.load(A0+'raiz.npy'); F=[tuple(f) for f in z['f'].tolist()]; NN=len(raiz); N=116; r0=raiz[0]
    j=Jesus(poses.carga(0),raiz=raiz[0]); j.melena(1500,20,largo=.30); j.barba(4500); j.corona(); T=j.sangre_frente(11); o=j.cuerpo(T,2); H0=j.c.R['head'].copy(); h0=j.c.H['head'].copy()
    base=obj('Base',j.v,j.caras); q=base.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2; base.hide_render=True; e=bpy.data.objects.new('Cab',None); bpy.context.collection.objects.link(e)
    for ob in bpy.data.objects:
        if ob.name in('Melena','Barba','Corona','Espinas'): ob.parent=e
    te=tejido('Tunica',(.40,.33,.25),.8,.55,900); fi=Fino(F,z['t'].shape[1]); tu=obj('Tunica',fi(z['t'][0]),fi.F,te)
    # madero: cruce sobre el hombro derecho, cola arrastrando
    a=np.array([.10,.885,-.455]); a/=np.linalg.norm(a); b=np.array([-.62,-.30,.72]); b-=a*(a@b); b/=np.linalg.norm(b); n=np.cross(a,b); md=madera(); cr=bpy.data.objects.new('Cruz',None); bpy.context.collection.objects.link(cr)
    P,Fv=viga(3.35,.17,.13,1,420); P=tranf(P,b,n,a,-a*.62); o1=obj('Poste',P,Fv,md,0,dict(rest=P@np.array([b,n,a]).T)); P,Fv=viga(1.95,.15,.12,2,300); P=tranf(P,a,n,b,-b*.975); o2=obj('Trav',P,Fv,md,0,dict(rest=P@np.array([a,n,b]).T)); o1.parent=o2.parent=cr
    su,PS,h=suelo(30,620,2.6,3.1); fz=min(j.c.H['toe1-1.R'][2],j.c.H['foot.R'][2]-.06)
    su.location.z=fz-.045; ci,nt,mv=cielo(60,150,95,-9,0,.42,calido=(1,.36,.12)); mr=emis('RayoM',(.72,.80,1),26); rayo((9,48,52),(3,50,-2),4,.06,mr,7); rayo((-16,52,50),(-12,52,4),9,.045,mr,5); world((.03,.04,.06),.55); c=Vector((0,-.2,1.2))
    L_('k',c,(-2.6,-1.6,2.2),(1.2,1.2),(.62,.76,1),70); L_('c',c,(1.9,2.6,.9),(.8,1.6),(1,.46,.18),210); L_('b',c,(-2.4,2.6,2.0),(.8,1.6),(.50,.66,1),150); L_('f',c,(.3,-2.6,-.4),(1.5,1),(1,.62,.40),16); L_('R1',c,(3,5,4),(1,1),(.76,.85,1),2300,1); L_('R2',c,(-2.5,-2,3.5),(.7,.7),(.76,.85,1),420,1); k=cam(40)
    dg=bpy.context.evaluated_depsgraph_get
    def up(f):
        x=f/(N-1)*(NN-1); i=min(int(x),NN-2); w=x-i; u=x/(NN-1); rz=raiz[i]*(1-w)+raiz[i+1]*w; v=j.c.pose(poses.carga(u),raiz=rz); base.data.vertices.foreach_set('co',v.astype(np.float32).ravel()); base.data.update(); ev=base.evaluated_get(dg()).data; a_=np.empty(len(ev.vertices)*3,np.float32); ev.vertices.foreach_get('co',a_); o.data.vertices.foreach_set('co',a_); o.data.update()
        M=j.c.R['head']@H0.T; e.matrix_world=Matrix.Translation(Vector(j.c.H['head']))@Matrix(M.tolist()).to_4x4()@Matrix.Translation(-Vector(h0)); tv=z['t'][i]*(1-w)+z['t'][i+1]*w; tu.data.vertices.foreach_set('co',fi(tv).ravel()); tu.data.update()
        hb=(j.c.H['clavicle.R']+j.c.H['upperarm01.R'])/2; cr.location=Vector(hb)+Vector((-.045,.045,.135))+Vector((0,0,.006*math.sin(f*.12))); cr.rotation_euler=(.02*math.sin(u*3.1),.03*math.sin(u*3.1+1),0)
        s=f/N; y=rz[1]; lz(k,mx((-1.35,-3.3,.42),(-.75,-2.75,.62),sm(s)*.7+s*.3)+Vector((0,y,0)),Vector((.05,y+.05,1.27)),32,(0,y-.3,1.3),4)
    return dict(N=N,paso=list(range(0,N,2)),rayo=True,up=up)
# ---------- la cruz ----------
def ladron(x,y,sem,giro):
    from copy import deepcopy
    antes=set(bpy.data.objects); P=pose_cruz(); P['head']['r']=[((1,0,0),10+sem*3),((0,1,0),10 if sem%2 else -14)]; j=Jesus(P,semilla=sem,raiz=(0,0,Z0),forma={'nose/nose-hump-incr':.7,'macrodetails/caucasian-male-old':.3,'macrodetails/caucasian-male-young':.4}); j.melena(420,10,largo=.12); j.barba(900); j.cuerpo((),1); Q=np.load(A0+'pano.npz'); obj('PanoL',Q['v']+np.array((0,0,Z0)),[tuple(f) for f in Q['f'].tolist()],tejido('LinoL',(.20,.16,.12),.8,.6)); H=j.c.H; zb=H['wrist.L'][2]*.5+H['finger3-1.L'][2]*.5; md=madera('MadL',(.07,.045,.03)); yb=.075
    P_,F=viga(zb+.75,.18,.14,sem+3,160); P_=tranf(P_,(1,0,0),(0,1,0),(0,0,1),(0,yb+.07,-.6)); obj('PosteL',P_,F,md,0,dict(rest=P_)); P_,F=viga(1.95,.15,.12,sem+5,120); P_=tranf(P_,(0,0,1),(0,1,0),(1,0,0),(-.97,yb+.06,zb)); obj('TravL',P_,F,md,0,dict(rest=P_[:,[1,2,0]]))
    e=bpy.data.objects.new('EL',None); bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-antes-{e}: o.parent=e
    e.location=(x,y,-.12); e.rotation_euler.z=giro
def _calvario(lad=True):
    j=crucificado(1700,22,5500,2)
    if lad: ladron(-2.0,4.3,1,.12); ladron(2.0,4.7,2,-.12)
    suelo(30,700,1.7); ci,nt,mv=cielo(70,175,330,-12,0,.42,calido=(1,.34,.11)); world((.03,.04,.06),.5); c=Vector((0,0,Z0+1.05))
    L_('k',c,(-3.0,-3.0,3.0),(1.4,1.4),(.66,.79,1),210); L_('c',c,(2.6,3.0,1.0),(1,2.2),(1,.46,.18),330); L_('b',c,(-2.8,3.0,2.2),(1,2.2),(.50,.66,1),260); L_('f',c,(.5,-3,-1.4),(2,2),(1,.62,.38),34); L_('R1',c,(4,6,7),(1.2,1.2),(.76,.85,1),5200,1); L_('R2',c,(-3.5,-3,4),(.8,.8),(.76,.85,1),900,1); return j
def cruz():
    j=_calvario(); mr=emis('RayoM',(.72,.80,1),26); rayo((13,60,72),(7,62,-3),2,.075,mr,8); rayo((-20,62,66),(-15,62,2),6,.055,mr,6); k=cam(40); N=164; hw=Vector(j.hw)+Vector((0,-.02,.03)); pf=Vector(j.pf)
    pr=Vector(j.pal['R']); K=[(0,pr+Vector((-.20,-.60,-.10)),pr+Vector((.02,0,.0)),62),(34,pr+Vector((-.10,-.66,-.10)),pr+Vector((.06,0,0)),60),(80,hw+Vector((-.42,-1.02,-.20)),hw+Vector((0,.0,-.02)),58),(108,hw+Vector((-.45,-1.25,-.35)),hw+Vector((0,.02,-.05)),50),(N,Vector((-.75,-9.2,.80)),Vector((0,.3,2.35)),38)]
    def up(f):
        for (a,p,q,l),(b,p2,q2,l2) in zip(K,K[1:]):
            if f<=b: break
        u=(f-a)/(b-a); u=u*u*(3-2*u) if b<N else sm(u)*.75+.25*u*u*(3-2*u); P=mx(p,p2,u); G=mx(q,q2,u); lz(k,P,G,l+(l2-l)*u,G,2.8+3*sm(f/N,.6,1))
    return dict(N=N,paso=list(range(0,N,2)),rayo=True,up=up)
# ---------- la gota en el charco: el reflejo pasa de la noche al amanecer ----------
def charco():
    j=_calvario(False); N=84; cu=[o for o in bpy.data.objects if o.name.split('.')[0] in('Cuerpo','Ojo','Melena','Barba','Corona','Espinas','Clavo','Pano')]
    for o in cu: o['noche']=1
    n=420; xs=np.linspace(-1.3,1.3,n); ys=np.linspace(-3.2,-.55,n); X,Y=np.meshgrid(xs,ys); X,Y=X.ravel(),Y.ravel(); m,nt,b=mat('Agua',(.004,.004,.005),.015,IOR=1.45,Specular_IOR_Level=1.); w=obj('Agua',np.stack([X,Y,0*X],1),[(a*n+i,a*n+i+1,(a+1)*n+i+1,(a+1)*n+i) for a in range(n-1) for i in range(n-1)],m); su=bpy.data.objects['Suelo']; zc=.055; w.location.z=zc
    v=np.empty(len(su.data.vertices)*3,np.float32); su.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); q=np.exp(-((v[:,0]/.72)**2+((v[:,1]+1.75)/.95)**2)**2); v[:,2]=v[:,2]*(1-.9*q)+(-.03)*q; near=np.exp(-((v[:,0]/2.2)**2+((v[:,1]+1.75)/2)**2)); v[:,2]=v[:,2]*(1-.35*near)+.05*near*(1-q); or_=np.clip((v[:,1]+1.02)/.36,0,1); v[:,2]+=.075*or_*or_*(3-2*or_)*np.exp(-(v[:,0]/1.9)**4)*np.clip((.9-v[:,1])/.8,0,1); su.data.vertices.foreach_set('co',v.ravel()); su.data.update()
    gx,gy=.0,-1.80; D=np.hypot(X-gx,Y-gy); mg,_,_=mat('GotaS',(.07,.0012,.0016),.10,Coat_Weight=.5); g=pieza([(0,-1)]+[(math.sin(a),-math.cos(a)) for a in np.linspace(.2,2.2,12)]+[(.4,1.0),(.15,1.5),(.02,1.9)],32,mg,(0,0,0),'GotaS'); g.scale=(.011,)*3; ci2,nt2,_=cielo(69,175,330,-12,0); ci2['alba']=1; ci2.data.materials.clear(); mm=bpy.data.materials.new('Albor'); mm.use_nodes=True; q=mm.node_tree; q.nodes.clear(); em=q.nodes.new('ShaderNodeEmission'); R=nd(q,'Attribute',attribute_name='plano').outputs['Vector']; sx=q.nodes.new('ShaderNodeSeparateXYZ'); q.links.new(R,sx.inputs[0]); q.links.new(mezcla(q,ramp(q,sx.outputs[2],8,70),(1,.52,.20),(1.25,1.0,.85)),em.inputs[0]); vv=q.nodes.new('ShaderNodeVectorMath'); vv.operation='DISTANCE'; q.links.new(R,vv.inputs[0]); vv.inputs[1].default_value=(0,0,34); q.links.new(math_(q,'ADD',.75,math_(q,'MULTIPLY',math_(q,'POWER',ramp(q,vv.outputs['Value'],0,44,1,0),2.),2.6)),em.inputs[1]); ou=q.nodes.new('ShaderNodeOutputMaterial'); q.links.new(em.outputs[0],ou.inputs[0]); ci2.data.materials.append(mm)
    for o in bpy.data.objects:
        if o.name=='Cielo': o.data.materials[0].node_tree.nodes['E'].inputs[1].default_value=6.
        if o.type=='LIGHT':
            o.visible_glossy=False
            if o.name.split('.')[0] in 'kf': o.data.energy*=.35; L_('A1',(0,0,1.5),(1.5,8,3),(3,3),(1,.72,.42),420,2).visible_glossy=False; L_('A2',(0,-1,.5),(-3,-4,5),(3,3),(1,.85,.70),60,2).visible_glossy=False; k=cam(40); T0=.95; rg_=np.random.default_rng(2); pr=[]
    def up(f):
        t=f/FPS; d=max(0,t-T0); g.location=(gx,gy,zc+.02+1.55*max(0,(T0-t))*(.35+.65*(T0-t)/T0)) if t<T0 else (0,0,-9); fr=.62*d; am=np.exp(-d*2.5-max(0,d-.70)*3.2)*min(1,d*9)
        z=.0050*am*np.cos((D-fr)*62)*np.exp(-((D-fr*.72)/(.05+.30*d))**2)+.012*np.exp(-(D/.045)**2)*math.sin(min(1,d/.45)*math.pi*1.0)*(1 if d<.45 else 0)*(1 if d>.12 else -1)
        for a in range(5): # lluvia fina en el charco
            pass
        z+=.00030*np.sin(X*23+t*2)*np.sin(Y*19-t*1.6)*(1-.75*sm(t,1.3,2.6)); w.data.vertices.foreach_set('co',np.stack([X,Y,z],1).astype(np.float32).ravel()); w.data.update()
        u=sm(t/3.5); lz(k,mx((.12,-3.15,.92),(.02,-3.10,.90),u),mx((0,-2.06,.05),(0,-2.04,.05),u),32)
    return dict(N=N,paso=list(range(N)),rayo='alba',up=up,T0=T0,imp=(gx,gy,zc),k=k)
# ---------- la tumba ----------
def tumba():
    N=128; m,nt,b=mat('Cueva',(.12,.085,.06),.8); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; n=nd(nt,'TexNoise',Scale=4,Detail=11,Roughness=.68); L(R,n.inputs['Vector']); L(mezcla(nt,ramp(nt,n.outputs[0],.36,.66),(.17,.12,.08),(.05,.036,.028)),b.inputs['Base Color']); bp=nd(nt,'Bump',Strength=.7,Distance=.03); L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    # cueva: tubo irregular; la pared del fondo tiene la boca
    na,nl=220,240; th=np.arange(na)*2*np.pi/na; ys=np.linspace(-5.2,2.0,nl); V=[]
    for y in ys: r=1.75; V.append(np.stack([r*1.05*np.sign(np.cos(th))*np.abs(np.cos(th))**.75,0*th+y,1.15+1.25*np.sign(np.sin(th))*np.abs(np.sin(th))**.7],1))
    V=np.concatenate(V); d=.22*fbm(V*1.15,5)+.10*(1-np.abs(fbm(V*2.6+9,4))*2); nn=V-np.array([0,0,1.15]); nn[:,1]=0; nn/=np.linalg.norm(nn,axis=1)[:,None]; V+=nn*d[:,None]*(.35+.65*(V[:,2]>.15))[:,None]; F=[(a*na+i,a*na+(i+1)%na,(a+1)*na+(i+1)%na,(a+1)*na+i) for a in range(nl-1) for i in range(na)]; obj('Cueva',V,F,m)
    rb=.86; cz=.95; nr=90; rs=rb*(1+np.linspace(0,1,nr)**1.5*3.2); P=np.concatenate([np.stack([r*np.cos(th),0*th+2.0,cz+r*np.sin(th)*1.05],1) for r in rs]); e_=.11*fbm(P*2.2,5); P[:,1]+=e_; rr=np.hypot(P[:,0],P[:,2]-cz); P[:na,1]+=.0; P2=P[:na].copy(); P2[:,1]+=.55; P=np.concatenate([P,P2]); F=[(a*na+i,(a+1)*na+i,(a+1)*na+(i+1)%na,a*na+(i+1)%na) for a in range(nr-1) for i in range(na)]+[(i,(i+1)%na,nr*na+(i+1)%na,nr*na+i) for i in range(na)]; obj('Boca',P,F,m)
    # piedra redonda, por fuera
    a=np.linspace(0,1,40); pr=[(1.18*q,-.19) for q in a[:-1]]+[(1.22,-.15),(1.24,-.05),(1.24,.05),(1.22,.15)]+[(1.18*q,.19) for q in a[::-1]]; V=np.array([(r*math.cos(t),z,r*math.sin(t)) for r,z in pr for t in th]); V+=(V/np.array([1.24,1.24,1.24]))*(.05*fbm(V*2.7+4,5))[:,None]; F=[(j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i) for j in range(len(pr)-1) for i in range(na)]; pi=obj('Piedra',V,F,m); pi.rotation_mode='XYZ'
    # banco de piedra con los lienzos doblados
    P,F=viga(2.3,.75,.5,60,150); P=tranf(P,(1,0,0),(0,0,1),(0,1,0),(-1.18,-1.7,.28)); obj('Lecho',P,F,m); lin=tejido('Sudario',(.72,.68,.60),.85,esc=420,suc=.1)
    for i in range(5): X,Y=np.meshgrid(np.linspace(-1,1,70),np.linspace(-1,1,70)); X,Y=X.ravel(),Y.ravel(); Z=.034*(1-np.maximum(np.abs(X),np.abs(Y))**10)+.010*fbm(np.stack([X*3,Y*3,0*X+i*3],1),4); q=np.stack([X*(.24-.012*i)+.02*np.sin(i*3),Y*(.34-.02*i),Z+i*.034],1); q=q@rot((0,0,1),6*math.sin(i*2.3)); obj('Lienzo',q+np.array([-1.02,.02,.545]),[(a_*70+k_,a_*70+k_+1,(a_+1)*70+k_+1,(a_+1)*70+k_) for a_ in range(69) for k_ in range(69)],lin)
    X,Y=np.meshgrid(np.linspace(0,1,60),np.linspace(0,1,160)); X,Y=X.ravel(),Y.ravel(); s_=Y*1.25; hz=np.where(s_<.42,.545+.02,.545+.02-(s_-.42)*.62); q=np.stack([-.98+np.where(s_<.42,s_*.75,.315+.05*np.sin(X*21)*np.clip((s_-.42)*4,0,1)+(s_-.42)*.10),-1.35+X*.62+.03*np.sin(s_*9),hz+.018*np.sin(X*17+s_*6)*np.clip(1-s_,.2,1)],1); obj('Sudario',q,[(a_*60+k_,a_*60+k_+1,(a_+1)*60+k_+1,(a_+1)*60+k_) for a_ in range(159) for k_ in range(59)],lin,1)
    # fuera: la luz y Él, de espaldas a ella
    P=poses.resucitado(); c0=Cuerpo(FORMA)
    for s in 'LR': gira_palma(c0,P,s,(0,-1,.1)); dedos(c0,P,s,(10,12,10))
    antes=set(bpy.data.objects); j=Jesus(P,ojos=False,forma={E_+'mouth-open':0},raiz=(0,0,0)); j.melena(1500,14,largo=.27,mojado=False); j.barba(4000); j.cuerpo((),2,mojada=.1); z=np.load(A0+'tela_r.npz'); fi=Fino(z['f'],z['t'].shape[1]); vt=np.array(fi(z['t'][-1])); h0=vt[:,2].min(); vt[:,2]=np.where(vt[:,2]<.95,.95-(.95-vt[:,2])*(.95-.035)/(.95-h0),vt[:,2]); print('bajo',h0); o=obj('TunicaR',vt,fi.F,tejido('Blanca',(.85,.82,.76),.85,esc=900,suc=.0)); e=bpy.data.objects.new('E',None); bpy.context.collection.objects.link(e)
    for ob in set(bpy.data.objects)-antes-{e}: ob.parent=e
    e.location=(0,4.75,.035); X,Y=np.meshgrid(np.linspace(-26,26,160),np.linspace(2.4,33,160)); G=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1); G[:,2]=.03+np.clip((G[:,1]-7)/14,0,1)**1.5*(1.1+1.7*fbm(G*.16+3,4))+.05*fbm(G*1.3,4)*np.clip((G[:,1]-3)/3,0,1); sl=obj('Fuera',G,[(a*160+i,a*160+i+1,(a+1)*160+i+1,(a+1)*160+i) for a in range(159) for i in range(159)],mat('TierraA',(.30,.21,.13),.9)[0])
    ci,nt2,_=cielo(34,90,60,-6,0,1.0); ci.data.materials.clear(); mm=bpy.data.materials.new('Alba'); mm.use_nodes=True; q=mm.node_tree; q.nodes.clear(); em=q.nodes.new('ShaderNodeEmission'); R=nd(q,'Attribute',attribute_name='plano').outputs['Vector']; v=q.nodes.new('ShaderNodeVectorMath'); v.operation='DISTANCE'; q.links.new(R,v.inputs[0]); v.inputs[1].default_value=(0,0,7.6); q.links.new(mezcla(q,ramp(q,v.outputs['Value'],0,17,1,0),(1.0,.36,.13),(1,.78,.46)),em.inputs[0]); q.links.new(math_(q,'ADD',.62,math_(q,'MULTIPLY',math_(q,'POWER',ramp(q,v.outputs['Value'],0,11,1,0),2.),6.5)),em.inputs[1]); ou=q.nodes.new('ShaderNodeOutputMaterial'); q.links.new(em.outputs[0],ou.inputs[0]); ci.data.materials.append(mm)
    sol=L_('Sol',(0,-1.5,.7),(0,11.5,2.2),(1.6,1.6),(1,.80,.55),3000); L_('int',(0,0,1),(.6,-4.4,1.0),(1,1),(.45,.58,.90),42); L_('rel',(0,4.75,1.2),(-1.5,-1.9,.7),(1,1),(1,.80,.58),75); world((.004,.005,.008),1); k=cam(35); de=viga
    def up(f):
        t=f/FPS; u=sm(t,.25,3.0); x=u*2.75; pi.location=(x,2.78,1.12+.012*math.sin(x*9)); pi.rotation_euler=(0,x/1.24,0); s=f/N; lz(k,mx((.42,-3.7,1.02),(.05,.55,1.10),sm(s,.12,1.)),mx((.05,2,1.0),(0,4.75,1.12),sm(s,0,.8)),30,(0,2+2.75*sm(s,.2,.6),1.1),5.6)
    return dict(N=N,paso=list(range(0,N,2)),rayo=False,up=up)
