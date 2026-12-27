# la cruz, rehecha: roca mojada con piedras y charco, paño de lino y soga simulados, melena nueva, María, Juan y la Magdalena al pie
import camino,corona2; from camino import *; import escenas,calvario; from lino2 import *; from cabezas_pelo import melena3,mate; from corona2 import puntas; from figura import pelo; from copy import deepcopy
ALT=.42 # la cruz, más alta que antes
PC=(.0,-1.95,.62,.80) # charco: centro y radios
def loma(x,y): # la misma loma de antes (los postes siguen clavados en su sitio), con una terraza para el charco
    r=np.hypot(x,y); h=1.7*(np.exp(-(r/7.5)**2)-1); B=np.exp(-(((x-PC[0])/1.55)**2+((y-PC[1])/1.45)**2)**2); return h*(1-.8*B)+(-.085)*.8*B
def relieve2(x,y):
    x,y=np.asarray(x,float).ravel(),np.asarray(y,float).ravel(); Q=np.stack([x,y,0*x],1); r=np.hypot(x,y); h0=loma(x,y); pie_=np.exp(-(r/1.35)**4); lej=ss(r,1.2,4.5)
    cr=1-np.sqrt(fbm(Q*.80+3.3,5)**2+.004)*2.1; pl=fbm(Q*2.3+14.7,4); est=np.abs(((cr*3.3+pl*.5)%1)-.5)*2
    h=(.150*cr+.030*est+.055*pl)*(.30+.70*lej)*(1-.72*pie_)+.014*(1-np.sqrt(fbm(Q*4.7+8.1,4)**2+.012)*2.2)+.018*fbm(Q*8.3+2.2,4)+.007*fbm(Q*27,3)
    q=np.exp(-(((x-PC[0]+.10*fbm(Q*1.7,3))/PC[2])**2+((y-PC[1]+.12*fbm(Q*1.5+9,3))/PC[3])**2)**2); bo=np.exp(-((np.hypot((x-PC[0])/PC[2],(y-PC[1])/PC[3])-1.32)/.26)**2); h=h*(1-.75*q)-.105*q+.030*bo; z=h0+h; zw=-.098; W_=np.exp(-(((x-PC[0])/1.05)**2+((y-PC[1])/1.2)**2)**3)>.35; ag=np.where(W_,zw,h0+.060*fbm(Q*.6+23.,3)*lej-.022+.016*lej)
    return np.maximum(z,ag),ss(ag-z,-.003,.007)
def suelo2():
    gx=rejilla(.0125,0,-2.7,2.7,40); gy=rejilla(.0125,0,-6.3,1.6,40); X,Y=np.meshgrid(gx,gy); h,ag=relieve2(X,Y); nx=len(gx); ix=np.arange((len(gy)-1)*nx).reshape(-1,nx)[:,:-1].ravel(); o=malla('Suelo',np.stack([X.ravel(),Y.ravel(),h],1),np.stack([ix,ix+1,ix+nx+1,ix+nx],1),barro(),dict(charco=ag)); print('suelo',X.shape,flush=True); return o
