from tunica import *
def pieza(perfil,n=48,m=None,loc=(0,0,0),nm='Torno',rug=0.,sem=0): # torno
    V=[];F=[]; g=np.random.default_rng(sem); f=g.random(4)*6
    for r,z in perfil: V+=[((r*(1+rug*math.sin(2*a+f[0])+rug*.5*math.sin(5*a+f[1]+z*40)))*math.cos(a),(r*(1+rug*math.sin(3*a+f[2])))*math.sin(a),z) for a in np.arange(n)*2*math.pi/n]
    k=len(perfil); F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]; o=obj(nm,V,F,m); o.location=loc; return o
CALIZ=[(0,.004),(.040,.003),(.043,0),(.045,.004),(.040,.010),(.022,.017),(.011,.026),(.0085,.040),(.0135,.047),(.014,.052),(.0085,.058),(.010,.066),(.024,.074),(.037,.088),(.0445,.108),(.047,.130),(.0478,.142),(.0465,.1435),(.0452,.142),(.0445,.130),(.042,.108),(.034,.090),(.018,.079),(0,.076)]
def fino(o,n=2): q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=n; return o
def bronce():
    m,nt,b=mat('Bronce',(.55,.36,.17),.28,Metallic=1.); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; n=nd(nt,'TexNoise',Scale=55,Detail=8,Roughness=.7); L(R,n.inputs['Vector']); L(mezcla(nt,ramp(nt,n.outputs[0],.42,.66),(.62,.42,.20),(.10,.065,.04)),b.inputs['Base Color']); L(ramp(nt,n.outputs[0],.35,.7,.16,.5),b.inputs['Roughness'])
    v=nd(nt,'TexVoronoi',Scale=170); L(R,v.inputs['Vector']); h=math_(nt,'ADD',v.outputs[0],math_(nt,'MULTIPLY',n.outputs[0],.6)); bp=nd(nt,'Bump',Strength=.25,Distance=.0012); L(h,bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def barro_(col=(.24,.12,.07)):
    m,nt,b=mat('Barro',col,.6); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; n=nd(nt,'TexNoise',Scale=35,Detail=9,Roughness=.7); L(R,n.inputs['Vector']); L(mezcla(nt,ramp(nt,n.outputs[0],.4,.7),col,tuple(x*.35 for x in col)),b.inputs['Base Color']); bp=nd(nt,'Bump',Strength=.4,Distance=.002); L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def vino():
    m,nt,b=mat('Vino',(.30,.004,.016),.04,Transmission_Weight=.55,IOR=1.35,Coat_Weight=.6,Coat_Roughness=.02); return m
def panm():
    m,nt,b=mat('Pan',(.42,.22,.09),.75,Subsurface_Weight=.12,Subsurface_Scale=.006); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; n=nd(nt,'TexNoise',Scale=22,Detail=9,Roughness=.7); L(R,n.inputs['Vector']); L(mezcla(nt,ramp(nt,n.outputs[0],.38,.68),(.60,.38,.18),(.16,.065,.022)),b.inputs['Base Color']); bp=nd(nt,'Bump',Strength=.7,Distance=.004); L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def pan(loc,r=.10,h=.032,sem=0,m=None,esc=1.):
    n=64;k=30; a=np.linspace(0,np.pi,k); t=np.linspace(0,2*np.pi,n,endpoint=False); V=np.array([(r*math.sin(p)**.6*math.cos(q),r*math.sin(p)**.6*math.sin(q),h*math.cos(p)) for p in a for q in t]); V*=(1+.09*fbm(V*18+sem*5,4))[:,None]; F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]; o=obj('Pan',V,[f[::-1] for f in F],m or panm()); o.location=loc; return o
LL=[]
def lampara(loc,p=2.2,m=None,vela=True):
    x,y,z=loc
    if vela:
        cm,nt,b=mat('Cera',(.75,.58,.36),.45,Subsurface_Weight=.6,Subsurface_Scale=.02); g=np.random.default_rng(int(abs(x*991+y*773))); h=.10+.09*g.random(); pieza([(0,0),(.016,0),(.0165,h*.5),(.0155,h),(.012,h+.002),(.006,h-.004),(0,h-.005)],28,cm,loc,'Vela',.03,3); pieza([(0,.001),(.045,0),(.05,.008),(.047,.010),(.02,.005),(0,.005)],32,m,loc,'Plato',.02); zt=z+h
    else:
        pieza([(0,0),(.04,0),(.055,.018),(.05,.034),(.02,.040),(0,.038)],36,m,loc,'Lucerna',.05); zt=z+.042
    f=pieza([(.0008,0),(.0035,.004),(.0052,.011),(.0042,.020),(.0022,.030),(.0002,.041)],16,emis('Llama',(1,.50,.14),38),(x,y,zt+.003),'Llama'); f.visible_shadow=False
    l=bpy.data.lights.new('L','POINT'); l.color=(1,.52,.20); l.energy=p; l.shadow_soft_size=.02; o=bpy.data.objects.new('L',l); o.location=(x,y,zt+.03); bpy.context.collection.objects.link(o); LL.append((o,f,p,len(LL)*2.3)); return o
