# camino del Calvario, rehecho: loma de roca y barro mojado con piedras sueltas y charcos, la cruz arrastra de verdad y túnica con barro, lluvia y sangre
import corona2; from corona2 import *; import escenas; from cabezas_pelo import melena3; import bmesh
from mathutils import Matrix
def malla(nm,V,F,m,at={}): # malla grande sin pasar por listas
    V=np.asarray(V,np.float32); F=np.asarray(F,np.int32); k=F.shape[1]; me=bpy.data.meshes.new(nm); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(calc_edges=True)
    for a,x in at.items(): q=me.attributes.new(a,'FLOAT','POINT'); q.data.foreach_set('value',np.asarray(x,np.float32))
    me.materials.append(m); o=bpy.data.objects.new(nm,me); bpy.context.collection.objects.link(o); return o
def ss(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def relieve(x,y): # altura del terreno y dónde hay agua; el sendero (x≈0) queda más liso para que pise bien
    x,y=np.asarray(x,float).ravel(),np.asarray(y,float).ravel(); Q=np.stack([x,y,0*x],1); r=np.hypot(x,y); loma=1.5*(np.exp(-(r/8.5)**2)-1); se=np.exp(-(np.abs(x+.02)/.34)**4)*ss(y,-3.2,-1.6)*(1-ss(y,1.2,2.2)); lej=ss(r,.6,2.4)
    cr=1-np.sqrt(fbm(Q*.95+11.3,5)**2+.004)*2.1; pl=fbm(Q*2.6+4.7,4); est=np.abs(((cr*3.1+pl*.5)%1)-.5)*2 # lomos de roca con escalones
    h=(.135*cr+.022*est+.050*pl)*(1-.88*se)*(.22+.78*lej)+(.010*(1-np.sqrt(fbm(Q*5.3+8.1,4)**2+.012)*2.2)*(.35+.65*ss(fbm(Q*1.3+31,3),-.12,.22))+.015*fbm(Q*9.5+2.2,4)+.007*fbm(Q*31,3))*(1-.55*se); ba=.055*fbm(Q*.6+23.,3)*lej+.040*lej; ag=loma+ba-.012 # nivel del agua: suave
    h=loma+h-.045*lej*(1-se); return np.maximum(h,ag),ss(ag-h,-.004,.008)*(1-.8*se)
def rejilla(fino,medio,a,b,ext): # coordenadas densas en [a,b] y cada vez más separadas hasta ±ext
    c=np.arange(a,b,fino); s=fino*1.055**np.arange(1,260); L=a-np.cumsum(s); R=c[-1]+np.cumsum(s); return np.concatenate([L[L>-ext][::-1],c,R[R<ext]])
def barro():
    m,nt,b=mat('Barro',(.05,.034,.024),.4,IOR=1.45); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; no=lambda s,d=8,r=.62:(lambda n:(L(R,n.inputs['Vector']),n.outputs[0])[1])(nd(nt,'TexNoise',Scale=s,Detail=d,Roughness=r)); a,c,e=no(2.4),no(21),no(140,5)
    ch=nd(nt,'Attribute',attribute_name='charco').outputs['Fac']; col=mezcla(nt,ramp(nt,a,.36,.66),(.021,.0145,.0105),(.092,.064,.043)); col=mezcla(nt,ramp(nt,c,.42,.70,0,.65),col,(.15,.112,.080)); col=mezcla(nt,ch,col,(.010,.0075,.006)); L(col,b.inputs['Base Color'])
    ro=mezcla(nt,ch,mezcla(nt,ramp(nt,no(5.5),.40,.60),(.20,.20,.20),(.62,.62,.62)),(.025,.025,.025)); L(ro,b.inputs['Roughness']); h=math_(nt,'ADD',math_(nt,'MULTIPLY',c,1.6),math_(nt,'MULTIPLY',e,.55)); bp=nd(nt,'Bump',Strength=.75,Distance=.010); L(math_(nt,'MULTIPLY',h,math_(nt,'SUBTRACT',1.,ch)),bp.inputs['Height'])
    ll=nd(nt,'TexNoise',Scale=46,Detail=2); ll.noise_dimensions='4D'; ll.name='Lluvia'; L(R,ll.inputs['Vector']); b2=nd(nt,'Bump',Strength=.10,Distance=.004); L(math_(nt,'MULTIPLY',ll.outputs[0],ch),b2.inputs['Height']); L(bp.outputs[0],b2.inputs['Normal']); L(b2.outputs[0],b.inputs['Normal']); return m
def roca():
    m,nt,b=mat('Piedras',(.13,.10,.078),.4,IOR=1.5); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; no=lambda s,d=8,r=.62:(lambda n:(L(R,n.inputs['Vector']),n.outputs[0])[1])(nd(nt,'TexNoise',Scale=s,Detail=d,Roughness=r)); t=nd(nt,'Attribute',attribute_name='tono').outputs['Fac']; a,c=no(16),no(75)
    col=mezcla(nt,t,(.050,.040,.033),(.200,.158,.118)); col=mezcla(nt,ramp(nt,a,.42,.68,0,.7),col,(.055,.042,.033)); L(mezcla(nt,ramp(nt,c,.5,.74,0,.5),col,(.27,.215,.165)),b.inputs['Base Color']); L(ramp(nt,no(7),.38,.62,.17,.58),b.inputs['Roughness']); bp=nd(nt,'Bump',Strength=.7,Distance=.0045); L(math_(nt,'ADD',c,math_(nt,'MULTIPLY',no(260,4),.5)),bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def ico(n):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=n,radius=1.); V=np.array([v.co[:] for v in bm.verts]); F=np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free(); return V,F
def cantos(g,V,n): # variantes de piedra: esfera cortada por planos al azar y erosionada
    O=[]
    for _ in range(n):
        P=V*np.array([1,.72+.28*g.random(),.52+.30*g.random()]); k=g.integers(7,13); N=g.normal(size=(k,3)); N/=np.linalg.norm(N,axis=1)[:,None]
        for q in N: d=P@q; P=P-np.maximum(0,d-(.36+.34*g.random())*np.abs(d).max())[:,None]*q*.97
        P=P*(1+.10*fbm(P*1.9+g.random()*50,4)+.028*fbm(P*7+g.random()*50,3))[:,None]; O.append(P/np.abs(P).max())
    return O
def piedras(zb,mt,evita): # suelta piedras grandes, medianas y grava, hundidas en el barro
    g=np.random.default_rng(21); VV=[];FF=[];TT=[]; k=0
    for sub,n,r0,r1,ca in((4,64,.070,.19,.55),(3,1700,.018,.070,.28),(2,24000,.0045,.019,.0)):
        V,F=ico(sub); W=cantos(g,V,14); x=g.uniform(-3.4,3.4,n*5); y=-3.3+8.6*g.random(n*5)**1.25; de=fbm(np.stack([x,y,0*x],1)*.9+60,3); ok=(np.abs(x+.02)>ca)|(y>1.4)|(y<-3.2) if ca else np.ones(len(x),bool); ok&=de+.16*g.normal(size=len(x))>(.05 if sub==4 else .02 if sub==3 else -.06)
        for (cx,cy) in evita: ok&=np.hypot(x-cx,y-cy)>(.75 if sub==4 else .30 if sub==3 else .10)
        i=np.flatnonzero(ok)[:n]; x,y=x[i],y[i]; r=r0*(r1/r0)**(g.random(len(i))**2.6); h,ag=relieve(x,y)
        for a in range(len(i)):
            q=g.normal(size=4); q/=np.linalg.norm(q); M=np.array(Quaternion(q.tolist()).to_matrix()) if sub<4 else np.array((Quaternion((0,0,1),g.random()*6.28)@Quaternion((1,0,0),g.normal()*.35)@Quaternion((0,1,0),g.normal()*.35)).to_matrix()); P=(W[a%14]*r[a])@M.T; P[:,2]-=P[:,2].min(); P+=np.array([x[a],y[a],h[a]-(P[:,2].max())*(.28+.34*g.random())]); VV.append(P); FF.append(F+k); TT.append(np.full(len(P),g.random())); k+=len(P)
    V=np.concatenate(VV); V[:,2]+=zb; return malla('Piedras',V,np.concatenate(FF),mt,dict(tono=np.concatenate(TT)))
def tunica(m): # barro abajo, agua de lluvia arriba, sangre que baja del cuello y del hombro; el dibujo va pegado a la tela, no al mundo
    nt=m.node_tree; L=nt.links.new; b=nt.nodes['Principled BSDF']; at=nd(nt,'Attribute',attribute_name='rest').outputs['Vector']
    for l in list(nt.links):
        if l.from_node.type=='TEX_COORD': s=l.to_socket; nt.links.remove(l); L(at,s)
    sx=nt.nodes.new('ShaderNodeSeparateXYZ'); L(at,sx.inputs[0]); X,Y,Z=sx.outputs; no=lambda s,d=6,esc=(1,1,1):(lambda n,mp:(L(at,mp.inputs[0]),L(mp.outputs[0],n.inputs['Vector']),n.outputs[0])[2])(nd(nt,'TexNoise',Scale=s,Detail=d,Roughness=.62),(lambda q:(setattr(q.inputs['Scale'],'default_value',esc),q)[1])(nd(nt,'Mapping')))
    c0=b.inputs['Base Color'].links[0].from_socket; z=math_(nt,'ADD',Z,math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',no(5.5),.5),.55)); mj=ramp(nt,z,.95,1.35,0,.55); c=mezcla(nt,mj,c0,(.135,.108,.080)) # hombros empapados
    lo=ramp(nt,z,.20,.80,1,0); sal=math_(nt,'MULTIPLY',ramp(nt,no(44,2),.60,.72,0,.62),ramp(nt,Z,.30,.95,1,0)); lo=math_(nt,'MAXIMUM',math_(nt,'MULTIPLY',lo,ramp(nt,no(13),.30,.55,.45,1)),sal); c=mezcla(nt,math_(nt,'MULTIPLY',lo,.88),c,(.040,.026,.017))
    ho=nt.nodes.new('ShaderNodeVectorMath'); ho.operation='DISTANCE'; L(at,ho.inputs[0]); ho.inputs[1].default_value=(-.13,-.24,1.30); h1=ramp(nt,ho.outputs['Value'],.04,.23,1,0); ch=math_(nt,'MULTIPLY',ramp(nt,no(1,4,(34,34,3.0)),.47,.58),ramp(nt,Z,.86,1.30)); sg=math_(nt,'MAXIMUM',math_(nt,'MULTIPLY',h1,ramp(nt,no(26,5),.40,.55)),math_(nt,'MULTIPLY',ch,ramp(nt,no(4.5,3),.40,.54))); c=mezcla(nt,math_(nt,'MULTIPLY',sg,.86),c,(.125,.0045,.0035)); L(c,b.inputs['Base Color'])
    hu=math_(nt,'MAXIMUM',math_(nt,'MAXIMUM',mj,math_(nt,'MULTIPLY',lo,.8)),sg); L(math_(nt,'SUBTRACT',.82,math_(nt,'MULTIPLY',hu,.42)),b.inputs['Roughness'])
    fi=math_(nt,'ADD',Z,math_(nt,'ADD',math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',no(16,4),.5),.13),math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',no(1,3,(210,210,14)),.5),.05))); L(ramp(nt,fi,.112,.118),b.inputs['Alpha']) # bajo deshilachado