def piedras2(mt,evita,postes):
    g=np.random.default_rng(33); VV=[];FF=[];TT=[]; k=0
    def pon(W,F,x,y,r,z,tumba,hund):
        nonlocal k
        for a in range(len(x)):
            q=g.normal(size=4); q/=np.linalg.norm(q); M=np.array(Quaternion(q.tolist()).to_matrix()) if tumba else np.array((Quaternion((0,0,1),g.random()*6.28)@Quaternion((1,0,0),g.normal()*.35)@Quaternion((0,1,0),g.normal()*.35)).to_matrix()); P=(W[a%len(W)]*r[a])@M.T; P[:,2]-=P[:,2].min(); P+=np.array([x[a],y[a],z[a]-P[:,2].max()*(hund+.30*g.random())]); VV.append(P); FF.append(F+k); TT.append(np.full(len(P),g.random())); k+=len(P)
    for sub,n,r0,r1,ca in((4,70,.09,.30,1),(3,2300,.022,.085,1),(2,26000,.006,.024,0)):
        V,F=ico(sub); W=cantos(g,V,14); m=n*5; y=-7.6+11.*g.random(m)**1.0; x=(g.random(m)*2-1)*(.36*np.maximum(y+9.2,.4)+.5); de=fbm(np.stack([x,y,0*x],1)*.8+60,3); ok=np.ones(m,bool)
        if ca: ok&=((x-PC[0])/PC[2])**2+((y-PC[1])/PC[3])**2>(1.35 if sub==4 else .95)
        for (cx,cy,rr) in evita: ok&=np.hypot(x-cx,y-cy)>(rr+.12 if sub==4 else rr if sub==3 else rr*.3)
        ok&=de+.16*g.normal(size=m)>(.05 if sub==4 else .0 if sub==3 else -.08); i=np.flatnonzero(ok)[:n]; r=r0*(r1/r0)**(g.random(len(i))**2.4); pon(W,F,x[i],y[i],r,relieve2(x[i],y[i])[0],sub<4,.28)
    V,F=ico(4); W=cantos(g,V,18) # cuñas de piedra alrededor de los postes
    for px,py,z0,n in postes: a=np.arange(n)/n*6.283+g.normal(size=n)*.12; r=.15+.05*g.random(n); x=px+(r+.02)*np.cos(a); y=py+r*np.sin(a); pon(W,F,x,y,.075+.055*g.random(n),relieve2(x,y)[0]+z0,True,.12); a=g.random(n)*6.28; x=px+.12*np.cos(a); y=py+.12*np.sin(a); pon(W,F,x[:n//2],y[:n//2],.05+.04*g.random(n//2),relieve2(x,y)[0][:n//2]+z0+.05,True,.05)
    return malla('Piedras',np.concatenate(VV),np.concatenate(FF),mt,dict(tono=np.concatenate(TT)))
def tela(nm,col,mojado=.5): # manto empapado, dibujo pegado a la tela
    m=tejido(nm,col,.85,.0,700); nt=m.node_tree; L=nt.links.new; at=nd(nt,'Attribute',attribute_name='rest').outputs['Vector']
    for l in list(nt.links):
        if l.from_node.type=='TEX_COORD': s=l.to_socket; nt.links.remove(l); L(at,s)
    b=nt.nodes['Principled BSDF']; c0=b.inputs['Base Color'].links[0].from_socket; sx=nt.nodes.new('ShaderNodeSeparateXYZ'); L(at,sx.inputs[0]); n=nd(nt,'TexNoise',Scale=6,Detail=5); L(at,n.inputs['Vector']); z=math_(nt,'ADD',sx.outputs[1],math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',n.outputs[0],.5),.7)); c=mezcla(nt,ramp(nt,z,.25,.75,mojado,0),c0,tuple(x*.35 for x in col)); c=mezcla(nt,ramp(nt,z,1.25,1.72,0,.75),c,(.045,.032,.023)); L(c,b.inputs['Base Color']); L(ramp(nt,z,.2,.8,.45,.8),b.inputs['Roughness']); return m
def manto_mag(Q,r0=33): # el manto de la Magdalena, sin capucha: queda sobre los hombros
    F=Q['magdalena_Mf']; nu=230; V=Q['magdalena_Mv']; fi=np.arange(len(F))//(nu-1); k=fi>=r0; return F[k],k
def dolientes():
    Q=np.load(A0+'dolientes.npz'); pi=mat('PielD',(.36,.20,.13),.5)[0]; CO=dict(maria=((.017,.030,.080),(.12,.03,.025)),juan=((.150,.017,.012),(.03,.05,.03)),magdalena=((.165,.082,.034),(.06,.03,.02)))
    for nm,(x,y),mira in(('maria',(-1.02,-.78),(0,-.05)),('juan',(.88,-.50),(0,-.05)),('magdalena',(.27,-.55),(.0,.02))):
        z=float(relieve2([x],[y])[0][0]); pr=[obj('CuerpoD',Q[nm+'_cuerpo'],[tuple(f) for f in Q[nm+'_cara'].tolist()],pi,1)]
        for k in 'TM':
            if nm+f'_{k}v' in Q.files: pr.append(obj('Tela'+k,Q[nm+f'_{k}v'],[tuple(f) for f in (manto_mag(Q)[0] if nm+k=='magdalenaM' else Q[nm+f'_{k}f']).tolist()],tela('T'+nm+k,CO[nm][k=='T']),1,dict(rest=Q[nm+f'_{k}r'])))
        if nm in('juan','magdalena'): # pelo: Juan media melena; la Magdalena, larga y suelta por encima del manto
            import dolientes_pose,cabello; antes=set(bpy.data.objects); j=Jesus(dolientes_pose.JUAN if nm=='juan' else dolientes_pose.MAGDALENA,ojos=False,semilla=8,raiz=(0,0,-float(Q[nm+'_z0'])))
            if nm=='juan': corona2._m(j,1700,9,largo=.19); cabello.mechones(j.pel,9,5.,(.0075,.0042,.0028),(.080,.043,.025))
            else:
                V=Q['magdalena_Mv']; F=manto_mag(Q)[0]; no=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); ce=V[F].mean(1); eje=np.array([float(j.hw[0]),float(j.hw[1])+.10]); si=np.sign(((ce[:,:2]-eje)*no[:,:2]).sum(1).mean()); F=F if si>0 else F[:,::-1]; j.bvh=BVHTree.FromPolygons(np.concatenate([j.v,V]).tolist(),[tuple(f) for f in j.caras]+[tuple(f) for f in (F+len(j.v)).tolist()])
                corona2._m(j,60,2,largo=.2); bpy.data.objects.remove(j.pel); g_=j.rg; n_=2300; p_,m_,r_=j.raices(j.cuero,n_); l_=np.sign(r_[:,0]+g_.normal(size=n_)*.004); d_=np.stack([l_*(.75-.35*g_.random(n_)),.80+.35*g_.random(n_),.25*g_.random(n_)],1); d_=d_-m_*(d_*m_).sum(1)[:,None]*.85+m_*.12; G_=j.crece(p_,m_,d_,.62*(.72+.40*g_.random(n_)),34,grav=.24,sep=.0040,g=(0,.42,-1)); H=puntas(j,j.hijos(cabello.rizo(j,G_,.0100),9,.0046,.26,.0022),.35); j.pel=pelo('Melena',H,.000058); cabello.luce(j.pel.data.materials[0],(1.,.50,.22),.13); cabello.mechones(j.pel,9,7.,(.018,.0068,.0033),(.120,.043,.018))
            pr+=list(set(bpy.data.objects)-antes); hc=j.pel.data; X=np.empty(len(hc.points)*3,np.float32); hc.attributes['position'].data.foreach_get('vector',X); fp=np.empty(len(hc.curves),np.int32); hc.curves.foreach_get('first_point_index',fp); X=X.reshape(-1,3)[fp]; cu=pr[0]; from scipy.spatial import cKDTree # el cuero cabelludo toma el tono del pelo: nada de calvas entre mechones
            q=cu.data.attributes.new('cue','FLOAT','POINT'); q.data.foreach_set('value',(1-ss(cKDTree(X).query(Q[nm+'_cuerpo'])[0],.010,.021)).astype(np.float32)); m=pi.copy(); m.name='PielC'+nm; cu.data.materials[0]=m; nt=m.node_tree; b=nt.nodes['Principled BSDF']; col=(.022,.011,.007) if nm=='juan' else (.034,.0125,.0058); f=nd(nt,'Attribute',attribute_name='cue').outputs['Fac']; s0=b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else tuple(b.inputs['Base Color'].default_value)[:3]; nt.links.new(mezcla(nt,f,s0,col),b.inputs['Base Color']); nt.links.new(math_(nt,'SUBTRACT',.5,math_(nt,'MULTIPLY',f,.45)),b.inputs['Specular IOR Level'])
        dx,dy=mira[0]-x,mira[1]-y; a=math.atan2(dx,-dy); e=bpy.data.objects.new('D_'+nm,None); bpy.context.collection.objects.link(e); e.location=(x,y,z-.03); e.rotation_euler.z=a; e.scale=(.925,)*3 if nm!='juan' else (1.,)*3
        for o in pr: o.parent=e
MUSCULO={'torso/torso-muscle-pectoral-incr':.85,'stomach/stomach-tone-incr':1.0,'torso/torso-muscle-dorsi-incr':.45}
PEZ=(.0877,-.1324,1.2647)
def anatomia(o,k=1.): # costillas, arco costal, vientre hundido, esternón y pezones, sobre la malla ya subdividida
    me=o.data; n=len(me.vertices); P=np.empty(n*3,np.float32); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); N=np.empty(n*3,np.float32); me.vertices.foreach_get('normal',N); N=N.reshape(-1,3); R=np.empty(n*3,np.float32); me.attributes['rest'].data.foreach_get('vector',R); x,y,z=R.reshape(-1,3).T; ax=np.abs(x); de=1-ss(y,-.02,.055)
    zc=1.172-.118*np.clip(ax/.13,0,1.3)**1.25; ca=ss(ax,.030,.075)*(1-ss(ax,.150,.178))*ss(z,zc-.002,zc+.022)*(1-ss(z,1.195,1.250)); fi=(z-.36*ax+.004*np.sin(ax*60)+.0035*np.sin(z*61+1)+.0025*np.sin(x*37))/.0305; cr=np.cos(2*np.pi*fi)*.5+.5; A=.0033*ca*(cr**.75-.55)
    A+=-.0105*ss(zc-z,-.022,.055)*(1-ss(zc-z,.085,.150))*np.exp(-(ax/.118)**4)*ss(z,1.005,1.045); A+=.0016*np.exp(-((z-zc-.008)/.014)**2)*ss(ax,.012,.04)*(1-ss(ax,.12,.15)) # borde de las costillas
    A+=-.0030*np.exp(-(x/.011)**2)*ss(z,1.175,1.205)*(1-ss(z,1.35,1.395)); px,_,pz=PEZ; d=np.hypot(ax-px,z-pz); A+=.0028*np.exp(-(d/.0042)**2)+.0010*np.exp(-(d/.011)**2)
    P=P+N*(A*de*k)[:,None]; me.vertices.foreach_set('co',P.astype(np.float32).ravel()); me.update(); at=me.attributes.new('areola','FLOAT','POINT'); at.data.foreach_set('value',(np.exp(-(d/.0125)**4)*de).astype(np.float32)); at=me.attributes.new('hueco','FLOAT','POINT'); at.data.foreach_set('value',(ca*(1-cr)*de).astype(np.float32))
    nt=me.materials[0].node_tree; b=nt.nodes['Principled BSDF']; L_=nt.links.new; s0=b.inputs['Base Color'].links[0].from_socket; c=mezcla(nt,math_(nt,'MULTIPLY',nd(nt,'Attribute',attribute_name='areola').outputs['Fac'],.80),s0,(.20,.070,.048)); c=mezcla(nt,math_(nt,'MULTIPLY',nd(nt,'Attribute',attribute_name='hueco').outputs['Fac'],.28),c,(.20,.075,.048)); L_(c,b.inputs['Base Color'])
def azotes(j): # marcas de la flagelación: finas, por el torso, los hombros y los muslos
    from scipy.spatial import cKDTree
    g=np.random.default_rng(17); c=j.c; R=c.V[j.T].mean(1); no=j.nt; ok=(R[:,2]>.78)&(R[:,2]<1.40)&(np.abs(R[:,0])<.40)&(no[:,1]<.45); i=np.flatnonzero(ok); w=j.at[i]/j.at[i].sum(); me=j.o.data; P=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); K=cKDTree(P); az=np.zeros(len(P))
    for t in g.choice(i,64,p=w):
        p=Vector(j.v[j.T[t]].mean(0)); a=g.choice([-1,1])*math.radians(g.uniform(12,55)); d=Vector((math.cos(a),0,math.sin(a))); L=g.uniform(.03,.105); n=int(L/.0015); am=g.uniform(.45,1.); cu=g.normal()*.004; Q=[]
        for k in range(n):
            q,m,_,_=j.bvh.find_nearest(p)
            if q is None: break
            d=(d-m*d.dot(m)).normalized(); d=(d+m.cross(d)*cu).normalized(); Q.append(np.array(q)); p=q+d*.0015
        for k,q in enumerate(Q):
            r=.0030*(.55+.75*math.sin(math.pi*(k+.5)/len(Q))); x=K.query_ball_point(q,r*2.4)
            if x: az[x]=np.maximum(az[x],am*np.exp(-(np.linalg.norm(P[x]-q,axis=1)/r)**2*.75))
        if g.random()<.40 and Q: # un hilo de sangre
            q0,w0=j.reguero(Q[len(Q)//2],g.uniform(.02,.075),.0026)
            for q,r in zip(q0,w0):
                x=K.query_ball_point(q,r*2.4)
                if x: az[x]=np.maximum(az[x],.95*np.exp(-(np.linalg.norm(P[x]-q,axis=1)/r)**2*.75))
    at=me.attributes.new('azote','FLOAT','POINT'); at.data.foreach_set('value',az.astype(np.float32)); nt=me.materials[0].node_tree; b=nt.nodes['Principled BSDF']; L_=nt.links.new; s0=b.inputs['Base Color'].links[0].from_socket; re=nd(nt,'Attribute',attribute_name='rest').outputs['Vector']; n=nd(nt,'TexNoise',Scale=120,Detail=4); L_(re,n.inputs['Vector']); f=nd(nt,'Attribute',attribute_name='azote').outputs['Fac']; am=ramp(nt,math_(nt,'ADD',f,math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',n.outputs[0],.5),.45)),.12,.55,0,.62); c1=mezcla(nt,am,s0,(.23,.040,.030)); L_(mezcla(nt,ramp(nt,math_(nt,'ADD',f,math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',n.outputs[0],.5),.5)),.60,.92,0,.85),c1,(.085,.006,.005)),b.inputs['Base Color'])
