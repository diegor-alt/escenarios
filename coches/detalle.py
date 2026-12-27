# detalle: tomas de aire con rejilla, neumáticos, pinzas, matrícula y rótulos en relieve
from taller import *
from scipy.interpolate import PchipInterpolator
AQ=os.path.dirname(os.path.abspath(__file__))
def letras(txt,f,alto,ext=.001,esp=1.): # malla del texto: x derecha, y arriba, z hacia fuera; centrada
    fu=bpy.data.fonts.load(f'{AQ}/{f}.ttf',check_existing=True); dg=bpy.context.evaluated_depsgraph_get()
    def mk(s,k):
        c=bpy.data.curves.new('tx','FONT'); c.font=fu; c.body=s; c.size=1; c.space_character=esp; c.extrude=k; c.resolution_u=5; o=une(bpy.data.objects.new('tx',c)); bpy.context.view_layer.update(); dg.update(); m=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); V=np.array([v.co[:] for v in m.vertices]); F=[tuple(p.vertices) for p in m.polygons]; bpy.data.meshes.remove(m); bpy.data.objects.remove(o); return V,F
    H,_=mk('H',0); k=alto/(H[:,1].max()-H[:,1].min()); V,F=mk(txt,ext/2/k); V=V*k; V[:,0]-=(V[:,0].max()+V[:,0].min())/2; V[:,1]-=alto/2; V[:,2]+=ext/2; return V,F
def rotulo(n,txt,f,alto,m,o,der,arr,ext=.002,esp=1.): # texto en relieve sobre un plano
    V,F=letras(txt,f,alto,ext,esp); o,der,arr=np.array(o,float),np.array(der,float),np.array(arr,float); der/=np.linalg.norm(der); arr=arr-der*(arr@der); arr/=np.linalg.norm(arr); nn=np.cross(der,arr); return malla(n,o+V[:,:1]*der+V[:,1:2]*arr+(V[:,2:]-.0004)*nn,F,m,False)
# ---------- tomas de aire: mismo contorno para la chapa (material), el marco, el conducto y la rejilla ----------
def smax(a,b,c): h=max(c-abs(a-b),0)/c; return max(a,b)+h*h*h*c/6
def f_centro(x,z): return smax((abs(x)-(.470+.35*(.375-z)))*.944,abs(z-.375)-.088,.035)
def f_lado(x,z): return smax((abs(abs(x)-(.795+.30*(z-.37)))-.088)*.958,abs(z-.372)-.080,.030)
def n_contorno(g,sep): # lo mismo, en nodos
    X=g.M('ABSOLUTE',sep.outputs[0]); Z=sep.outputs[2]
    a=g.M('SMOOTH_MAX',g.M('MULTIPLY',g.M('SUBTRACT',X,g.M('MULTIPLY_ADD',g.M('SUBTRACT',.375,Z),.35,.470)),.944),g.M('SUBTRACT',g.M('ABSOLUTE',g.M('SUBTRACT',Z,.375)),.088),.035)
    b=g.M('SMOOTH_MAX',g.M('MULTIPLY',g.M('SUBTRACT',g.M('ABSOLUTE',g.M('SUBTRACT',X,g.M('MULTIPLY_ADD',g.M('SUBTRACT',Z,.37),.30,.795))),.088),.958),g.M('SUBTRACT',g.M('ABSOLUTE',g.M('SUBTRACT',Z,.372)),.080),.030)
    return g.M('MINIMUM',a,b)
def recorta(m,margen=0.): # agujero limpio en la chapa, a cualquier distancia
    g=G(m); at=g.n('Attribute',attribute_name='pos0'); sp=g.n('SeparateXYZ'); g.l(at.outputs['Vector'],sp.inputs[0]); ou=next(x for x in g.nt.nodes if x.type=='OUTPUT_MATERIAL'); mx=g.n('MixShader'); tr=g.n('BsdfTransparent'); g.l(g.M('LESS_THAN',n_contorno(g,sp),margen),mx.inputs[0]); g.l(g.b.outputs[0],mx.inputs[1]); g.l(tr.outputs[0],mx.inputs[2]); g.l(mx.outputs[0],ou.inputs[0]); return m
def pos0(o): # guarda la posición original de cada punto
    me=o.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); T=np.array(o.matrix_world); W=V@T[:3,:3].T+T[:3,3]; a=me.attributes.new('pos0','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',W.astype(np.float32).ravel())