def titila(t):
    for o,f,p,s in LL:
        k=1+.10*math.sin(9.1*t+s)+.07*math.sin(17.3*t+2*s)+.05*math.sin(29*t+3*s); o.data.energy=p*k; f.scale=(1,1,.85+.25*k); f.rotation_euler=(.10*math.sin(6*t+s),.10*math.sin(7.3*t+2*s),0)
def persona(q,loc,giro,espejo,col,sem,manto=None,forma=None,guias=420,largo=.13,hij=12,pelo_=(.03,.016,.009),ojos=.35,principal=False,raiz=(0,0,-.40)):
    antes=set(bpy.data.objects); P=poses.sentado(int(q[1])); c0=Cuerpo(FORMA)
    for s in 'LR': dedos(c0,P,s,(14,20,14))
    fo={E_+'eye-left-closure':ojos,E_+'eye-right-closure':ojos,E_+'mouth-open':0,**(forma or {})}; j=Jesus(P,ojos=False,forma=fo,semilla=sem,raiz=raiz); j.melena(guias,hij,largo=largo,mojado=False); j.barba(5000 if principal else 1600); j.cuerpo((),2 if principal else 1,mojada=.15)
    z=np.load(A0+f'tela_{q}.npz'); F=[tuple(f) for f in z['f'].tolist()]; T=z['t'][-1]; o=obj('Tunica',T,F,tejido('Tun%d'%sem,col,.85,esc=900))
    if principal: fi=Fino(F,len(T)); bpy.data.objects.remove(o); o=obj('Tunica',fi(T),fi.F,tejido('Tun%d'%sem,col,.85,esc=900)); o0=obj('Tmp',T,F)
    if manto is not None:
        V,_=patron(c0); u=V[:,2]-(1.02-(V[:,0])*1.55+.05*np.sin(V[:,0]*30)); m=(u>0)&(V[:,0]>-.16)&~((np.abs(V[:,0])>.40)); bf=[f for f in F if m[list(f)].all()]; us=np.unique(np.array(bf)); ix={a:b for b,a in enumerate(us)}; me=(o0 if principal else o).data; N_=np.empty(len(T)*3,np.float32); me.vertices.foreach_get('normal',N_); N_=N_.reshape(-1,3); ax=np.stack([0*V[:,0],0*V[:,0]-.02,V[:,2]],1); si=1 if ((V-ax)[np.abs(V[:,0])<.2]*N_[np.abs(V[:,0])<.2]).sum()>0 else -1; W=T+si*N_*(.014+.007*np.sin(u*95+3*np.sin(V[:,2]*9)))[:,None]
        o2=obj('Manto',W[us],[tuple(ix[a] for a in f) for f in bf],tejido('Man%d'%sem,manto,.85,esc=600))
        if principal: bpy.data.objects.remove(o2); fm_=Fino([[ix[a] for a in f] for f in bf],len(us)); o2=obj('Manto',fm_(W[us]),fm_.F,tejido('Man%d'%sem,manto,.85,esc=600))
    if principal: bpy.data.objects.remove(o0)
    for ob in bpy.data.objects:
        if ob.name=='Barba' or ob.name.startswith(('Barba','Melena')):
            for m in ob.data.materials: n_=m.node_tree.nodes['Pelo'].inputs; n_['Base Color'].default_value=(*pelo_,1) if ob not in antes else n_['Base Color'].default_value; n_['Roughness'].default_value=.5
    e=bpy.data.objects.new('E',None); bpy.context.collection.objects.link(e)
    for ob in set(bpy.data.objects)-antes-{e}: ob.parent=e
    e.location=loc; e.rotation_euler.z=giro; e.scale=(-1 if espejo else 1,1,1)
    if not principal: j=None; import gc,ctypes; gc.collect(); ctypes.CDLL('libc.so.6').malloc_trim(0)
    return j,e