def _calvario2(lad=True,ALT=ALT,charco_=False):
    _s=escenas.suelo; _ps=set(); escenas.suelo=lambda *a,**k:None; ob=calvario.obj; oe=escenas.obj; heridas=[]
    def obj_(nm,v,f,m=None,sub=0,attrs={}): # el paño viejo se cambia por el nuevo
        if nm=='Pano': raiz=np.array((0,0,Z0+ALT)); return pano2(raiz,'Lino',(.45,.385,.29),HER)
        if nm=='PanoL': return pano2((0,0,Z0),'LinoL',(.23,.18,.13))
        return ob(nm,v,f,m,sub,attrs)
    cu=Jesus.cuerpo; HER=[]
    def cuerpo_(s,T=(),*a,**k):
        if len(T): HER.extend([t for t in T if t[0][:,2].max()<Z0+ALT+1.30 and t[0][:,2].min()>Z0+ALT+.70 and t[0][:,0].max()<-.02]) # la sangre del costado mancha también la tela
        return cu(s,T,*a,**k)
    cr=escenas.crucificado; ld=escenas.ladron; escenas.crucificado=lambda *a,**k:cr(*a,raiz=(0,0,Z0+ALT),**k); escenas.ladron=lambda x,y,sem,g:ld(2.72 if x>0 else -2.38,y,sem,g)
    F0=dict(FORMA); FORMA.update(MUSCULO); global PEZ; c_=Cuerpo(FORMA); i_,d_=target('breast/nipple-size-incr'); q_=i_[np.linalg.norm(d_,axis=1).argsort()[-12:]]; PEZ=(float(np.abs(c_.V[q_][:,0]).mean()),float(c_.V[q_][:,1].mean()),float(c_.V[q_][:,2].mean())); print('pezon',PEZ,flush=True); calvario.obj=obj_; escenas.obj=obj_; Jesus.cuerpo=cuerpo_; Jesus.melena=melena3
    try: j=_c0(lad)
    finally: FORMA.clear(); FORMA.update(F0); escenas.crucificado=cr; escenas.ladron=ld; calvario.obj=ob; escenas.obj=oe; Jesus.cuerpo=cu; Jesus.melena=corona2._m; escenas.suelo=_s
    azotes(j); anatomia(j.o)
    for o in bpy.data.objects:
        if o.name.startswith('Cuerpo') and o is not j.o and 'rest' in o.data.attributes: anatomia(o)
    mate()
    if charco_: suelo3(); return j
    suelo2()
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.location.z+=ALT*.85
    P=[(0,.09+0,0,18)]; ev=[(0,.05,.20),(-1.02,-.78,.34),(.88,-.50,.34),(.27,-.55,.36)]
    for x,y,g in((-2.38,4.3,.12),(2.72,4.7,-.12)): P.append((x-.16*math.sin(g),y+.16*math.cos(g),0,14))
    piedras2(roca(),ev,P); dolientes(); c=ciudad(); c.location.z=-1.75; return j