def parrilla(M):
    B=bpy.data.objects; h=B['BodyHood']; hi=B['BodyHoodInterior01']; T=h.matrix_world.inverted(); T3=T.to_3x3()
    def y(x,z):
        ok,p,_,_=h.ray_cast(T@Vector((x,-4,z)),(T3@Vector((0,1,0))).normalized()); return (h.matrix_world@p).y if ok else None
    pos0(h); pos0(hi); ne=nuevo('Negro brillo',(.007,.007,.008),.16,0.,Coat_Weight=.7,Coat_Roughness=.04).m
    h.data.materials[0]=recorta(pintura('Pintura frontal')); 
    for i,m in enumerate(hi.data.materials):
        if m.name=='Carbono': hi.data.materials[i]=recorta(carbono('Carbono frontal'),.010)
    N=[]; L=[]; R=[]
    for f,cx in((f_centro,0.),(f_lado,.795),(f_lado,-.795)):
        cz=.374; P=[]; k=140
        for i in range(k):
            a=2*math.pi*i/k; d=(math.cos(a)*(3. if cx==0 else 1.),math.sin(a)); lo,hi_=0.,.35
            for _ in range(40):
                q=(lo+hi_)/2
                if f(cx+d[0]*q,cz+d[1]*q)<0: lo=q
                else: hi_=q
            P.append((cx+d[0]*lo,cz+d[1]*lo))
        Y=[y(*p) for p in P]; Y=[v if v is not None else Y[i-1] for i,v in enumerate(Y)]; Y=np.convolve(np.r_[Y[-2:],Y,Y[:2]],[.1,.2,.4,.2,.1],'valid')
        L.append(tubo('mar',[(x,v-.0006,z) for (x,z),v in zip(P,Y)],.0042,M['Satinado'],3,cic=True))
        V=[(cx+(x-cx)*e,v+d,cz+(z-cz)*e) for e,d in((1.,.0005),(.985,.012),(.965,.030),(.93,.070)) for (x,z),v in zip(P,Y)]; L.append(malla('con',V,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(3) for i in range(k)],ne))
        # panal: celdas hexagonales con grosor que siguen la curva del frontal
        p=.0185; ro,ri=p/math.sqrt(3),(p-.0026)/math.sqrt(3); v=[];F=[]; x0,x1=min(q[0] for q in P),max(q[0] for q in P); z0,z1=min(q[1] for q in P),max(q[1] for q in P); ny=int((z1-z0)/(p*.866))+3; nx=int((x1-x0)/p)+3
        for j in range(ny):
            for i in range(nx):
                x=x0-p+i*p+(j%2)*p/2; z=z0-p*.6+j*p*.866
                if f(x,z)>.012: continue
                yy=y(x,z)
                if yy is None: continue
                b=len(v); dx=((y(x+.004,z) or yy)-(y(x-.004,z) or yy))/.008; dz=((y(x,z+.004) or yy)-(y(x,z-.004) or yy))/.008
                for r,dy in((ro,.016),(ri,.0165),(ri*.96,.027)):
                    for q in range(6): a=math.pi/6+q*math.pi/3; ax,az=r*math.cos(a),r*math.sin(a); v.append((x+ax,yy+dy+dx*ax+dz*az,z+az))
                F+=[(b+c*6+q,b+c*6+(q+1)%6,b+(c+1)*6+(q+1)%6,b+(c+1)*6+q) for c in range(2) for q in range(6)]
        R.append(malla('pan',v,F,ne,False))
    N.append(junta('BodyMarcoFrontal',L)); N.append(junta('BodyRejilla',R)); return N
# ---------- neumáticos ----------
_P=[(0,.3835),(.0175,.3834),(.0595,.3825),(.0705,.3818),(.085,.3806),(.10,.3785),(.112,.3755),(.120,.3718),(.1275,.366)]; _CR=PchipInterpolator([a for a,_ in _P],[b for _,b in _P])
_S=[(.296,.112),(.2985,.124),(.3035,.1310),(.311,.1358),(.321,.1382),(.333,.1388),(.345,.1372),(.3565,.1335),(.366,.1275)]; _SI=PchipInterpolator([a for a,_ in _S],[b for _,b in _S])
def caucho():
    g=nuevo('Caucho',(.013,.013,.0135),.55,0.); o=g.obj(); sp=g.n('SeparateXYZ'); g.l(o,sp.inputs[0]); r=g.M('SQRT',g.M('ADD',g.M('MULTIPLY',sp.outputs[1],sp.outputs[1]),g.M('MULTIPLY',sp.outputs[2],sp.outputs[2]))); an=g.M('ARCTAN2',sp.outputs[2],sp.outputs[1]); q=g.ruido(o,38,5,.65)
    ba=g.M('MULTIPLY',g.rango(r,.3395,.3402,0,1),g.rango(r,.3478,.3472,0,1)); es=g.M('MULTIPLY',g.M('SINE',g.M('MULTIPLY',an,430.)),ba); g.bump(g.M('ADD',g.M('MULTIPLY',es,.6),g.M('MULTIPLY',g.ruido(o,420,3),.25)),.55,.0007)
    ro=g.rango(r,.366,.380,0,1); g.l(g.rampa(g.M('MULTIPLY',ro,g.rango(q,.35,.7,.4,1)),[(0,(.0115,.0115,.012)),(1,(.030,.028,.026))]),g.b.inputs['Base Color']); g.l(g.M('ADD',g.M('MULTIPLY',ro,.22),g.rango(q,.3,.7,.40,.56)),g.b.inputs['Roughness']); nuevo('Letra neumatico',(.62,.61,.58),.6); return g.m