def ciudad(): # murallas de Jerusalén a lo lejos, en arco alrededor del plano, con bruma (deja pasar algo del resplandor)
    g=np.random.default_rng(8); X=np.arange(-34,62,.016); on=.16*np.sin(X*.19+1)+.09*np.sin(X*.47+2); H=.80+on+((X/.30)%1<.55)*.085 # muralla sobre la loma
    for x0 in np.concatenate([np.arange(-33,62,4.7)+g.uniform(-1.1,1.1,21)]): w=g.uniform(.45,.95); h=g.uniform(.35,.72); q=np.abs(X-x0)<w/2; H=np.where(q,.80+on+h+((X/.22)%1<.55)*.095,H)
    for _ in range(120): x0=g.uniform(-33,61); w=g.uniform(.25,.85); q=np.abs(X-x0)<w/2; H=np.where(q,np.maximum(H,.90+on+g.random()**1.6*.62),H) # casas
    for x0,r in((-9,.42),(3.4,.36),(12.2,.46),(21.5,.34),(27.4,.50),(37.,.38)): d=np.abs(X-x0); H=np.where(d<r,np.maximum(H,1.02+on+np.sqrt(np.maximum(0,r*r-d*d))*1.05),H)
    for x0,k in((8.2,.8),): # el Templo, en su explanada
        for w,h in((2.9,1.28),(1.7,1.62),(.92,2.55)): q=np.abs(X-x0)<w*k; H=np.where(q,np.maximum(H,h*k+on+.25),H)
        q=(np.abs(X-x0)<.92*k)&(((X-x0)/.13)%1<.42); H=np.where(q,H+.07,H)
    n=len(X); A=X/50; V=np.concatenate([np.stack([50*np.sin(A),50*np.cos(A),0*X-6],1),np.stack([50*np.sin(A),50*np.cos(A),H],1)]); i=np.arange(n-1); m,nt,b=mat('Ciudad',(.030,.020,.015),.95,Specular_IOR_Level=.05); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx_=nt.nodes.new('ShaderNodeMixShader'); mx_.inputs[0].default_value=.80; nt.links.new(tr.outputs[0],mx_.inputs[1]); nt.links.new(b.outputs[0],mx_.inputs[2]); nt.links.new(mx_.outputs[0],nt.nodes['Material Output'].inputs[0])
    o=malla('Ciudad',V,np.stack([i,i+1,n+i+1,n+i],1),m); o.location.z=-1.30; return o