_c0=escenas._calvario
def cruz(): # igual que antes de cerca; la cámara llega antes al plano general y se queda
    j=_calvario2(); mr=emis('RayoM',(.72,.80,1),26); rayo((13,60,72),(7,62,-3),2,.075,mr,8); rayo((-20,62,66),(-15,62,2),6,.055,mr,6); k=cam(40); N=164; hw=Vector(j.hw)+Vector((0,-.02,.03)); pr=Vector(j.pal['R']); ll=bpy.data.materials['Barro'].node_tree.nodes['Lluvia']
    K=[(0,pr+Vector((-.20,-.60,-.10)),pr+Vector((.02,0,.0)),62),(34,pr+Vector((-.10,-.66,-.10)),pr+Vector((.06,0,0)),60),(78,hw+Vector((-.42,-1.02,-.20)),hw+Vector((0,.0,-.02)),58),(100,hw+Vector((-.45,-1.25,-.35)),hw+Vector((0,.02,-.05)),50),(N,Vector((-.62,-9.3,.74)),Vector((.06,.3,2.42)),37)]
    fo=L_('Foco',Vector((0,-.1,Z0+ALT+1.15)),(-2.2,-3.6,5.6),(.35,.35),(.80,.88,1),0.); fo.data.spread=math.radians(20) # luz que baja sobre Él en el plano general
    def up(f):
        for (a,p,q,l),(b,p2,q2,l2) in zip(K,K[1:]):
            if f<=b: break
        u=(f-a)/(b-a); u=u*u*(3-2*u) if b<N else .945*sm(min(1,u/.70))+.055*u; P=mx(p,p2,u); G=mx(q,q2,u); ce=1-sm(f,36,66); lz(k,P,G,l+(l2-l)*u,G+Vector((-.02*ce,-.026*ce-.115*(1-ce),.02*(1-ce))),2.8+3*sm(f/N,.6,1)+4.2*ce); fo.data.energy=62*sm(f,102,138); ll.inputs['W'].default_value=f*.55
    return dict(N=N,paso=list(range(0,N,2)),rayo=True,up=up)