ZM=.70
def mesa(L=5.0,A=1.05,y0=-2.7,col=(.62,.55,.44)):
    # mantel de lino con caída y pliegues
    nx,ny=150,420; xs=np.linspace(-A/2-.30,A/2+.30,nx); ys=np.linspace(y0-.28,y0+L+.28,ny); X,Y=np.meshgrid(xs,ys); dx=np.clip(np.abs(X)-A/2,0,1); dy=np.maximum(np.clip(y0-Y,0,1),np.clip(Y-y0-L,0,1)); d=np.maximum(dx,dy); P=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1); n=fbm(P*np.array([5,5,1]),4).reshape(X.shape); s=np.sign(X)
    Z=ZM-np.clip(d-.012,0,1)*.985+.0035*n*(d<.01); fr=np.clip(d/.25,0,1)*(.030*np.sin(Y*21+3*np.sin(Y*3.1))+.02*n); Xp=np.where(dx>0,s*(A/2+.02+np.clip(dx,0,.02)+fr),X); fr2=np.clip(dy/.25,0,1)*(.03*np.sin(X*24+2*np.sin(X*5))); Yp=np.where((dy>0)&(dy>=dx),np.where(Y<y0,y0-.02-fr2,y0+L+.02+fr2),Y)
    Z+=.002*np.sin(Y*2*np.pi/.42)**40; V=np.stack([Xp.ravel(),Yp.ravel(),Z.ravel()],1); F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]; return obj('Mantel',V,F,tejido('Mantel',col,.85,esc=520,suc=.25))
def sala():
    m,nt,b=mat('Piedra',(.17,.13,.095),.85); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; n=nd(nt,'TexNoise',Scale=3,Detail=10,Roughness=.68); L(R,n.inputs['Vector']); n2=nd(nt,'TexNoise',Scale=30,Detail=8,Roughness=.7); L(R,n2.inputs['Vector']); L(mezcla(nt,ramp(nt,n.outputs[0],.35,.68),(.24,.18,.125),(.075,.055,.042)),b.inputs['Base Color']); h=math_(nt,'ADD',math_(nt,'MULTIPLY',n.outputs[0],3),n2.outputs[0]); bp=nd(nt,'Bump',Strength=.7,Distance=.02); L(h,bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    W,Y0,Y1,H=2.7,-5.5,3.9,3.6; obj('SueloS',[(-W,Y0,0),(W,Y0,0),(W,Y1,0),(-W,Y1,0)],[(0,1,2,3)],m); obj('ParedI',[(-W,Y0,0),(-W,Y1,0),(-W,Y1,H),(-W,Y0,H)],[(0,1,2,3)],m); obj('ParedD',[(W,Y0,0),(W,Y1,0),(W,Y1,H),(W,Y0,H)],[(0,1,2,3)],m)
    # fondo con arco abierto a la noche
    a=.62; z0,zc=.95,2.05; th=np.linspace(0,np.pi,33); arc=[(a*math.cos(t),zc+a*math.sin(t)) for t in th]; V=[];F=[]
    out=[(W,z0)]+[(W if t<np.pi/4 else W*math.cos(t)/math.sin(t) if t<3*np.pi/4 else -W,(zc+min(W*math.tan(t),H-zc) if t<np.pi/4 else H if t<3*np.pi/4 else zc+min(-W*math.tan(t),H-zc))) for t in th]
    inn=[(a,z0)]+arc+[(-a,z0)]; out=out+[(-W,z0)]
    for d in(0,.55): V+=[(x,Y1+d,z) for x,z in inn]
    k=len(inn); F=[(i,i+1,i+1+k,i+k) for i in range(k-1)]; j=len(V); V+=[(x,Y1,z) for x,z in out]; F+=[(i,i+1,j+i+1,j+i) for i in range(k-1)]; j=len(V); V+=[(-W,Y1,0),(W,Y1,0),(W,Y1,z0),(-W,Y1,z0),(a,Y1,z0),(-a,Y1,z0),(a,Y1+.55,z0),(-a,Y1+.55,z0)]; F+=[(j,j+1,j+2,j+3),(j+4,j+5,j+7,j+6)]; o=obj('Fondo',V,F,m); o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
    md=madera('Viga',(.075,.045,.028))
    for i,y in enumerate(np.arange(-3.2,3.9,1.15)): P,F=viga(5.4,.24,.26,20+i,60); P=tranf(P,(0,0,1),(0,1,0),(1,0,0),(-2.7,y,3.3)); obj('VigaT',P,F,md,0,dict(rest=P[:,[1,2,0]]))
    obj('Techo',[(-W,Y0,H-.12),(W,Y0,H-.12),(W,Y1,H-.12),(-W,Y1,H-.12)],[(0,1,2,3)],madera('TechoM',(.04,.026,.017)))
    s=obj('Noche',[(-6,9,-1),(6,9,-1),(6,9,8),(-6,9,8)],[(0,1,2,3)]); mm=bpy.data.materials.new('Noche'); mm.use_nodes=True; nt=mm.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); R=nd(nt,'TexCoord').outputs['Object']; sx=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(R,sx.inputs[0]); nt.links.new(mezcla(nt,ramp(nt,sx.outputs[2],1.0,3.6),(.95,.40,.13),(.045,.085,.22)),e.inputs[0]); e.inputs[1].default_value=1.1; ou=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],ou.inputs[0]); s.data.materials.append(mm)
    l=area('Ventana',(0,Y1+.9,2.2),(0,0,0),(1.3,1.9),(.75,.62,.60),50); aim(l,(0,0,1.0))