def subida():
    z=np.load(A0+'tela_carga.npz'); raiz=np.load(A0+'raiz.npy'); F=[tuple(f) for f in z['f'].tolist()]; NN=len(raiz); N=116
    global JC; j=JC=Jesus(poses.carga(0),raiz=raiz[0]); j.melena(1500,20,largo=.30); j.barba(4500); j.corona(); T=j.sangre_frente(11); o=j.cuerpo(T,2); H0=j.c.R['head'].copy(); h0=j.c.H['head'].copy()
    base=obj('Base',j.v,j.caras); q=base.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2; base.hide_render=True; e=bpy.data.objects.new('Cab',None); bpy.context.collection.objects.link(e)
    for ob in bpy.data.objects:
        if ob.name in('Melena','Barba','Corona','Espinas'): ob.parent=e
    te=tejido('Tunica',(.40,.33,.25),.8,.55,900); fi=Fino(F,z['t'].shape[1]); v0=fi(z['t'][0]); tu=obj('Tunica',v0,fi.F,te,0,dict(rest=v0)); tunica(te)
    a=np.array([.10,.885,-.455]); a/=np.linalg.norm(a); b=np.array([-.62,-.30,.72]); b-=a*(a@b); b/=np.linalg.norm(b); n=np.cross(a,b); md=madera(); cr=bpy.data.objects.new('Cruz',None); bpy.context.collection.objects.link(cr); LG=float(os.environ.get('LARGO','4.05')); SA=LG-.62
    P,Fv=viga(LG,.17,.13,1,520); P=tranf(P,b,n,a,-a*.62); o1=obj('Poste',P,Fv,md,0,dict(rest=P@np.array([b,n,a]).T)); P,Fv=viga(1.95,.15,.12,2,300); P=tranf(P,a,n,b,-b*.975); o2=obj('Trav',P,Fv,md,0,dict(rest=P@np.array([a,n,b]).T)); o1.parent=o2.parent=cr; cr.rotation_mode='XYZ'
    fz=min(j.c.H['toe1-1.R'][2],j.c.H['foot.R'][2]-.06); zb=fz-.030; gx=rejilla(.0095,0,-2.1,1.9,34); gy=rejilla(.0095,0,-3.9,1.7,34); X,Y=np.meshgrid(gx,gy); h,ag=relieve(X,Y); h0_,_=relieve([0.],[0.]); zb-=h0_[0]; nx=len(gx); ix=np.arange((len(gy)-1)*nx).reshape(-1,nx)[:,:-1].ravel(); malla('Suelo',np.stack([X.ravel(),Y.ravel(),h+zb],1),np.stack([ix,ix+1,ix+nx+1,ix+nx],1),barro(),dict(charco=ag))
    ciudad(); y1=raiz[-1][1]; piedras(zb,roca(),[(-1.35,-3.3),(-1.2,-3.3+y1*.4),(-1.0,-3.0+y1*.6),(-.75,-2.75+y1)]); ci,nt,mv=cielo(60,150,95,-9,0,.42,calido=(1,.36,.12)); mr=emis('RayoM',(.72,.80,1),26); rayo((9,48,52),(3,50,-2),4,.06,mr,7); rayo((-16,52,50),(-12,52,4),9,.045,mr,5); world((.03,.04,.06),.55); c=Vector((0,-.2,1.2))
    L_('k',c,(-2.6,-1.6,2.2),(1.2,1.2),(.62,.76,1),70); L_('c',c,(1.9,2.6,.9),(.8,1.6),(1,.46,.18),210); L_('b',c,(-2.4,2.6,2.0),(.8,1.6),(.50,.66,1),150); L_('f',c,(.3,-2.6,-.4),(1.5,1),(1,.62,.40),16); L_('R1',c,(3,5,4),(1,1),(.76,.85,1),2300,1); L_('R2',c,(-2.5,-2,3.5),(.7,.7),(.76,.85,1),420,1); k=cam(40); ll=bpy.data.materials['Barro'].node_tree.nodes['Lluvia']
    dg=bpy.context.evaluated_depsgraph_get
    def up(f):
        x=f/(N-1)*(NN-1); i=min(int(x),NN-2); w=x-i; u=x/(NN-1); rz=raiz[i]*(1-w)+raiz[i+1]*w; v=j.c.pose(poses.carga(u),raiz=rz); base.data.vertices.foreach_set('co',v.astype(np.float32).ravel()); base.data.update(); ev=base.evaluated_get(dg()).data; a_=np.empty(len(ev.vertices)*3,np.float32); ev.vertices.foreach_get('co',a_); o.data.vertices.foreach_set('co',a_); o.data.update()
        M=j.c.R['head']@H0.T; e.matrix_world=Matrix.Translation(Vector(j.c.H['head']))@Matrix(M.tolist()).to_4x4()@Matrix.Translation(-Vector(h0)); tv=z['t'][i]*(1-w)+z['t'][i+1]*w; tu.data.vertices.foreach_set('co',fi(tv).ravel()); tu.data.update(); ll.inputs['W'].default_value=f*.55
        hb=(j.c.H['clavicle.R']+j.c.H['upperarm01.R'])/2; cr.location=Vector(hb)+Vector((-.045,.045,.135))+Vector((0,0,.006*math.sin(f*.12))); cola=np.array(cr.location)+a*SA; su_=relieve([cola[0]],[cola[1]])[0][0]+zb+.052; g=math.asin(max(-.07,min(.07,(su_-cola[2])/(SA*.885)))) # la cola va siempre tocando el suelo
        cr.rotation_euler=(g,.022*math.sin(u*3.1+1),0); s=f/N; y=rz[1]; lz(k,mx((-1.35,-3.3,.42),(-.75,-2.75,.62),sm(s)*.7+s*.3)+Vector((0,y,0)),Vector((.05,y+.05,1.27)),32,(0,y-.3,1.3),4)
        if f%29==0: print('cola',f,np.round(cola,3),'suelo',round(su_,3),'giro',round(math.degrees(g),2),flush=True)
    return dict(N=N,paso=list(range(0,N,2)),rayo=True,up=up)
def _subida():
    Jesus.melena=melena3; corona2.APARTA=True
    try: I=subida()
    finally: Jesus.melena=corona2._m; corona2.APARTA=False
    mate(); return I
from cabezas_pelo import mate
escenas.subida=_subida
_set=escenas.setup
def setup_(*a,**k): # RECORTE=x0,x1,y0,y1 (de 0 a 1, y hacia abajo): dibuja solo ese trozo, para pruebas
    s=_set(*a,**k); q=os.environ.get('RECORTE')
    if q: x0,x1,y0,y1=(float(x) for x in q.split(',')); r=s.render; r.use_border=r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0,x1,1-y1,1-y0
    return s
escenas.setup=setup_