_G=[None]
def _goma(): # malla de un neumático: canales, tacos inclinados, laminillas, flanco con cordones
    if _G[0]: return _G[0]
    fr=[0,.02,.15,.17,.36,.52,.545,.595,.62,.82]; g1=np.array([0,1,1,0,0,0,0,0,0,0]); g2=np.array([0,0,0,0,0,0,1,1,0,0]); np_=68; th=np.array([(p+a)/np_ for p in range(np_) for a in fr])*2*math.pi; G1,G2=np.tile(g1,np_),np.tile(g2,np_)
    med=[(0,0,0,.0030),(.0175,0,0,.0030),(.0186,1,0,0),(.0274,1,0,0),(.0285,0,0,.0040),(.0425,0,0,.0040),(.0436,0,.0062,.0040),(.0595,0,.0062,.0040),(.0606,1,0,0),(.0694,1,0,0),(.0705,0,.0066,.0040),(.085,0,.0066,.0040),(.100,0,.0062,.0036),(.112,0,.0055,.0020),(.120,0,.0045,0),(.1275,0,.0026,0)]
    fil=[]
    for u,c,a,b in med: fil.append((u,float(_CR(u)),c*.0075,a,b))
    sd=[(.3625,0),(.3585,0),(.3545,0),(.3522,0),(.3517,.0011),(.3503,.0011),(.3498,0),(.3475,0),(.3400,0),(.3370,0),(.3290,0),(.3210,0),(.3172,0),(.3164,.0015),(.3138,.0018),(.3126,.0002),(.3085,0),(.3040,0),(.3000,0),(.2965,0)]
    lad=[(float(_SI(r))+h,r) for r,h in sd]
    rows=[(-u,r) for u,r in lad[::-1]]+[None]*0; T=[]
    for u,r in lad[::-1]: T.append((-u,r,0,0,0))
    for u,r,c,a,b in fil[::-1]: T.append((-u,r,c,a,b))
    for u,r,c,a,b in fil[1:]: T.append((u,r,c,a,b))
    for u,r in lad: T.append((u,r,0,0,0))
    nt=len(th); V=[]
    for u,r,c,a,b in T:
        au=min(abs(u),.1275); s=(.95*min(au,.0705)+.38*max(0,au-.0705))/.3835; d=np.maximum(np.maximum(c,G1*a),G2*b); rr=r-d; t=th+s; V.append(np.stack([np.full(nt,u),rr*np.cos(t),rr*np.sin(t)],1))
    V=np.concatenate(V); i=np.arange(nt); j=(i+1)%nt; F=np.concatenate([np.stack([k*nt+i,k*nt+j,(k+1)*nt+j,(k+1)*nt+i],1) for k in range(len(T)-1)])
    _G[0]=(V,F); return _G[0]
