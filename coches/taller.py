# taller: motor V8, escapes, suspensión, frenos y materiales sobre el coche base
from pulido import *
import bmesh
from mathutils.geometry import delaunay_2d_cdt
def une(o,p=None): bpy.context.collection.objects.link(o); o.parent=p; return o
def malla(n,v,f,m,liso=True):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(x) for x in v],[],f); me.materials.append(m); me.validate(); me.polygons.foreach_set('use_smooth',[liso]*len(me.polygons)); return une(bpy.data.objects.new(n,me))
def torno(n,pr,m,p=(0,0,0),d=(0,0,1),seg=48,corte=30): # perfil (r,z) girado sobre d
    k=len(pr); v=[(r*math.cos(2*math.pi*i/seg),r*math.sin(2*math.pi*i/seg),z) for i in range(seg) for r,z in pr]; f=[(i*k+j,((i+1)%seg)*k+j,((i+1)%seg)*k+j+1,i*k+j+1) for i in range(seg) for j in range(k-1)]
    o=malla(n,v,f,m); o.matrix_world=Matrix.Translation(p)@Vector(d).to_track_quat('Z','Y').to_matrix().to_4x4(); e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(corte); return o
def caja(n,c,t,m,rot=(0,0,0),b=.006,seg=3):
    x,y,z=[q/2 for q in t]; o=malla(n,[(i,j,k) for i in(-x,x) for j in(-y,y) for k in(-z,z)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False); o.location=c; o.rotation_euler=rot
    if b: w=o.modifiers.new('b','BEVEL'); w.width=b; w.segments=seg; w.harden_normals=False
    return o
def tubo(n,P,r,m,res=14,cic=False,tapa=False):
    c=bpy.data.curves.new(n,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.resolution_u=res; c.use_fill_caps=tapa; s=c.splines.new('NURBS'); s.points.add(len(P)-1); s.use_endpoint_u=not cic; s.use_cyclic_u=cic; s.order_u=4
    for q,p in zip(s.points,P): q.co=(*p,1)
    c.materials.append(m); return une(bpy.data.objects.new(n,c))
def tornillo(p,d,m,r=.0075,h=.006): # cabeza hexagonal con arandela
    return [torno('T',[(0,h),(r*.86,h),(r,h*.75),(r,0)],m,p,d,6,20),torno('A',[(r*1.45,0),(r*1.45,.0016),(0,.0016)],m,p,d,20)]
def junta(n,L): # funde varias piezas en una sola
    dg=bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update(); dg.update(); bm=bmesh.new(); M=[]
    for o in L:
        e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e,depsgraph=dg); me.transform(o.matrix_world); mp=[]
        for s in me.materials:
            s=bpy.data.materials[s.name]
            if s not in M: M.append(s)
            mp.append(M.index(s))
        for p in me.polygons: p.material_index=mp[p.material_index] if mp else 0
        bm.from_mesh(me); bpy.data.meshes.remove(me)
    me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free()
    for m in M: me.materials.append(m)
    for o in L: bpy.data.objects.remove(o)
    return une(bpy.data.objects.new(n,me))
def disco(n,c,m,mc,ri=.095,re=.268,g=.030): # ventilado y perforado de verdad; eje X
    q=[]; E=[]; 
    def cir(x,y,r,k):
        i=len(q); q.extend(Vector((x+r*math.cos(2*math.pi*j/k),y+r*math.sin(2*math.pi*j/k))) for j in range(k)); E.append(list(range(i,i+k)))
    cir(0,0,re,96); cir(0,0,ri,64)
    for a in range(18):
        for b in range(4): r=.128+.034*b; t=2*math.pi*a/18+b*.115; cir(r*math.cos(t),r*math.sin(t),.0062,14)
    v,_,f,_,_,_=delaunay_2d_cdt(q,[],E[:1]+E[1:],0,1e-6); fs=[]
    for t in f:
        x=sum((v[i] for i in t),Vector((0,0)))/len(t)
        if ri<x.length<re and all((x-Vector((r*math.cos(w),r*math.sin(w)))).length>.0061 for a in range(18) for b in range(4) for r,w in((.128+.034*b,2*math.pi*a/18+b*.115),)): fs.append(tuple(t))
    L=[]
    for s in(-1,1):
        bm=bmesh.new(); V=[bm.verts.new((s*g*.5,p.x,p.y)) for p in v]
        for t in fs: bm.faces.new([V[i] for i in t])
        ge=bmesh.ops.extrude_face_region(bm,geom=bm.faces[:]); bmesh.ops.translate(bm,verts=[x for x in ge['geom'] if isinstance(x,bmesh.types.BMVert)],vec=(-s*g*.28,0,0)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('D'); bm.to_mesh(me); bm.free(); me.materials.append(m); L.append(une(bpy.data.objects.new('D',me)))
    for a in range(36): t=2*math.pi*a/36; L.append(caja('al',(0,.185*math.cos(t),.185*math.sin(t)),(g*.46,.15,.005),m,(t+.35,0,0),0))
    L.append(torno('campana',[(0,.030),(.075,.030),(.100,.018),(.112,-.004),(.112,-.012),(.094,-.012)],mc,(0,0,0),(1 if c[0]>0 else -1,0,0),64))
    for a in range(10): t=2*math.pi*a/10; L+=tornillo(((.004)*(1 if c[0]>0 else -1),.106*math.cos(t),.106*math.sin(t)),(1 if c[0]>0 else -1,0,0),bpy.data.materials['Tornillo'],.005,.005)
    X=(1 if c[0]>0 else -1,0,0); L.append(torno('bu',[(.034,.030),(.034,.040),(.032,.0425),(.028,.0425),(.026,.039),(0,.039)],bpy.data.materials['Mecanizado'],(0,0,0),X,48))
    for a in range(5):
        t=2*math.pi*(a+.5)/5; L.append(torno('es',[(.0075,.030),(.0075,.034)]+[(.0068-.0007*(i%2),.034+.0011*i) for i in range(20)]+[(.005,.057),(0,.057)],bpy.data.materials['Tornillo'],(0,.056*math.cos(t),.056*math.sin(t)),X,20))
        for q in(-1,1): t2=t+q*.42; L+=tornillo((.029*X[0],.066*math.cos(t2),.066*math.sin(t2)),X,bpy.data.materials['Tornillo'],.0038,.003) if q>0 else []
    o=junta(n,L); o.data.transform(Matrix.Translation(c)); return o
def placa(w,l,g,H,k=44): # placa con agujeros de verdad: H=[(x,y,r)]
    q=[Vector((a*w/2,b*l/2)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; E=[[0,1,2,3]]
    for x,y,r in H: m=k if r>.02 else 16; i=len(q); q+=[Vector((x+r*math.cos(2*math.pi*j/m),y+r*math.sin(2*math.pi*j/m))) for j in range(m)]; E.append(list(range(i,i+m)))
    v,_,f,_,_,_=delaunay_2d_cdt(q,[],E,0,1e-7); fs=[]
    for t in f:
        c=sum((v[i] for i in t),Vector((0,0)))/len(t)
        if all((c.x-x)**2+(c.y-y)**2>(r*.985)**2 for x,y,r in H): fs.append(tuple(t))
    n=len(v); ed={}; 
    for t in fs:
        for a,b in zip(t,t[1:]+t[:1]): ed[(a,b)]=1
    bo=[(a,b) for a,b in ed if (b,a) not in ed]; return [(p.x,p.y,g) for p in v]+[(p.x,p.y,0) for p in v],fs+[(b,a,n+a,n+b) for a,b in bo]
def rotulo_v8(s,M):
    from detalle import rotulo
    n=Vector((s*.7071,0,-.7071)); c=Vector((s*.1975,-1.94,.3375)); return rotulo('v8','OPUS V8','SairaCondensed-800',.050,M['Mecanizado'],c+n*.0002,(0,s,0),(s*.7071,0,.7071),.0045,1.08)
def motor():
    from detalle import rotulo
    M=bpy.data.materials; AL,AC,CU,NE,TO=M['Fundido'],M['Mecanizado'],M['Tapa'],M['Plastico'],M['Tornillo']; ZC=.27; Y0,Y1=-2.20,-1.68; R={}
    CIL=[Y0+.075+i*.123 for i in range(4)]
    pr=[(-.10,.10),(.10,.10),(.13,.17),(.13,.27),(.265,.405),(.165,.505),(.03,.40),(-.03,.40),(-.165,.505),(-.265,.405),(-.13,.27),(-.13,.17)]; k=len(pr)
    o=malla('bl',[(x,y,z) for y in(Y0,Y1) for x,z in pr],[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],AL,False); w=o.modifiers.new('b','BEVEL'); w.width=.008; w.segments=3; L=[o]
    for i in range(9): y=Y0+.03+i*.058; L+=[caja('n',(s*.142,y,.215),(.02,.009,.12),AL,(0,0,0),.003) for s in(-1,1)]
    L.append(caja('carter',(0,(Y0+Y1)/2,.115),(.24,.48,.07),AC,(0,0,0),.012))
    for i in range(8): y=Y0+.03+i*.066; [L.extend(tornillo((s*.108,y,.150),(0,0,1),TO,.006)) for s in(-1,1)]
    for s in(-1,1):
        a=math.radians(45*s); u=Vector((math.sin(a),0,math.cos(a))); w=Vector((math.cos(a),0,-math.sin(a))); Q=lambda x,y,h:Vector((0,y,ZC-.02))+w*x+u*h; h0=.2965
        gr=.024; V,F=placa(.136,.512,gr,[(0,y-(Y0+Y1)/2,.0462) for y in CIL]+[(q*.0585,y+d_*.030-(Y0+Y1)/2,.0052) for y in CIL for q in(-1,1) for d_ in(-1,1)]); L.append(malla('pl',[Q(x,(Y0+Y1)/2+y,h0+z) for x,y,z in V],F,AC,False)); h0+=gr
        for y in CIL:
            L+=[torno('ca',[(.0448,-.024),(.0448,.0012),(.0456,.0020),(.0478,.0020),(.0486,.0010),(.0486,-.002)],M['Trompeta'],Q(0,y,h0),u,56),torno('pi',[(0,-.017),(.017,-.017),(.021,-.0145),(.037,-.0145),(.040,-.0165),(.0436,-.0165),(.0436,-.055)],AC,Q(0,y,h0+(.011,.002,.008,.0)[(CIL.index(y)+(2 if s>0 else 0))%4]),u,56)]
        for i in range(5): y=Y0+.018+i*.121; L+=[torno('es',[(.0050,-.004),(.0050,.016),(.0040,.018),(0,.018)],TO,Q(q*.058,y,h0),u,14) for q in(-1,1)]
        for i in range(3): L.append(torno('ta',[(.019,0),(.019,.0035),(.017,.0045),(.0145,.0015),(0,.0015)],M['Laton'],(s*.130,Y0+.12+i*.14,.220),(s,0,0),32))
        L.append(rotulo_v8(s,M))
    tp=[(-.085,.115),(.085,.115),(.112,.175),(.112,.262),(.205,.372),(.150,.432),(.03,.345),(-.03,.345),(-.150,.432),(-.205,.372),(-.112,.262),(-.112,.175)]; k=len(tp)
    o=malla('td',[(x,y,z) for y in(Y0-.016,Y0+.004) for x,z in tp],[tuple(range(k))[::-1]]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],AL,False); q=o.modifiers.new('b','BEVEL'); q.width=.006; q.segments=3; L.append(o)
    for i,(x,z) in enumerate(tp):
        x1,z1=tp[(i+1)%k]; m_=max(1,round(math.hypot(x1-x,z1-z)/.062))
        for j in range(m_): e=j/m_; X_,Z_=x+(x1-x)*e,z+(z1-z)*e; L+=tornillo((X_*.93,Y0-.016,.27+(Z_-.27)*.93),(0,-1,0),TO,.0052,.005)
    for x,z,r in((0,.27,.052),(.128,.398,.030),(-.128,.398,.030)): L+=[torno('sa',[(r*1.12,0),(r*1.12,.006),(r,.012),(r*.72,.012),(r*.70,.006),(r*.36,.006),(r*.34,.022),(r*.28,.024),(0,.024)],AC if r>.05 else AL,(x,Y0-.016,z),(0,-1,0),56)]+[t_ for i in range(6) for t_ in tornillo((x+r*.86*math.cos(i*math.pi/3),Y0-.028,z+r*.86*math.sin(i*math.pi/3)),(0,-1,0),TO,.0036,.003)]
    from detalle import rotulo; L.append(rotulo('op','OPUS','Michroma',.022,AC,(0,Y0-.0162,.170),(1,0,0),(0,0,1),.004,1.05))
    # valle del bloque: nervios, taqués, galería de aceite, sensores y la cilindrada fundida
    for s in(-1,1):
        d=Vector((s*.789,0,.614)); w=Vector((-s*.614,0,.789)); W=lambda q,y,h=0.:Vector((s*.03,y,.40))+d*q+w*h; ro=(0,-s*.661,0)
        for i in range(5): y=Y0+.0135+i*.123; L+=[caja('ne',W(.086,min(max(y,Y0+.012),Y1-.012),.004),(.150,.0075,.016),AL,ro,.0028)]
        L.append(caja('la',W(.150,(Y0+Y1)/2,.002),(.012,.50,.010),AL,ro,.003))
        for i,y in enumerate(CIL):
            if s<0 and i<2: L.append(rotulo('ci',('V8','5.6')[i],'SairaCondensed-800',.068,AC,W(.078,y,.0004),(-d.x,0,-d.z),(0,1,0),.0036,1.04)); continue
            for q in(-1,1): L+=[torno('tq',[(.0160,-.002),(.0160,.0085),(.0148,.0100),(.0112,.0100),(.0104,.0092),(.0104,.0010),(0,.0010)],AC,W(.092,y+q*.026),w,40),torno('tq',[(.0098,.001),(.0098,.0062),(.0088,.0072),(0,.0072)],TO,W(.092,y+q*.026),w,32)]
            L+=tornillo(W(.044,y,0),w,TO,.0056,.0055)
    L.append(tubo('ga',[(0,Y0+.014,.4125),(0,(Y0+Y1)/2,.4125),(0,Y1-.014,.4125)],.0098,M['Laton'],6,tapa=True))
    for i in range(6): y=Y0+.05+i*.084; L.append(torno('ab',[(.0100,-.006),(.0128,-.0052),(.0134,-.004),(.0134,.004),(.0128,.0052),(.0100,.006)],TO,(0,y,.4125),(0,1,0),32))
    for i,y in enumerate((CIL[1]+.0615,CIL[2]+.0615)): L+=[torno('se',[(.0135,0),(.0135,.013),(.0115,.0155),(.0065,.0155),(0,.0155)],NE,(0,y,.4215),(0,0,1),36)]+tornillo((0,y,.4365),(0,0,1),TO,.0062,.006)+[tubo('ca',[(.010,y,.430),(.030,y+.012,.440),(.022,y+.06,.437),(.016,Y1-.03,.436),(.014,Y1+.004,.432)],.0030,M['Cable'],10)]
    R['Motor bloque']=L
    for s in(-1,1):
        a=math.radians(45*s); u=Vector((math.sin(a),0,math.cos(a))); w=Vector((math.cos(a),0,-math.sin(a))); P=lambda x,y,h:Vector((0,y,ZC-.02))+w*x+u*h; rot=(0,a,0); ym=(Y0+Y1)/2
        L=[caja('cu',P(0,ym,.300),(.165,.515,.085),AC,rot,.006)]
        for i,y in enumerate(CIL): L+=tornillo(P(.072*s,y+.055,.343),u,TO,.0065)+tornillo(P(-.072*s,y+.055,.343),u,TO,.0065)
        t=caja('tp',P(0,ym,.372),(.128,.50,.062),CU,rot,.018,5); L.append(t)
        for j in range(7): L.append(caja('al',P(-.036+.012*j,ym,.404),(.005,.40,.007),CU,rot,.002))
        for y in CIL: # bobinas y bujías
            L+=[caja('bo',P(.0,y,.415),(.040,.052,.030),NE,rot,.006),torno('bu',[(.013,0),(.013,.012),(.010,.018),(0,.018)],AC,P(0,y,.430),u,24)]+tornillo(P(.028,y+.018,.405),u,TO,.0045)
            L.append(tubo('ca',[P(-.02*s,y,.425),P(-.05*s,y,.445),P(-.075*s,y+.02,.42),P(-.085*s,y+.06,.40)],.0042,M['Cable']))
        for i in range(6): y=Y0+.025+i*.094; [L.extend(tornillo(P(q*.058,y,.392),u,TO,.0055)) for q in(-1,1)]
        R['Culata '+('izq' if s<0 else 'der')]=L
        # colectores 4 en 1
        L=[caja('br',P(.088*s,ym,.300),(.010,.49,.066),AC,rot,.003)]; fin=Vector((s*.345,-1.60,.175))
        for i,y in enumerate(CIL): p=P(.092*s,y,.300); L+=[tubo('co',[p,p+w*s*.05,p+w*s*.105+Vector((0,.01,-.02)),Vector((s*(.40+.008*i),y+.05,.30-.012*i)),Vector((s*(.385-.004*i),y*.5+fin.y*.5-.02,.215)),fin+Vector((.018*(i%2*2-1),-.06,.018*(i//2*2-1))),fin+Vector((.014*(i%2*2-1),.0,.014*(i//2*2-1)))],.0185,M['Escape'],20)]+tornillo(P(.095*s,y+.032,.322),w*s,TO,.006)+tornillo(P(.095*s,y-.032,.278),w*s,TO,.006)
        L.append(torno('cl',[(.044,0),(.046,.03),(.032,.10),(.032,.14)],M['Escape'],fin-Vector((0,.01,0)),(0,1,0),40)); R['Colector '+('izq' if s<0 else 'der')]=L
    # admisión: ocho trompetas de aluminio sobre cuerpos de mariposa
    L=[caja('ba',(0,(Y0+Y1)/2,.455),(.17,.50,.05),AL,(0,0,0),.012)]
    for i,y in enumerate(CIL):
        for s in(-1,1): d=Vector((s*.22,0,1)).normalized(); p=Vector((s*.050,y+.018*s,.478)); L+=[torno('cm',[(.034,0),(.034,.040),(.029,.043)],AC,p,d,40),torno('tr',[(.026,0),(.026,.055),(.0265,.085),(.029,.108),(.035,.125),(.044,.133),(.046,.131),(.044,.128),(.034,.119),(.0275,.103),(.024,.080),(.0235,.0)],M['Trompeta'],p+d*.043,d,48),torno('ma',[(0,.002),(.0235,.002),(.0235,0)],M['Laton'],p+d*.05,(d+Vector((0,.55,0))),32)]+tornillo(p+Vector((s*.040,0,.006)),d,TO,.005)
    for s in(-1,1): L.append(tubo('ri',[(s*.108,Y0+.02,.497),(s*.108,-1.94,.497),(s*.108,Y1-.02,.497)],.010,M['Anodizado'],8,tapa=True))
    for y in CIL:
        for s in(-1,1): L.append(torno('in',[(.008,0),(.008,.03),(.006,.045),(0,.045)],M['Laton'],(s*.105,y,.455),(0,0,1),20))
    R['Admision']=L
    # frente: poleas, correa y alternador
    L=[]; PO=[(0,.27,.075),(.17,.27,.045),(.12,.41,.038),(-.12,.41,.038),(-.17,.27,.045)]; yf=Y0-.030
    for x,z,r in PO:
        ps=[(0,.030),(r*.34,.030),(r*.36,.020),(r*.80,.016),(r*.86,.030)]+[(r*(1 if q%2 else .93),.030-.004*(q//1)*.8) for q in range(9)]+[(r*.9,-.004),(0,-.004)]; L+=[torno('po',ps,AC,(x,yf,z),(0,-1,0),64)]+tornillo((x,yf-.031,z),(0,-1,0),TO,.009)
    H=[]
    for i,(x,z,r) in enumerate(PO): # contorno de la correa
        x0,z0,r0=PO[i-1]; x1,z1,r1=PO[(i+1)%5]; a0=math.atan2(z-z0,x-x0)-math.pi/2; a1=math.atan2(z1-z,x1-x)-math.pi/2
        while a1<a0: a1+=2*math.pi
        H+=[(x+(r+.002)*math.cos(a0+(a1-a0)*j/14),z+(r+.002)*math.sin(a0+(a1-a0)*j/14)) for j in range(15)]
    k=len(H); L.append(malla('cor',[(x*(1+q*.0),yy,z) for q,yy in((0,yf-.027),(0,yf-.003)) for x,z in H]+[(x+(.005*x/max(.05,abs(x)+.05)),yy,z+.004*(1 if z>.3 else -1)) for yy in(yf-.027,yf-.003) for x,z in H],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+[(2*k+i,3*k+i,3*k+(i+1)%k,2*k+(i+1)%k) for i in range(k)]+[(i,2*k+i,2*k+(i+1)%k,(i+1)%k) for i in range(k)],M['Goma'],True))
    L+=[torno('alt',[(0,.10),(.03,.10),(.055,.085),(.058,.06),(.058,.02),(.05,0),(0,0)],AL,(.17,yf+.10,.27),(0,-1,0),40)]; R['Correa']=L
    # radiador con ventilador
    L=[caja('ra',(0,-2.292,.375),(.80,.033,.27),NE,(0,0,0),.008)]; 
    for i in range(37): L.append(caja('al',(0,-2.311,.250+i*.0069),(.73,.010,.0016),AC,(.5,0,0),0))
    for s in(-1,1): L.append(caja('de',(s*.385,-2.288,.375),(.045,.045,.275),AC,(0,0,0),.012))
    L.append(tubo('mg',[(.34,-2.28,.48),(.29,-2.23,.525),(.16,-2.20,.53),(.09,-2.18,.49)],.019,M['Goma'],16)); R['Radiador']=L
    return R
def escapes():
    M=bpy.data.materials; R={}
    for s in(-1,1):
        L=[tubo('lin',[(s*.345,-1.47,.175),(s*.345,-1.35,.15),(s*.32,-1.1,.118),(s*.30,-.6,.115),(s*.30,.3,.115),(s*.30,.95,.125),(s*.33,1.2,.17)],.031,M['Escape largo'],24),torno('sil',[(.030,0),(.072,.022),(.082,.04),(.082,.30),(.072,.318),(.030,.34)],M['Mecanizado'],(s*.36,1.18,.215),(.10*s,1,.02),56)]
        for q in(0,.03,.27,.30): L.append(torno('ab',[(.0835,0),(.0850,.003),(.0850,.009),(.0835,.012)],M['Tornillo'],Vector((s*.36,1.18,.215))+Vector((.10*s,1,.02)).normalized()*(.04+q*.8),(.10*s,1,.02),56))
        for j in(-1,1): # dos salidas por lado, quemadas
            x=s*.440+j*.068; L+=[tubo('sa',[(s*.40,1.50,.222),(s*.415+j*.02,1.60,.225),(x,1.70,.235),(x,1.80,.24)],.030,M['Escape'],16),torno('bo',[(.044,0),(.050,.014),(.054,.20),(.0575,.214),(.0580,.220),(.0560,.225),(.0530,.224),(.0505,.214),(.0495,.16)],M['Salida'],(x,1.765,.235),(0,1,.02),72),torno('hol',[(.0495,.16),(.047,.05),(0,.045)],M['Hollin'],(x,1.765,.235),(0,1,.02),48),torno('nuc',[(.030,.05),(.034,.150),(.0355,.152),(.0355,.148),(.032,.05)],M['Escape'],(x,1.765,.235),(0,1,.02),48)]
        for o in L:
            if o.type=='MESH' and o.data.materials[0].name=='Salida': at=o.data.attributes.new('cal','FLOAT','POINT'); at.data.foreach_set('value',[max(0,min(1,(v.co.z-.02)/.20)) for v in o.data.vertices])
        R['Escape '+('izq' if s<0 else 'der')]=L
    return R
def suspension():
    M=bpy.data.materials; R={}
    for y,n in((-1.49,'del'),(1.32,'tra')):
        for s in(-1,1):
            a=Vector((s*.735,y,.30)); b=Vector((s*.60,y+.02,.70)); d=(b-a); l=d.length; d.normalize(); e1=d.orthogonal().normalized(); e2=d.cross(e1)
            L=[torno('am',[(0,0),(.022,0),(.026,.01),(.026,l*.52),(.020,l*.55),(.011,l*.56),(.011,l),(0,l)],M['Laton'],a,d,40),torno('pl',[(.03,l*.90),(.052,l*.90),(.054,l*.93),(.03,l*.95)],M['Anodizado'],a,d,40),torno('pl',[(.026,l*.16),(.052,l*.16),(.054,l*.13),(.026,l*.10)],M['Anodizado'],a,d,40)]
            L.append(tubo('mu',[a+d*(l*(.16+.74*i/90))+(e1*math.cos(i*7*2*math.pi/90)+e2*math.sin(i*7*2*math.pi/90))*.043 for i in range(91)],.0068,M['Muelle'],5,tapa=True))
            for z,x0,x1 in((.23,.40,.80),(.47,.46,.77)):
                L+=[tubo('br',[(s*x0,y+q*.17,z),(s*(x0+x1)/2,y+q*.09,z+.004),(s*x1,y+q*.012,z)],.0135,M['Mecanizado'],10,tapa=True) for q in(-1,1)]+[torno('ro',[(0,.020),(.022,.018),(.026,0),(.022,-.018),(0,-.020)],M['Tornillo'],(s*x1,y,z),(0,0,1),32)]+[torno('si',[(.012,-.022),(.022,-.022),(.022,.022),(.012,.022)],M['Goma'],(s*x0,y+q*.17,z),(0,1,0),28) for q in(-1,1)]
            L.append(caja('mg',(s*.80,y,.35),(.030,.07,.29),M['Fundido'],(0,0,0),.010)); R[f'Suspension {n} '+('izq' if s<0 else 'der')]=L
    return R
def marco(s,M):
    n=72; P=[]
    for i in range(n): a=2*math.pi*i/n; P.append((s*.440+math.copysign(abs(math.cos(a))**.62,math.cos(a))*.150,.240+math.copysign(abs(math.sin(a))**.62,math.sin(a))*.080))
    cx,cz=s*.440,.240; an=[(1.0,1.900),(1.0,1.952),(1.05,1.962),(1.10,1.957),(1.115,1.935),(1.115,1.86)]; v=[(cx+(x-cx)*k,y,cz+(z-cz)*k) for k,y in an for x,z in P]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(an)-1) for i in range(n)]
    a=malla('mar',v,f,M['Satinado']); c=malla('fon',[(x,1.935,z) for x,z in P],[tuple(range(n))],M['Hollin'],False); return junta('Marco escape '+('izq' if s<0 else 'der'),[a,c])
def barra(M): # piloto trasero de lado a lado, pegado a la chapa
    dg=bpy.context.evaluated_depsgraph_get(); o=bpy.data.objects['BodyRearPanelsColor1']; T=o.matrix_world.inverted(); P=[]
    for i in range(61):
        x=-.88+1.76*i/60; z=.735+.035*(abs(x)/.88)**2; ok,p,n,_=o.ray_cast(T@Vector((x,3,z)),(T.to_3x3()@Vector((0,-1,0))).normalized())
        if ok: P.append(o.matrix_world@p)
    b=nuevo('Piloto',(.25,.0,.0),.25,0.,Coat_Weight=1.); b.b.inputs['Emission Color'].default_value=(1,.010,.006,1); b.b.inputs['Emission Strength'].default_value=1.; b.m.cycles.emission_sampling='FRONT'
    return junta('BodyTailBarra',[tubo('ba',[p+Vector((0,.004,0)) for p in P],.0085,b.m,4,tapa=True)]+[tubo('ma',[p+Vector((0,.0,q*.017)) for p in P],.0065,M['Plastico'],4,tapa=True) for q in(-1,1)])
def materiales():
    pintura(); carbono(); fundido(); plastico(); metal('Mecanizado',(.72,.73,.75),.24,1.,(4,60,60)); metal('Tornillo',(.55,.56,.58),.20); metal('Trompeta',(.86,.87,.89),.10,.5,(40,40,2)); metal('Laton',(.88,.58,.22),.20); metal('Anodizado',(.55,.012,.02),.26); metal('Satinado',(.10,.10,.11),.34,.6); metal('Salida',(.80,.80,.82),.09,.3)
    g=nuevo('Tapa',(.42,.006,.010),.42,.1,Coat_Weight=.3); v=g.ruido(g.obj(),260,3,.7); g.bump(v,.8,.0018) # pintura rugosa de tapa
    nuevo('Muelle',(.62,.014,.018),.30,.0,Coat_Weight=.8); nuevo('Cable',(.62,.02,.02),.45); g=nuevo('Goma',(.010,.010,.011),.62); g.bump(g.ruido(g.obj(),300,3),.25,.0008)
    titanio('Escape',1,.42); titanio('Escape largo',1,2.6)
    # salidas: anillo azul-dorado junto a la boca y hollín dentro
    g=G(bpy.data.materials['Salida']); sp=g.n('SeparateXYZ'); g.l(g.n('NewGeometry').outputs['Position'],sp.inputs[0]); at=g.n('Attribute',attribute_name='cal'); g.l(g.rampa(g.M('ADD',at.outputs['Fac'],g.M('MULTIPLY',g.M('SUBTRACT',g.ruido(g.obj(),14,4),.5),.16)),[(0,(.80,.80,.82)),(.35,(.80,.78,.74)),(.55,(.86,.55,.20)),(.70,(.52,.12,.34)),(.84,(.09,.12,.60)),(1,(.10,.32,.62))]),g.b.inputs['Base Color'])
    g=nuevo('Hollin',(.012,.011,.010),.85); g.bump(g.ruido(g.obj(),240,4),.5,.002)
    cuero('Cuero',(.30,.006,.010),rombo=0); cuero('Cuero rombos',(.30,.006,.010),rombo=13.); ante('Ante',(.022,.022,.025)); ante('Moqueta',(.03,.03,.034))
    g=nuevo('Disco',(.60,.60,.62),.26,1.,Anisotropic=.8); sp=g.n('SeparateXYZ'); g.l(g.obj(),sp.inputs[0]); r=g.M('SQRT',g.M('ADD',g.M('MULTIPLY',sp.outputs[1],sp.outputs[1]),g.M('MULTIPLY',sp.outputs[2],sp.outputs[2]))); cb=g.n('CombineXYZ'); g.l(r,cb.inputs[0]); q=g.ruido(cb.outputs[0],700,3,.8); g.bump(q,.22,.0005); g.l(g.rango(q,.3,.7,.17,.36),g.b.inputs['Roughness'])
def monta(): # devuelve la raíz con todo cambiado
    root=load(); B=bpy.data.objects
    for a,b in(('WheelFrontL','WheelRearL'),('WheelFrontR','WheelRearR')): B[a].rotation_mode='XYZ'; B[b].rotation_mode='XYZ'; B[a].rotation_euler=B[b].rotation_euler
    bpy.context.view_layer.update(); materiales(); M=bpy.data.materials
    CA={'Paint 1 Carmine':'Pintura','Paint 2 Carmine':'Carbono','Material_2':'Plastico','Interior 1':'Ante','Interior 2':'Ante','Interior 3 Carmine':'Cuero','Hardware':'Mecanizado','Mechanical':'Plastico','Panel Sides':'Ante','Floormat':'Moqueta','Rim1':'Satinado','Rim2':'Satinado'}
    ES={'InteriorSeatsColor1':{'Interior 3 Carmine':'Cuero rombos'},'InteriorCage':{'Material_2':'Satinado'},'InteriorSeatsFrame1':{'Material_2':'Carbono'},'InteriorSeatsFrame2':{'Material_2':'Carbono'},'InteriorPillar':{'Material_2':'Carbono'},'BodyUnderside':{'Mechanical':'Carbono'},'InteriorFloor':{'Interior 1':'Carbono','Interior 2':'Carbono','Material_2':'Carbono','Mechanical':'Carbono'},'InteriorMid':{'Interior 1':'Carbono','Interior 2':'Carbono','Material_2':'Carbono','Mechanical':'Carbono'},'BodyHoodInterior01':{'Material_2':'Carbono'},'InteriorSteeringBase':{'Material_2':'Mecanizado'},'InteriorSteeringWheel04':{'Material_2':'Mecanizado'},'InteriorPedalAccel':{'Floormat':'Mecanizado'},'InteriorPedalBrake':{'Floormat':'Mecanizado'},'Axles':{'Mechanical':'Mecanizado'}}
    for o in list(B):
        if o.type!='MESH': continue
        o.data=o.data.copy()
        for i,m in enumerate(o.data.materials):
            q=ES.get(o.name,{}).get(m.name if m else '',CA.get(m.name if m else ''))
            if q: o.data.materials[i]=M[q]
    for m in M: # fuera la marca del neumático (color y relieve)
        if m.name.startswith('Tireside'):
            g=nuevo(m.name,(.013,.013,.014),.55); g.bump(g.ruido(g.obj(),260,3),.22,.0008); sp=g.n('SeparateXYZ'); g.l(g.obj(),sp.inputs[0]); rr=g.M('SQRT',g.M('ADD',g.M('MULTIPLY',sp.outputs[1],sp.outputs[1]),g.M('MULTIPLY',sp.outputs[2],sp.outputs[2]))); g.bump(g.M('SMOOTH_MAX',g.M('SINE',g.M('MULTIPLY',rr,520.)),0,.3),.35,.0016)
    N=[]
    for w in('FrontL','FrontR','RearL','RearR'):
        o=B[f'Wheel{w}BrakeDisc']; P=[o.matrix_world@Vector(c) for c in o.bound_box]; c=sum(P,Vector())/8; c=Vector((math.copysign(.939 if 'Front' in w else .945,c.x),-1.485 if 'Front' in w else 1.314,.384)); bpy.data.objects.remove(o); n=disco(f'Wheel{w}BrakeDisc',c,M['Disco'],M['Satinado']); N.append(n)
    bpy.data.objects.remove(B['Engine'])
    o=B['BodyPanelsColor2']; T=o.matrix_world.inverted() # orificios ovalados con marco para los escapes
    for s in(-1,1): N.append(marco(s,M))
    for R in(motor(),escapes(),suspension()):
        for n,L in R.items(): N.append(junta(n,L))
    N.append(barra(M)); from detalle import todo; N+=todo(root)
    for n in N: q=n.matrix_world.copy(); n.parent=root; n.matrix_parent_inverse=root.matrix_world.inverted()
    return root,N
