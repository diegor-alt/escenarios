# el huerto al amanecer, fuera del sepulcro: tierra y piedras, hierba y anémonas a contraluz, olivos, colinas con bancales, murallas y cielo
from gruta import *
def fuera(x,y): # altura del terreno
    x,y=np.asarray(x,float).ravel(),np.asarray(y,float).ravel(); Q=np.stack([x,y,0*x],1); se=np.exp(-((x+.05*np.sin(y*.6))/.95)**4)*(1-.6*ss(y,7,14)); le=ss(np.hypot(x,(y-3)*.6),1.2,5.)
    cr=1-np.sqrt(fbm(Q*.55+13.3,5)**2+.004)*2.0; h=(.17*cr*le+.10*fbm(Q*.42+4,4)*le+.030*fbm(Q*1.9+4.7,4))*(1-.75*se)+.012*(1-np.sqrt(fbm(Q*4.3+8.1,4)**2+.012)*2.2)+.010*fbm(Q*10+2.2,4)+.004*fbm(Q*33,3)
    pisa=np.exp(-((x/.46)**2+((y-3.93)/.40)**2)**2); h=h*(1-pisa)+pisa*(.004+.006*fbm(Q*7+1.3,4)+.0025*fbm(Q*31,3)) # tierra pisada donde está Él
    return .02+h+.10*ss(np.abs(x),1.2,4.)*ss(y,2.5,4)-ss(y,9.,34.)*1.9 # el huerto baja hacia el valle