def neumatico(n,c,s,M): # s=+1: la cara vista mira a +x
    V,F=_goma(); v=V.copy(); 
    if s<0: v[:,0]*=-1; F=F[:,::-1]
    me=bpy.data.meshes.new(n); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.polygons.foreach_set('loop_total',np.full(len(F),4,np.int32)); me.update(calc_edges=True); me.materials.append(M['Caucho']); me.materials.append(M['Letra neumatico'])
    # letras en relieve en el flanco
    vv=[];ff=[]; k=len(v)
    for txt,al,r0,cen in(('OPUS',.0175,.3283,(math.pi/2,-math.pi/2)),('305/30 ZR20',.0085,.3283,(0.,math.pi)),('MADE BY AI',.0065,.3283,(math.pi*.25,-math.pi*.75))):
        A,B=letras(txt,'SairaCondensed-800',al,.0016,1.12)
        for a0 in cen: # leídas desde fuera, con la parte alta hacia la banda de rodadura
            r=r0+A[:,1]; t=a0-s*A[:,0]/r0*(1); x=s*(_SI(r)+A[:,2]-.0005); b=k+sum(len(q) for q in vv); vv.append(np.stack([x,r*np.cos(t),r*np.sin(t)],1)); ff+=[tuple(b+q for q in p) for p in B]
    bm=bmesh.new(); bm.from_mesh(me); X=[bm.verts.new(p) for p in np.concatenate(vv)]; bm.verts.ensure_lookup_table()
    for p in ff:
        try: q=bm.faces.new([bm.verts[i] for i in p]); q.material_index=1
        except ValueError: pass
    bm.normal_update(); bm.to_mesh(me); bm.free(); o=une(bpy.data.objects.new(n,me)); me.polygons.foreach_set('use_smooth',[p.material_index==0 for p in me.polygons]); me.set_sharp_from_angle(angle=math.radians(38)); o.location=c; return o
# ---------- pinzas de freno ----------
def pinza(n,c,s,a0,M,xe=.034): # abraza el disco; letras en la cara vista
    am=math.radians(37); ro,ri=.2815,.176; xi=.052; k=45; V=[]; pr=[(ri,-.0175),(ri+.002,-xi+.008),(ri+.012,-xi),(ro-.022,-xi),(ro-.006,-xi+.012),(ro,-xi+.026),(ro,xe-.024),(ro-.005,xe-.011),(ro-.019,xe),(ri+.012,xe),(ri+.002,xe-.007),(ri,.0175),(ro-.013,.0175),(ro-.013,-.0175)]; m=len(pr)
    for i in range(k):
        t=-1+2*i/(k-1); a=a0+am*t; q=(1-abs(t)**9)**.5*.22+.78; e=.012*max(0,1-abs(t)**2)
        for r,x in pr: rr=.232+(r-.232)*q; V.append((s*x*(1 if abs(x)<.02 else .90+.10*q),rr*math.cos(a),rr*math.sin(a)))
    F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(k-1) for j in range(m)]+[tuple(range(m)),tuple((k-1)*m+j for j in range(m))[::-1]]
    b=malla('cu',V,F,M['Pinza']); w=b.modifiers.new('b','BEVEL'); w.width=.0022; w.segments=2; w.limit_method='ANGLE'; w.angle_limit=math.radians(35); L=[b]; P=lambda r,a,x:Vector((s*x,r*math.cos(a),r*math.sin(a))); X=Vector((s,0,0))
    for q in(-1,1): # pistones y tornillería
        a=a0+q*math.radians(24.5); L+=[torno('pi',[(.0245,-.002),(.0245,.0022),(.0225,.0040),(.0205,.0040),(.0195,.0026),(0,.0026)],M['Pinza'],P(.2295,a,xe),X,48),torno('an',[(.0208,.0034),(.0208,.0046),(.0190,.0046),(.0190,.0030)],M['Mecanizado'],P(.2295,a,xe),X,48),torno('hx',[(.0085,.0024),(.0085,.0058),(.0070,.0066),(.0045,.0066),(.0045,.0035),(0,.0035)],M['Tornillo'],P(.2295,a,xe),X,6)]
        for r in(.186,.272): L+=tornillo(P(r,a0+q*math.radians(33.5),xe-.004),X,M['Tornillo'],.0052,.006)
        for z in(-.030,.012): d=P(1,a0+q*math.radians(17),0); L+=tornillo(P(ro-.001,a0+q*math.radians(17),z),d,M['Tornillo'],.0055,.004)
    L.append(torno('pu',[(.0052,0),(.0052,.010),(.0035,.013),(.0035,.018),(0,.018)],M['Laton'],P(ro-.004,a0+math.radians(27),-.02),P(1,a0+math.radians(27),0),16))
    for q in(-1,1): # pastillas
        V=[];F=[]; kk=30
        for i in range(kk):
            a=a0+(am+.055)*(-1+2*i/(kk-1))
            for r,x in((.184,.0158),(.184,.0245),(.262,.0245),(.262,.0158)): V.append((q*x,r*math.cos(a),r*math.sin(a)))
        F=[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(kk-1) for j in range(4)]+[(0,1,2,3),tuple((kk-1)*4+j for j in range(4))[::-1]]; L.append(malla('pa',V,F,M['Fundido'],False))
    A,B=letras('OPUS','Michroma',.0165,.0022,1.05); r0=.2285; r=r0+A[:,1]; t=a0-s*A[:,0]/r0; L.append(malla('le',np.stack([s*(xe+A[:,2]-.0006),r*np.cos(t),r*np.sin(t)],1),[tuple(p) for p in B],M['Letra blanca'],False))
    o=junta(n,L); o.location=c; return o