def suelo3(): # suelo de la escena del charco: mismo relieve grande de antes y encima detalle fino
    gx=rejilla(.0065,0,-1.35,1.35,30); gy=rejilla(.0065,0,-3.35,.35,30); X,Y=np.meshgrid(gx,gy); x,y=X.ravel(),Y.ravel(); Q=np.stack([x,y,0*x],1); f_=lambda Q,x,y:1.7*(np.exp(-(np.hypot(x,y)/7.5)**2)-1)+.30*(1-np.sqrt(fbm(Q*.42,5)**2+.0008)*1.7)*np.clip(np.hypot(x,y)/3,.18,1)+.05*fbm(Q*3.1,5)
    h0=f_(np.zeros((1,3)),np.zeros(1),np.zeros(1))[0]; h=f_(Q,x,y)-h0+.016*(1-np.sqrt(fbm(Q*5.2+8.1,4)**2+.010)*2.2)+.016*fbm(Q*11+2.2,4)+.0065*fbm(Q*34,4)+.0022*fbm(Q*95,3); nx=len(gx); ix=np.arange((len(gy)-1)*nx).reshape(-1,nx)[:,:-1].ravel(); o=malla('Suelo',np.stack([x,y,h],1),np.stack([ix,ix+1,ix+nx+1,ix+nx],1),barro(),dict(charco=0*x)); global REJ; REJ=(gx,gy); return o