def cena_completa(lig=False):
    LL.clear(); mesa(); sala(); br=barro_(); bz=bronce(); pm=panm(); vi=vino(); g=np.random.default_rng(8)
    j,e=persona('s0',(0,2.62,0),0,False,(.30,.040,.032),3,manto=(.030,.060,.19),guias=1300,hij=14,largo=.27,ojos=.72,pelo_=(.035,.017,.009),principal=True)
    cols=[(.20,.15,.10),(.10,.13,.10),(.28,.20,.11),(.16,.085,.06),(.09,.10,.14),(.24,.21,.17),(.14,.12,.06),(.20,.10,.05),(.11,.075,.09),(.26,.24,.20),(.12,.15,.17),(.17,.13,.11)]
    pel=[(.03,.016,.009),(.012,.008,.006),(.06,.03,.014),(.20,.18,.16),(.02,.012,.008),(.09,.045,.02),(.30,.28,.26),(.03,.018,.01),(.015,.01,.008),(.05,.025,.012),(.12,.10,.085),(.03,.016,.009)]
    var=['s3','s1','s2','s4','s1','s3','s2','s4','s1','s3','s4','s2']; ys=[1.95,1.22,.46,-.32,-1.12,-1.95]
    fm=[{'nose/nose-hump-incr':.8},{'head/head-square':.6},{'macrodetails/caucasian-male-old':.5,'macrodetails/caucasian-male-young':.2},{'head/head-fat-incr':.6,'head/head-fat-decr':0},{'macrodetails/african-male-young':.4,'macrodetails/caucasian-male-young':.4},{'chin/chin-width-incr':.6}]
    M=[]
    for i in range(12):
        lado=-1 if i<6 else 1; y=ys[i%6]+g.normal()*.03; q=var[i]; f=dict(fm[(i*5+1)%6]); 
        _,ee=persona(q,(lado*.92,y,0),math.pi/2 if lado<0 else -math.pi/2,lado>0,cols[i],20+i,manto=cols[(i+5)%12] if i%2 else None,forma=f,guias=420,largo=.10+.13*g.random(),pelo_=pel[i],ojos=.3); M.append(ee)
    md=madera('Banco',(.10,.06,.035))
    for x in(-1.02,1.02): P,F=viga(4.6,.34,.06,40,90); P=tranf(P,(1,0,0),(0,0,1),(0,1,0),(x,-2.35,.43)); obj('Banco',P,F,md,0,dict(rest=P[:,[0,2,1]]))
    mm_=sum(np.array(j.c.H[f'finger{k}-2.{q}']) for k in(2,3) for q in 'LR')/4+np.array([0,2.62,0]); an_=np.linalg.norm(j.c.H['finger2-2.L']-j.c.H['finger2-2.R'])/2; print('pan',mm_,an_); bp_=pan(tuple(mm_+np.array([0,-.005,.0])),max(.07,an_*1.02),.034,1,pm); bp_.rotation_euler.x=.35                                                # el pan entre sus manos
    fino(pieza(CALIZ,64,bz,(.0,1.62,ZM+.002),'Caliz')); pieza([(0,.128),(.02,.128),(.0445,.1285)],48,vi,(.0,1.62,ZM+.002),'VinoC')
    for k,(x,y) in enumerate(((-.25,1.45),(.27,1.30),(-.18,.62),(.22,.30),(-.24,-.42),(.20,-.85),(-.15,-1.55))): lampara((x,y,ZM+.003),1.9,bz)
    vs=[(0,.002),(.030,0),(.036,.02),(.038,.07),(.041,.085),(.038,.085),(.034,.07),(.03,.02),(0,.012)]
    for i in range(12):
        s=-1 if i<6 else 1; y=ys[i%6]; pieza(vs,36,br,(s*.33+g.normal()*.02,y-.17+g.normal()*.03,ZM+.003),'Vaso',.03,i); pieza([(0,.004),(.08,.004),(.10,.016),(.103,.016),(.085,0),(0,0)],44,br,(s*.36,y+.05,ZM+.003),'Plato',.02,i)
        if i%2==0: pan((s*.34,y+.06,ZM+.045),.062,.026,i+3,pm)
    for y in(.95,-.1,-1.25): pan((g.normal()*.05,y,ZM+.034),.115,.036,int(y*10)+30,pm)
    pieza([(0,0),(.055,0),(.085,.05),(.088,.11),(.055,.17),(.034,.20),(.036,.235),(.045,.25),(.040,.25),(.03,.23),(0,.20)],48,br,(.05,-.55,ZM+.003),'Jarra',.02)
    world((.012,.012,.02),1); return j