def tierra():
    m,nt,b=mat('TierraH',(.30,.21,.13),.92,Specular_IOR_Level=.2); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; no=lambda s,d=8,r=.62:(lambda n:(L(R,n.inputs['Vector']),n.outputs[0])[1])(nd(nt,'TexNoise',Scale=s,Detail=d,Roughness=r))
    c=mezcla(nt,ramp(nt,no(.9),.38,.62),(.20,.135,.080),(.36,.265,.170)); c=mezcla(nt,ramp(nt,no(9),.48,.70,0,.6),c,(.46,.37,.26)); c=mezcla(nt,ramp(nt,no(60,5),.52,.72,0,.6),c,(.13,.088,.055)); L(c,b.inputs['Base Color']); bp=nd(nt,'Bump',Strength=.8,Distance=.010); L(math_(nt,'ADD',no(38,7),math_(nt,'MULTIPLY',no(170,4),.45)),bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def hoja(nm,haz,enves,tr=.45,bri=.5): # hoja fina: distinto color por cada cara y deja pasar la luz
    m=bpy.data.materials.new(nm); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; ge=nt.nodes.new('ShaderNodeNewGeometry'); at=nd(nt,'Attribute',attribute_name='tono').outputs['Fac']; c=mezcla(nt,ge.outputs['Backfacing'],haz,enves); c=mezcla(nt,at,c,mezcla(nt,ge.outputs['Backfacing'],tuple(x*.45 for x in haz),tuple(x*.6 for x in enves))); L(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=bri; t=nt.nodes.new('ShaderNodeBsdfTranslucent'); L(mezcla(nt,.55,c,(haz[0]*3.2,haz[1]*2.6,haz[2]*.9)),t.inputs[0]); x=nt.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=tr; L(b.outputs[0],x.inputs[1]); L(t.outputs[0],x.inputs[2]); L(x.outputs[0],nt.nodes['Material Output'].inputs[0]); return m
def briznas(g,n,pos,alto,col,seco,nm,r=.0013): # hierba como cabellos
    x,y=pos(g,n); n=len(x); z=fuera(x,y); K=7; t=np.linspace(0,1,K); a=g.random(n)*6.283; inc=.18+.75*g.random(n)**1.4; H=alto*(.35+.9*g.random(n)**1.3); d=np.stack([np.cos(a),np.sin(a)],1); hor=(inc[:,None]*t**1.8*H[:,None]); P=np.zeros((n,K,3)); P[...,0]=x[:,None]+d[:,:1]*hor; P[...,1]=y[:,None]+d[:,1:]*hor; P[...,2]=z[:,None]-.01+H[:,None]*(t-.38*inc[:,None]*t**2.4)
    hc=bpy.data.hair_curves.new(nm); hc.add_curves([K]*n); hc.points.foreach_set('position',P.astype(np.float32).ravel()); hc.points.foreach_set('radius',(r*(.7+.7*g.random(n))[:,None]*np.r_[1,.95,.86,.72,.52,.3,.06][None]).astype(np.float32).ravel()); at=hc.attributes.new('tono','FLOAT','CURVE'); at.data.foreach_set('value',g.random(n).astype(np.float32))
    m=bpy.data.materials.new(nm); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links.new; q=nd(nt,'Attribute',attribute_name='tono').outputs['Fac']; c=mezcla(nt,ramp(nt,q,.35,.75),col,seco); d1=nt.nodes.new('ShaderNodeBsdfDiffuse'); L(c,d1.inputs[0]); t1=nt.nodes.new('ShaderNodeBsdfTranslucent'); L(mezcla(nt,.5,c,(.75,.70,.22)),t1.inputs[0]); x_=nt.nodes.new('ShaderNodeMixShader'); x_.inputs[0].default_value=.55; L(d1.outputs[0],x_.inputs[1]); L(t1.outputs[0],x_.inputs[2]); o=nt.nodes.new('ShaderNodeOutputMaterial'); L(x_.outputs[0],o.inputs[0]); hc.materials.append(m); ob=bpy.data.objects.new(nm,hc); bpy.context.collection.objects.link(ob); ob['P0']=1; return ob
def flores(g,n,pos,colores): # anémonas: seis pétalos cóncavos y botón oscuro
    x,y=pos(g,n); n=len(x); z=fuera(x,y); VV=[];FF=[];TT=[]; k=0; u=np.linspace(0,1,6); w=np.linspace(-1,1,5); U,W=np.meshgrid(u,w,indexing='ij'); an=.62*np.sin(np.pi*np.clip(U*.86+.10,0,1))**.8; pe=np.stack([U.ravel(),(W*an).ravel(),(.55*U**1.6+.16*W**2*U).ravel()],1); fp=cuad(5,6); VT=[];FT=[]; kt=0
    for a in range(n):
        H=.10+.13*g.random(); s=.017+.010*g.random(); inc=g.normal(size=2)*.22; top=np.array([x[a]+inc[0]*H,y[a]+inc[1]*H,z[a]+H]); M=np.array((Quaternion((1,0,0),-inc[1]+g.normal()*.3)@Quaternion((0,1,0),inc[0]+g.normal()*.3)).to_matrix()); ab=.75+.5*g.random()
        for q in range(6): b=q*math.pi/3+.3*(q%2); R=np.array([[math.cos(b),-math.sin(b),0],[math.sin(b),math.cos(b),0],[0,0,1]]); V=(pe*np.array([1,.85,ab])*s*2.1)@R.T; V[:,2]+=.001*(q%2); VV.append(V@M.T+top); FF.append(fp+k); TT.append(np.full(len(V),a%len(colores)/max(1,len(colores)-1)*.999)); k+=len(V)
        c=np.stack([np.linspace(x[a],top[0],6),np.linspace(y[a],top[1],6),np.linspace(z[a]-.01,top[2],6)],1); an2=np.arange(5)*2*np.pi/5; VT.append((c[:,None]+np.stack([np.cos(an2),np.sin(an2),0*an2],1)[None]*.0014).reshape(-1,3)); FT.append(cuad(5,6,True)+kt); kt+=30
    m=hoja('Petalo',colores[0],colores[0],.5,.5); nt=m.node_tree; b=nt.nodes['Principled BSDF']; at=nd(nt,'Attribute',attribute_name='tono').outputs['Fac']; c=mezcla(nt,ramp(nt,at,.3,.6),colores[0],colores[-1]); nt.links.new(c,b.inputs['Base Color']); [nt.links.new(c,q.inputs[0]) for q in nt.nodes if q.type=='BSDF_TRANSLUCENT']
    malla('Flores',np.concatenate(VV),np.concatenate(FF),m,dict(tono=np.concatenate(TT))); malla('Tallos',np.concatenate(VT),np.concatenate(FT),hoja('Tallo',(.10,.15,.05),(.10,.15,.05)))
def corteza():
    m,nt,b=mat('Corteza',(.16,.12,.085),.9); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; mp=nd(nt,'Mapping'); mp.inputs['Scale'].default_value=(1,1,.22); L(R,mp.inputs[0]); n=nd(nt,'TexNoise',Scale=26,Detail=9,Roughness=.68,Distortion=.5); L(mp.outputs[0],n.inputs['Vector']); L(mezcla(nt,ramp(nt,n.outputs[0],.38,.64),(.045,.032,.022),(.27,.215,.155)),b.inputs['Base Color']); bp=nd(nt,'Bump',Strength=.9,Distance=.018); L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def olivo(x,y,esc,sem,mt,mh,hojas=12): # tronco retorcido fundido con sus ramas (campo de distancias), ramas finas y hojas de verdad
    from skimage.measure import marching_cubes
    g=np.random.default_rng(sem); z=float(fuera([x],[y])[0]); SE=[]; PU=[]; u_=lambda v:v/(np.linalg.norm(v)+1e-9)
    LON=(1.15,1.25,.85,.55,.34); RA=(.17,.088,.040,.015,.0055); PASO=(.16,.13,.10,.07,.045); SUB=(.12,.07,.03,-.02,-.06); HI=(4,5,5,4,0)
    def rama(p,d,l,r,niv):
        n=max(4,int(l/PASO[niv])); C=[p]; RR=[r]
        for i in range(n):
            d=u_(d+g.normal(size=3)*(.17,.20,.20,.17,.14)[niv]+np.array([0,0,SUB[niv]])); p=p+d*l/n; C.append(p); RR.append(r*(1-.50*(i+1)/n))
            if niv>=3: PU.append((p,d))
        SE.append((np.array(C),np.array(RR),niv)); f0=g.random()*6.28
        for k in range(HI[niv]):
            t=(.80+.20*g.random()) if niv==0 else .30+.70*(k+g.random())/HI[niv]; q=t*n; a_=min(int(q),n-1); b=C[a_]+(C[a_+1]-C[a_])*(q-a_); e=u_(C[a_+1]-C[a_]); w=u_(np.cross(e,[.3,.2,1.] if abs(e[2])<.8 else [1.,.1,0])); w2=np.cross(e,w); fi=f0+k*2.4+g.normal()*.3; an=math.radians(g.uniform(34,62)); rama(b,u_(e*math.cos(an)+(w*math.cos(fi)+w2*math.sin(fi))*math.sin(an)),LON[niv+1]*g.uniform(.70,1.25),min(RA[niv+1],RR[a_]*.8)*g.uniform(.85,1.1),niv+1)
    rama(np.array([0.,0,-.12]),u_(np.array([g.normal()*.22,g.normal()*.22,1.])),LON[0],RA[0],0)
    gr=[SE_ for SE_ in SE if SE_[2]<2]; al=np.concatenate([c for c,_,_ in gr]); lo=al.min(0)-.32; hi=al.max(0)+.32; h=.028; ax=[np.arange(lo[k],hi[k],h) for k in range(3)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3); D=np.full(len(G),9.)
    for C,RR,niv in gr:
        for a in range(len(C)-1):
            d=C[a+1]-C[a]; t=np.clip((G-C[a])@d/(d@d),0,1); q=np.linalg.norm(G-C[a]-t[:,None]*d,axis=1)-(RR[a]*(1-t)+RR[a+1]*t); k_=.075 if niv==0 else .045; w=np.clip(.5+.5*(D-q)/k_,0,1); D=D*(1-w)+q*w-k_*w*(1-w)
    an=np.arctan2(G[:,1],G[:,0]); ba=np.exp(-np.clip(G[:,2]+.10,0,9)/.16); tr=np.exp(-np.clip(np.hypot(G[:,0],G[:,1])-.35,0,9)/.12)*(1-ss(G[:,2],.9,1.5)); D=D-.085*ba-tr*(.026*np.sin(3*an+G[:,2]*4.2+sem)+.016*np.sin(7*an-G[:,2]*5.5))-.030*fbm(G*np.array([7,7,2.4])+sem,4)
    V,F,_,_=marching_cubes(D.reshape([len(a) for a in ax]),0,spacing=(h,)*3); V+=lo; e=bpy.data.objects.new('Olivo',None); bpy.context.collection.objects.link(e); o2=malla('Tronco',V,F[:,::-1],mt)
    cu=bpy.data.curves.new('Ramas','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=1; cu.materials.append(mt)
    for C,RR,niv in SE:
        if niv<1: continue
        s=cu.splines.new('POLY'); s.points.add(len(C)-1); s.points.foreach_set('co',np.c_[C,np.ones(len(C))].astype(np.float32).ravel()); s.points.foreach_set('radius',np.maximum(.0016,RR).astype(np.float32))
    o1=bpy.data.objects.new('Ramas',cu); bpy.context.collection.objects.link(o1); n=len(PU)*hojas; pi=np.array([q[0] for q in PU]).repeat(hojas,0); di=np.array([q[1] for q in PU]).repeat(hojas,0); pi=pi-di*(g.random(n)*.06)[:,None]; a=np.cross(di,g.normal(size=(n,3))); a/=np.linalg.norm(a,axis=1)[:,None]; an=np.radians(g.uniform(20,70,n)); f=di*np.cos(an)[:,None]+a*np.sin(an)[:,None]+np.array([0,0,-.12]); f/=np.linalg.norm(f,axis=1)[:,None]; s=np.cross(f,g.normal(size=(n,3))); s/=np.linalg.norm(s,axis=1)[:,None]; le=(.058+.040*g.random(n))[:,None]; an_=le*.175
    V=np.stack([pi,pi+f*le*.45+s*an_*.5,pi+f*le,pi+f*le*.45-s*an_*.5],1).reshape(-1,3); F=np.arange(n*4).reshape(-1,4); o3=malla('Hojas',V,F,mh,dict(tono=g.random(n).repeat(4))); print('olivo',len(SE),'ramas',n,'hojas',flush=True)
    for o in(o1,o2,o3): o.parent=e
    e.location=(x,y,z-.02); e.scale=(esc,)*3; e.rotation_euler.z=g.random()*6.28; return e
SOL=(.0,46.,8.0) # dónde sale el sol, detrás de Él
def lejos(nm,col,bruma,k): # material de paisaje lejano: color + bruma encendida por el sol
    m,nt,b=mat(nm,col,.95,Specular_IOR_Level=.05); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; n=nd(nt,'TexNoise',Scale=1.6,Detail=9,Roughness=.66); L(R,n.inputs['Vector']); L(mezcla(nt,ramp(nt,n.outputs[0],.38,.64),tuple(x*.5 for x in col),tuple(x*1.3 for x in col)),b.inputs['Base Color']); ge=nt.nodes.new('ShaderNodeNewGeometry'); v=nt.nodes.new('ShaderNodeVectorMath'); v.operation='DISTANCE'; L(ge.outputs['Position'],v.inputs[0]); v.inputs[1].default_value=SOL; w=ramp(nt,v.outputs['Value'],2,34,1,0); e=nt.nodes.new('ShaderNodeEmission'); L(mezcla(nt,w,(.40,.27,.25),(1.,.56,.27)),e.inputs[0]); L(math_(nt,'MULTIPLY',math_(nt,'ADD',.30,math_(nt,'MULTIPLY',w,1.5)),k),e.inputs[1]); x=nt.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=bruma; L(b.outputs[0],x.inputs[1]); L(e.outputs[0],x.inputs[2]); L(x.outputs[0],nt.nodes['Material Output'].inputs[0]); return m
def colinas():
    for nm,R,h0,h1,br,col,sem,ks in(('Colina3',68,2.6,2.8,.90,(.10,.085,.08),3,.74),('Colina2',42,-.55,1.1,.70,(.11,.095,.065),7,.52),('Colina1',30,-1.5,1.0,.45,(.12,.105,.060),12,.40)):
        a=np.linspace(-1.1,1.1,900); u=np.linspace(0,1,70); A,U=np.meshgrid(a,u); Q=np.stack([A.ravel()*R*.13+sem,U.ravel()*.8,0*A.ravel()],1); cre=h0+h1*(fbm(np.stack([a*R*.075+sem,0*a+sem,0*a],1),5)*1.1+.35)*(.55+.9*np.abs(np.sin(a*1.9+sem)))
        H=np.tile(cre,70)*U.ravel()+(1-U.ravel())*-6+.25*fbm(Q*4,4)*U.ravel()*(1-U.ravel())*4; r=R-9*(1-U.ravel()); malla(nm,np.stack([r*np.sin(A.ravel()),r*np.cos(A.ravel()),H],1),cuad(900,70),lejos(nm,col,br,ks))
    X=a*50.6; on=.16*np.sin(X*.19+1)+.09*np.sin(X*.47+2); cre=.85+.46+on+.05*fbm(np.stack([X*.8,0*a+3,0*a],1),4); H=np.tile(cre,70)*U.ravel()+(1-U.ravel())*-6+.20*fbm(Q*4+9,4)*U.ravel()*(1-U.ravel())*4; r=50.6-9*(1-U.ravel()); malla('LomaCiudad',np.stack([r*np.sin(A.ravel()),r*np.cos(A.ravel()),H],1),cuad(900,70),lejos('LomaCiudad',(.11,.095,.065),.76,.66)) # la muralla se asienta en su loma
    o=ciudad(); o.scale=(1.,1.,1.); o.location=(0,0,.85); o.data.materials.clear(); o.data.materials.append(lejos('Ciudad2',(.12,.085,.060),.70,.46)); return o
def alba(k=1.): # cielo del amanecer con nubes altas encendidas por debajo
    R=80; an=np.linspace(-1.5,1.5,60); hz=np.linspace(-8,95,2); V=[(R*math.sin(a),R*math.cos(a),h) for h in hz for a in an]; me=obj('Cielo',V,[(i,i+1,61+i,60+i) for i in range(59)],None,0,dict(plano=[(a*R,0,h) for h in hz for a in an])); m=bpy.data.materials.new('CieloAlba'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links.new; P=nd(nt,'Attribute',attribute_name='plano').outputs['Vector']; sx=nt.nodes.new('ShaderNodeSeparateXYZ'); L(P,sx.inputs[0]); z=sx.outputs[2]
    v=nt.nodes.new('ShaderNodeVectorMath'); v.operation='DISTANCE'; L(P,v.inputs[0]); v.inputs[1].default_value=(0,0,SOL[2]*R/46); d=v.outputs['Value']
    c=mezcla(nt,ramp(nt,z,4,46),(1.0,.56,.28),(.26,.40,.70)); c=mezcla(nt,ramp(nt,z,3,24,.9,0),c,(1.0,.50,.20))
    mp=nd(nt,'Mapping'); mp.inputs['Scale'].default_value=(.022,1,.085); mp.inputs['Rotation'].default_value=(0,math.radians(7),0); L(P,mp.inputs[0]); n1=nd(nt,'TexNoise',Scale=1.6,Detail=4); L(mp.outputs[0],n1.inputs['Vector']); ad=nt.nodes.new('ShaderNodeVectorMath'); ad.operation='MULTIPLY_ADD'; L(n1.outputs[1],ad.inputs[0]); ad.inputs[1].default_value=(.8,.8,.8); L(mp.outputs[0],ad.inputs[2]); n=nd(nt,'TexNoise',Scale=2.2,Detail=12,Roughness=.62); L(ad.outputs[0],n.inputs['Vector']); nu=math_(nt,'MULTIPLY',ramp(nt,n.outputs[0],.50,.72),ramp(nt,z,9,24)); cn=mezcla(nt,ramp(nt,z,10,50),(1.25,.72,.42),(.95,.62,.60)); c=mezcla(nt,math_(nt,'MULTIPLY',nu,.80),c,cn)
    f=math_(nt,'ADD',.34,math_(nt,'ADD',math_(nt,'MULTIPLY',math_(nt,'POWER',ramp(nt,d,0,34,1,0),2.4),2.0),math_(nt,'MULTIPLY',math_(nt,'POWER',ramp(nt,d,0,9,1,0),3.),11.))); e=nt.nodes.new('ShaderNodeEmission'); L(c,e.inputs[0]); L(math_(nt,'MULTIPLY',f,k),e.inputs[1]); o=nt.nodes.new('ShaderNodeOutputMaterial'); L(e.outputs[0],o.inputs[0]); me.data.materials.append(m); return me
def huerto():
    x=rejilla(.0135,0,-2.2,2.2,40); y=np.r_[np.arange(2.40,7.2,.0135),7.2+np.cumsum(.0135*1.03**np.arange(1,190))]; y=y[y<44]; X,Y=np.meshgrid(x,y); malla('Fuera',np.stack([X.ravel(),Y.ravel(),fuera(X,Y)],1),cuad(len(x),len(y)),tierra()); print('huerto',X.shape,flush=True)
    def lados(a0,b0,ya,yb,ca): # a los dos lados del sendero
        def f(g,n):
            m=n*4; y=ya+(yb-ya)*g.random(m)**1.35; x=(g.random(m)*2-1)*(a0+(b0-a0)*(y-ya)/(yb-ya)); de=fbm(np.stack([x,y,0*x],1)*.9+60,3)+.14*g.normal(size=m); ok=(np.abs(x)>ca*(1+.5*fbm(np.stack([y*1.3,0*y,0*y],1),2)))&(de>.02); i=np.flatnonzero(ok)[:n]; return x[i],y[i]
        return f
    pm=caliza('CalizaF',(.52,.41,.285),(.33,.25,.17)); suelta('PiedrasF',pm,[(4,34,.10,.34,lados(2.2,6.5,3.0,15,.95)),(3,900,.022,.085,lados(1.8,5,2.7,11,.45)),(2,9000,.005,.019,lados(1.6,4,2.6,8,.12))],fuera,9)
    g=np.random.default_rng(4); briznas(g,52000,lados(2.0,8,3.1,15,.62),.17,(.13,.20,.055),(.42,.33,.13),'Hierba'); briznas(g,9000,lados(2.2,9,3.4,17,.9),.42,(.22,.25,.08),(.55,.42,.18),'Espigas',.0011); flores(g,330,lados(1.7,4.5,3.1,8.5,.60),[(.55,.018,.014),(.80,.76,.70)])
    mt=corteza(); mh=hoja('Olivo',(.085,.115,.050),(.30,.33,.25),.42)
    for x_,y_,e_,s_ in((-2.75,8.6,1.15,3),(3.05,9.8,1.25,8),(-5.6,14.5,1.4,5),(6.2,16.5,1.5,11),(1.9,20.,1.4,17)): olivo(x_,y_,e_,s_,mt,mh)
    colinas(); alba()