def piedras3(zc): # piedras alrededor del charco, algunas asomando del agua
    from scipy.interpolate import RegularGridInterpolator
    su=bpy.data.objects['Suelo']; v=np.empty(len(su.data.vertices)*3,np.float32); su.data.vertices.foreach_get('co',v); gx,gy=REJ; alt=RegularGridInterpolator((gy,gx),v.reshape(len(gy),len(gx),3)[...,2],bounds_error=False,fill_value=-9.); g=np.random.default_rng(12); VV=[];FF=[];TT=[]; k=0
    for sub,n,r0,r1 in((4,34,.040,.105),(3,900,.012,.040),(2,16000,.0028,.0115)):
        V,F=ico(sub); W=cantos(g,V,14); m=n*7; x=g.uniform(-1.5,1.5,m); y=g.uniform(-3.3,.3,m); z=alt(np.stack([y,x],1)); de=fbm(np.stack([x,y,0*x],1)*1.6+60,3)+.17*g.normal(size=m); ok=(z>zc-(.010 if sub==4 else .006))&(de>(.0 if sub==4 else -.03 if sub==3 else -.10))&(np.hypot(x,y-.09)>.17); ok&=~((np.abs(x)<.30)&(y>-2.9)&(y<-1.0)&(sub==4)); ok&=y>-2.55; i=np.flatnonzero(ok)[:n]; r=r0*(r1/r0)**(g.random(len(i))**2.2)
        for a,j in enumerate(i):
            q=g.normal(size=4); q/=np.linalg.norm(q); M=np.array(Quaternion(q.tolist()).to_matrix()) if sub<4 else np.array((Quaternion((0,0,1),g.random()*6.28)@Quaternion((1,0,0),g.normal()*.35)@Quaternion((0,1,0),g.normal()*.35)).to_matrix()); P=(W[a%14]*r[a])@M.T; P[:,2]-=P[:,2].min(); P+=np.array([x[j],y[j],z[j]-P[:,2].max()*(.25+.32*g.random())]); VV.append(P); FF.append(F+k); TT.append(np.full(len(P),g.random())); k+=len(P)
    V,F=ico(4); W=cantos(g,V,16); a=np.arange(15)/15*6.283+g.normal(size=15)*.12; x=.17*np.cos(a); y=.09+.155*np.sin(a); z=alt(np.stack([y,x],1))
    for b in range(15): q=g.normal(size=4); q/=np.linalg.norm(q); P=(W[b%16]*g.uniform(.055,.10))@np.array(Quaternion(q.tolist()).to_matrix()).T; P[:,2]-=P[:,2].min(); P+=np.array([x[b],y[b],z[b]-P[:,2].max()*.2]); VV.append(P); FF.append(F+k); TT.append(np.full(len(P),g.random())); k+=len(P)
    return malla('Piedras',np.concatenate(VV),np.concatenate(FF),roca(),dict(tono=np.concatenate(TT)))
_ch=escenas.charco
def charco():
    escenas._calvario=lambda *a:_calvario2(False,0.,True)
    try: I=_ch()
    finally: escenas._calvario=_c0
    for o in bpy.data.objects:
        if o.name.split('.')[0]=='Soga': o['noche']=1
    piedras3(I['imp'][2]); return I
_c0=escenas._calvario; escenas.cruz=cruz; escenas.charco=charco