# ---------- matrícula ----------
def matricula(M,z=.575):
    o=bpy.data.objects['BodyRearPanelsColor1']; T=o.matrix_world.inverted(); T3=T.to_3x3(); Y=[]
    for x in np.linspace(-.24,.24,9):
        for dz in(-.05,0,.05):
            ok,p,_,_=o.ray_cast(T@Vector((x,3,z+dz)),(T3@Vector((0,-1,0))).normalized())
            if ok: Y.append(((o.matrix_world@p).y,x,dz))
    y0=max(q[0] for q in Y); A=np.array([(1,d) for _,_,d in Y]); k=np.linalg.lstsq(A,np.array([q[0] for q in Y]),rcond=None)[0][1]; al=math.atan(k); print('matricula y',round(y0,3),'inclinación',round(math.degrees(al),1)); n=Vector((0,math.cos(al),-math.sin(al))); up=Vector((0,math.sin(al),math.cos(al))); c=Vector((0,y0+.004,z)); r=(-al,0,0)
    L=[caja('ma',c,(.505,.012,.124),M['Negro brillo'],r,.004),caja('pl',c+n*.0062,(.486,.0022,.106),M['Placa'],r,.0010),caja('az',c+n*.00745+Vector((.2215,0,0)),(.040,.0006,.104),M['Placa azul'],r,0)]
    L.append(rotulo('tx','OPUS 5.6','BarlowCondensed-600',.072,M['Letra negra'],c+n*.0074+Vector((-.018,0,0)),(-1,0,0),up,.0012,1.10)); L.append(rotulo('ia','IA','BarlowCondensed-600',.024,M['Letra blanca'],c+n*.0079+Vector((.2215,0,0))-up*.026,(-1,0,0),up,.0006))
    for s in(-1,1): L+=tornillo(c+n*.0074+Vector((s*.196,0,0))+up*0,n,M['Tornillo'],.0045,.002)
    for s in(-1,1): L+=[caja('lu',c+up*.071+n*.012+Vector((s*.10,0,0)),(.060,.026,.016),M['Negro brillo'],r,.004),caja('le',c+up*.0628+n*.014+Vector((s*.10,0,0)),(.044,.012,.0016),M['Luz matricula'],r,0)]
    return junta('BodyMatricula',L)
def todo(root): # se llama al final de monta(): cambia piezas y devuelve las nuevas
    B=bpy.data.objects; M=bpy.data.materials; N=[]; caucho(); nuevo('Letra blanca',(.72,.72,.70),.45); nuevo('Letra negra',(.012,.012,.014),.4); nuevo('Placa',(.66,.67,.66),.35,0.,Coat_Weight=.4); nuevo('Placa azul',(.010,.035,.24),.4); g=nuevo('Pinza',(.80,.47,.010),.30,0.,Coat_Weight=1.,Coat_Roughness=.05); g.bump(g.ruido(g.obj(),300,3),.12,.0006); emis('Luz matricula',(1,.93,.82),22).cycles.emission_sampling='NONE'
    from malla_fina import coche_fino; coche_fino(); N+=parrilla(M); N.append(matricula(M))
    for w,me,s in(('FrontL','Mesh_89',1),('FrontR','Mesh_91',-1),('RearL','Mesh_93',1),('RearR','Mesh_95',-1)):
        o=B[me]; P=[o.matrix_world@Vector(c) for c in o.bound_box]; x=(min(p.x for p in P)+max(p.x for p in P))/2; c=Vector((x,-1.485 if 'Front' in w else 1.314,.384)); bpy.data.objects.remove(o); N.append(neumatico(me,c,s,M))
        a=torno(f'Wheel{w}RimAro',[(.2972,.1385),(.2980,.1402),(.3002,.1402),(.3010,.1385)],M['Anodizado'],(0,0,0),(s,0,0),128); a.location=c; N.append(a)
        bpy.data.objects.remove(B[f'Wheel{w}BrakePad']); N.append(pinza(f'Wheel{w}BrakePad',Vector((s*(.939 if 'Front' in w else .945),c.y,.384)),s,math.radians(16 if 'Front' in w else 164),M))
    return N
