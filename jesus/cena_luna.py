# La Última Cena bajo la luna llena de Pascua: sillería, pan ácimo, manto con pliegues y la luna como aureola natural
from escenas import *
import escenas
TX_=os.path.dirname(os.path.abspath(__file__))+'/tex/'
def imagen(nt,p,vec,lin=False):
    t=nd(nt,'TexImage'); t.image=bpy.data.images.load(p,check_existing=True); t.extension='EXTEND'; t.interpolation='Cubic' if not lin else 'Linear'
    if p.endswith('_h.exr'): t.image.colorspace_settings.name='Non-Color'
    nt.links.new(vec,t.inputs['Vector']); return t.outputs[0]
def noche():
    X0,X1,Z0_,Z1=-3.2,3.2,.2,6.6; o=bpy.data.objects['Noche']; me=o.data; me.vertices.foreach_set('co',np.array([(X0,9,Z0_),(X1,9,Z0_),(X1,9,Z1),(X0,9,Z1)],np.float32).ravel()); me.update()
    m=bpy.data.materials.new('NochePascua'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; sp=nd(nt,'SeparateXYZ'); L(R,sp.inputs[0]); cb=nd(nt,'CombineXYZ'); L(math_(nt,'DIVIDE',math_(nt,'SUBTRACT',sp.outputs[0],X0),X1-X0),cb.inputs[0]); L(math_(nt,'DIVIDE',math_(nt,'SUBTRACT',sp.outputs[2],Z0_),Z1-Z0_),cb.inputs[1])
    e=nd(nt,'Emission'); L(imagen(nt,TX_+'noche.exr',cb.outputs[0]),e.inputs[0]); e.inputs[1].default_value=1.; ou=nd(nt,'OutputMaterial'); L(e.outputs[0],ou.inputs[0]); m.cycles.emission_sampling='NONE'; me.materials.clear(); me.materials.append(m); o.visible_diffuse=False; o.visible_shadow=False; o.visible_glossy=False
def muros():
    Y1=3.9
    for nm,ob in(('fondo','Fondo'),('lado','ParedI'),('lado','ParedD')):
        m,nt,b=mat('Silleria_'+ob,(.3,.24,.16),.88); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; sp=nd(nt,'SeparateXYZ'); L(R,sp.inputs[0]); x,y,z=sp.outputs; cb=nd(nt,'CombineXYZ')
        if nm=='fondo': pr=math_(nt,'MAXIMUM',math_(nt,'SUBTRACT',y,Y1),0.); u=math_(nt,'ADD',x,math_(nt,'MULTIPLY',math_(nt,'SIGN',x),pr)); u=math_(nt,'ADD',math_(nt,'DIVIDE',u,5.4),.5)
        else: u=math_(nt,'ADD',math_(nt,'DIVIDE',math_(nt,'ADD',y,.8),9.4),.5)
        L(u,cb.inputs[0]); L(math_(nt,'DIVIDE',z,3.6),cb.inputs[1]); L(imagen(nt,TX_+f'muro_{nm}.png',cb.outputs[0]),b.inputs['Base Color'])
        h=imagen(nt,TX_+f'muro_{nm}_h.exr',cb.outputs[0]); n=nd(nt,'TexNoise',Scale=70,Detail=6,Roughness=.65); L(R,n.inputs['Vector']); bp=nd(nt,'Bump',Strength=1.,Distance=.05); L(math_(nt,'ADD',h,math_(nt,'MULTIPLY',n.outputs[0],.03)),bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
        o=bpy.data.objects[ob]; o.data.materials.clear(); o.data.materials.append(m)
def pan_m():
    m,nt,b=mat('PanAcimo',(.6,.4,.2),.78,Subsurface_Weight=.10,Subsurface_Scale=.004); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; a=nd(nt,'Attribute',attribute_name='tost').outputs['Fac']
    n=nd(nt,'TexNoise',Scale=38,Detail=9,Roughness=.68); L(R,n.inputs['Vector']); n2=nd(nt,'TexNoise',Scale=9,Detail=6,Roughness=.6); L(R,n2.inputs['Vector']); f=math_(nt,'ADD',a,math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',n.outputs[0],.5),.85))
    c=mezcla(nt,ramp(nt,n2.outputs[0],.36,.66),(.66,.46,.25),(.50,.29,.125)); c=mezcla(nt,ramp(nt,f,.34,.78),c,(.235,.090,.028)); c=mezcla(nt,ramp(nt,f,.86,1.22),c,(.030,.014,.008)); h_=nd(nt,'TexNoise',Scale=15,Detail=10,Roughness=.75); L(R,h_.inputs['Vector']); c=mezcla(nt,math_(nt,'MULTIPLY',ramp(nt,h_.outputs[0],.54,.70),ramp(nt,f,.5,.1)),c,(.80,.70,.55)); L(c,b.inputs['Base Color'])
    bp=nd(nt,'Bump',Strength=.55,Distance=.0022); L(math_(nt,'ADD',n.outputs[0],math_(nt,'MULTIPLY',h_.outputs[0],.5)),bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def acimo(loc,r=.11,h=.013,sem=0,m=None,rot_=(0,0,0)): # hogaza plana: borde irregular y ampollas tostadas
    g=np.random.default_rng(sem+50); n=200; k=88; t=np.arange(n)*2*np.pi/n; p=np.linspace(0,np.pi,k); br=1+.045*np.sin(2*t+g.random()*6)+.030*np.sin(3*t+g.random()*6)+.016*np.sin(7*t+g.random()*6)+.010*np.sin(13*t+g.random()*6)
    s=np.sin(p); ra=s**.55; P,T=np.meshgrid(p,t,indexing='ij'); X=(ra[:,None]*r*br)*np.cos(T); Y=(ra[:,None]*r*br)*np.sin(T); q=np.sqrt(X*X+Y*Y)/r; Z=h*np.cos(P)*(1.+.35*np.clip(q-.62,0,1)); arr=np.cos(P)>-.02
    amp=np.zeros_like(X); to=np.zeros_like(X)
    for _ in range(46): a=g.random()*6.28; d=r*.93*math.sqrt(g.random()); w=(.007+.013*g.random()**2)*r/.11; e=np.exp(-(((X-d*math.cos(a))**2+(Y-d*math.sin(a))**2)/w**2)); amp+=e*(.0014+.0040*g.random())*r/.11; to=np.maximum(to,e*(.35+.75*g.random()))
    for _ in range(70): a=g.random()*6.28; d=r*.9*math.sqrt(g.random()); w=.0022+.0016*g.random(); amp-=np.exp(-(((X-d*math.cos(a))**2+(Y-d*math.sin(a))**2)/w**2))*.0022 # picado con tenedor
    N3=fbm(np.stack([X.ravel(),Y.ravel(),Z.ravel()],1)*24+sem*3.3,5).reshape(X.shape); Z=Z+np.where(arr,amp,-.35*amp)+.0032*N3; Z+=.10*r*((X/r)**2*(.4-.8*g.random())+(Y/r)**2*(.4-.8*g.random())); to=np.clip(to*.95+.30*np.clip((q-.86)/.12,0,1)+.18*N3,0,1.4)*np.where(arr,1,.6)
    V=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1); F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]; o=obj('Acimo',V,[f[::-1] for f in F],m,attrs=dict(tost=to.ravel())); o.location=loc; o.rotation_euler=rot_; return o
# ---------- manto ----------
def normales(V,F):
    F=np.asarray(F); n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); N=np.zeros_like(V)
    for i in range(3): np.add.at(N,F[:,i],n)
    return N/np.maximum(np.linalg.norm(N,axis=1),1e-12)[:,None]
def recorta(F,d,A_): # deja la parte con d>0 cortando los triángulos por la línea exacta
    F=np.asarray(F); s=d>0; k=s[F].sum(1); G=F[k==3].tolist(); nv=len(d); ex=[]; di={}
    def corte(a,b):
        q=(min(a,b),max(a,b))
        if q not in di: di[q]=nv+len(ex); ex.append((a,b,d[a]/(d[a]-d[b])))
        return di[q]
    for f in F[(k==1)|(k==2)].tolist():
        while not(s[f[0]] and not s[f[2]]) : f=f[1:]+f[:1]
        a,b,c=f
        if s[b]: x,y=corte(b,c),corte(a,c); G+=[[a,b,x],[a,x,y]]
        else: x,y=corte(a,b),corte(a,c); G+=[[a,x,y]]
    if ex: E=np.array([(a,b) for a,b,_ in ex]); w=np.array([q for *_,q in ex]); A_=[np.concatenate([Q,(Q[E[:,0]].T*(1-w)+Q[E[:,1]].T*w).T]) for Q in A_]
    G=np.array(G); us=np.unique(G); ix=-np.ones(len(A_[0]),int); ix[us]=np.arange(len(us)); return ix[G],[Q[us] for Q in A_]
def medio(F,A_): # subdivisión simple en el punto medio
    E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); U,ix=np.unique(E,axis=0,return_inverse=True); ix=ix.ravel(); n=len(A_[0]); k=len(F); a,b,c=ix[:k]+n,ix[k:2*k]+n,ix[2*k:]+n
    return np.concatenate([np.stack([F[:,0],a,c],1),np.stack([a,F[:,1],b],1),np.stack([c,b,F[:,2]],1),np.stack([a,b,c],1)]),[np.concatenate([Q,(Q[U[:,0]]+Q[U[:,1]])/2]) for Q in A_]
def alisa(V,F,n,k=.5,fijo=None):
    import scipy.sparse as sp
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(V),)*2).tocsr(); A=((A+A.T)>0).astype(np.float64); G=sp.diags(1/np.asarray(A.sum(1)).ravel())@A; W=V.copy()
    for _ in range(n):
        q=k*(G@W-W); W=W+(q if fijo is None else q*(1-fijo)[:,None])
    return W
S0=np.array([.175,1.43])
def d_manto(R): x,z=R[:,0],R[:,2]; return np.minimum(np.minimum((z-(1.02-x*1.55+.018*np.sin(x*21)))*.542,x+.155+.010*np.sin(z*17)),.395-np.abs(x))
def manto(col=(.017,.030,.090)):
    e=bpy.data.objects['Tunica'].parent; c0=Cuerpo(FORMA); P=poses.sentado(0)
    for s in 'LR': dedos(c0,P,s,(14,20,14))
    z=np.load(A0+'tela_s0.npz'); F=np.asarray(z['f']); T=z['t'][-1].astype(float); V,_=patron(c0); V=V.astype(float)
    # túnica sin lo que tapa el manto
    d=d_manto(V); fi=Fino(F,len(T)); tap=np.tile((d[F]>.045).all(1),4); vieja=bpy.data.objects['Tunica']; mt=vieja.data.materials[0]; bpy.data.objects.remove(vieja); tu=obj('Tunica',fi(T),[f for f,q in zip(fi.F,tap) if not q],mt); tu.parent=e
    # base del manto: la tela de debajo muy alisada, sin las arrugas de la túnica
    ce=(d[F]>-.05).any(1); G=F[ce]; us=np.unique(G); ix=-np.ones(len(T),int); ix[us]=np.arange(len(us)); G=ix[G]; Q=T[us]; R=V[us]; W=alisa(Q,G,26); N=normales(W,G); ax=np.stack([0*R[:,0],0*R[:,0]-.02,R[:,2]],1); cc=np.abs(R[:,0])<.2; si=1 if ((R-ax)[cc]*N[cc]).sum()>0 else -1; N=N*si
    fal=((Q-W)*N).sum(1); W=W+N*(alisa(np.clip(fal,0,.03)[:,None]*np.ones(3),G,6)[:,:1]+.006); A_=[W,R]
    for _ in range(2): G,A_=medio(G,A_); A_[0]=alisa(A_[0],G,3)
    W,R=A_; d=d_manto(R); G,(W,R,dd)=recorta(G,d,[W,R,d[:,None]]); dd=dd[:,0]
    # pliegues que caen en abanico desde el hombro izquierdo
    q=R[:,[0,2]]-S0; ro=np.hypot(q[:,0],q[:,1]); an=np.arctan2(q[:,0],-q[:,1]); at=R[:,1]<-.03; f3=fbm(R*np.array([3.1,3.1,3.1])+7,3); an2=an+.55*ro*ro*np.sign(-an-.2)+.10*f3; ph=an2*13.5+1.3*np.sin(an2*4.7+.6)+.7*np.sin(an2*10.3+2); c1=np.abs(np.sin(ph))**.82; c2=np.abs(np.sin(ph*2.13+1.1+.8*f3))**.9; am=ss_(ro,.03,.34)
    h=.0015+am*(.0215*c1*(.65+.5*ss_(fbm(R*2.1+3,3),-.4,.5))+.0050*c2)+.0022*fbm(R*16+2,4)*(.3+am); bo=ss_(dd,0,.018); h=h*(.35+.65*bo)+.0025*(1-bo); N=normales(W,G)*si; W=W+N*h[:,None]; W=alisa(W,G,2,.35)
    m=tejido('Lana',col,.9,esc=900,suc=.18); nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; a=nd(nt,'Attribute',attribute_name='orla').outputs['Fac']; ba=math_(nt,'MULTIPLY',ramp(nt,a,.0085,.0100),ramp(nt,a,.0185,.0170)); old=b.inputs['Base Color'].links[0].from_socket; L(mezcla(nt,ba,old,(.30,.185,.062)),b.inputs['Base Color'])
    o=obj('Manto_',W,[tuple(f) for f in (G if si>0 else G[:,::-1]).tolist()],m,attrs=dict(orla=dd)); o.parent=e; s=o.modifiers.new('g','SOLIDIFY'); s.thickness=.0035; s.offset=-1; viejo=[x for x in bpy.data.objects if x.name=='Manto'][0]; bpy.data.objects.remove(viejo); return o
def ss_(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
# ---------- la mesa ----------
def viandas():
    g=np.random.default_rng(4); br=bpy.data.materials['Barro']; T=ZM+.003
    def bola(m,nm='Oliva',n=14): return pieza([(0,-1)]+[(math.sin(a),-math.cos(a)) for a in np.linspace(.22,2.92,n)]+[(0,1)],20,m,(0,0,-9),nm)
    ol,_,_=mat('Oliva',(.060,.075,.018),.22,Coat_Weight=.6,Coat_Roughness=.12); on,_,_=mat('OlivaN',(.018,.010,.014),.20,Coat_Weight=.7,Coat_Roughness=.10); uv,_,_=mat('Uva',(.050,.006,.022),.28,Coat_Weight=.35,Coat_Roughness=.35,Subsurface_Weight=.25,Subsurface_Scale=.004); da,_,_=mat('Datil',(.085,.026,.010),.33,Coat_Weight=.5,Coat_Roughness=.2)
    def cuenco(x,y,r=.075): return fino(pieza([(0,.004),(r*.55,.003),(r*.60,0),(r*.66,.004),(r*.95,.030),(r*1.03,.046),(r*.98,.048),(r*.88,.030),(r*.55,.012),(0,.010)],44,br,(x,y,T),'Cuenco',.015,int(abs(x*77+y*31))),1)
    def monton(x,y,r,z0,mats,n,ra,al=1.18): # apilado sencillo
        P=[]
        for _ in range(n*30):
            if len(P)>=n: break
            a=g.random()*6.28; d=r*math.sqrt(g.random()); p=np.array([x+d*math.cos(a),y+d*math.sin(a)]); z=z0+ra+.018*(d/r)**2
            for u in P:
                q=np.hypot(*(p-u[:2]))
                if q<1.9*ra: z=max(z,u[2]+math.sqrt(max(0,(1.9*ra)**2-q*q)))
            if z<z0+.055: P.append(np.array([*p,z]))
        for u in P: o=bola(mats[int(g.integers(len(mats)))]); s=ra*(.9+.2*g.random()); o.scale=(s,s,s*al); o.location=u; o.rotation_euler=(g.random()*3,g.random()*3,g.random()*3)
    cuenco(-.03,1.17); monton(-.03,1.17,.055,T+.012,[ol,ol,on],30,.0105); cuenco(.205,-.03,.085); monton(.205,-.03,.062,T+.012,[da],20,.0135,1.7); cuenco(-.10,-.85,.09); monton(-.10,-.85,.066,T+.012,[ol,on],34,.0112)
    P=[]; cx,cy,ra=-.185,.20,.0112; ca_,sa_=math.cos(.35),math.sin(.35) # racimo de uvas apoyado en el mantel, apilado grano a grano
    for _ in range(4000):
        if len(P)>=58: break
        u=g.random()**.8; w=.050*(1-u)**.65*min(1,.45+u*4); a_,b_=-.085+.185*u,w*(2*g.random()-1); p=np.array([cx+a_*ca_-b_*sa_,cy+a_*sa_+b_*ca_]); z=T+ra*.97; hq=0
        for q in P:
            r_=np.hypot(*(p-q[:2]))
            if r_<1.86*ra: z=max(z,q[2]+math.sqrt(max(0,(1.86*ra)**2-r_*r_)))
        if z<T+ra*.97+w*.95: P.append(np.array([*p,z]))
    for q in P: o=bola(uv,'Uva'); s=ra*(.90+.20*g.random()); o.scale=(s,s,s*1.10); o.location=q; o.rotation_euler=(g.random()*3,g.random()*3,0)
    tl=np.linspace(0,1,8); to=pieza([(.0022*(1+.3*(k%2)),-.02+.006*k) for k in range(10)],8,bpy.data.materials['Banco'] if 'Banco' in bpy.data.materials else br,(0,0,0),'Rabo'); to.rotation_euler=(0,1.45,.35+math.pi); to.location=(cx-.100*ca_,cy-.100*sa_,T+.012)
    pm=bpy.data.materials['PanAcimo']
    mg=mat('MigaM',(.60,.45,.27),.85)[0]
    for i in range(70): # migas
        y=-1.9+3.2*g.random(); x=g.normal()*.22; o=pieza([(0,-1),(.8,-.5),(1,.1),(.6,.7),(0,1)],7,mg,(x,y,T+.0012),'Miga',.3,i); s=.0012+.0026*g.random()**2; o.scale=(s*1.4,s,s*.7); o.rotation_euler=(0,0,g.random()*6)
import cena as CE
_persona=CE.persona
def melena_ap(s,guias=1500,hijos=22,largo=.33,grav=.30,mojado=True): # pelo corto o medio, peinado hacia atrás, en mechones y despejando la cara
    V=s.c.V; ojo=np.mean([V[list(s.c.jv['joint-l-eye'])].mean(0),V[list(s.c.jv['joint-r-eye'])].mean(0)],0); s.ojo=ojo; ez,ey=ojo[2],ojo[1]; r_=s.rg; ent=.012*r_.random()
    def cuero(R): # línea del pelo con entradas
        y=R[:,1]-ey; z=R[:,2]-ez; x=np.abs(R[:,0]); return (z>.060+ent*np.clip((x-.012)/.03,0,1)*np.clip((.062-x)/.02,0,1)-1.05*np.clip(y-.018,0,1))&(z>-.050)&~((y<.082)&(z<.014))
    s.cuero=cuero; p,n,r=s.raices(cuero,guias); y=np.clip((r[:,1]-ey)/.19,0,1); ra=(r_.random()-.5)*.03; lado=np.clip((r[:,0]-ra)/.035,-1,1); d=np.stack([lado*(.55+.25*y),1.05-.35*y,-.25-.55*y],1)@s.Rh.T; d=d-n*(d*n).sum(1)[:,None]+n*.05
    # rizos anchos: cada mechón comparte dirección
    k=max(12,guias//26); ce=p[r_.choice(len(p),k,replace=False)]; q=((p[:,None]-ce[None])**2).sum(2).argmin(1); d=d+(r_.normal(size=(k,3))*.30)[q]; d=d-n*(d*n).sum(1)[:,None]*.9
    L=largo*(.62+.45*r_.random(guias))*(.72+.65*y)*(.8+.4*r_.random(k))[q]; g=s.crece(p,n,d,L,22,grav=grav,sep=.0030,ruido=.045); m=(ce[q]-p)*.35; t=np.linspace(0,1,22)[None,:,None]; g=g+m[:,None]*t**1.5*np.minimum(1,.02/np.maximum(np.linalg.norm(m,axis=1),1e-6))[:,None,None]
    s.g=g; H=s.hijos(g,hijos,.0040,.22,.0013); s.pel=pelo('Melena',H,.000062); return s.pel
def melena_jc(vm,s,guias,hijos,largo): # la de Jesús: larga, con ondas suaves y puntas desiguales
    vm(s,guias,hijos,largo=largo*1.10,mojado=False); bpy.data.objects.remove(s.pel); g=s.g.copy(); K=g.shape[1]; t=np.linspace(0,1,K); p=g[:,0]; r_=s.rg
    d=g[:,-1]-g[:,0]; d/=np.linalg.norm(d,axis=1)[:,None]; a=np.cross(d,[0,1.,0]); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(d,a); L=np.linalg.norm(np.diff(g,axis=1),axis=2).sum(1)
    w=r_.normal(size=(5,3))*55; f=sum(np.sin(p@w[i]+i*1.7) for i in range(5))*1.1; la=.062+.016*np.sin(p@w[0]*.6); am=ss_(t,.16,.62)*.0062; ph=2*np.pi*(L/la)[:,None]*t+f[:,None]
    g=g+(am*np.sin(ph))[...,None]*a[:,None]+(am*.75*np.cos(ph))[...,None]*b[:,None]; H=s.hijos(g,hijos+4,.0056,.38,.0016); M=len(H); fr=1-.34*r_.random(M)**1.4; x=t[None]*fr[:,None]*(K-1); i0=np.minimum(x.astype(int),K-2); q=(x-i0)[...,None]; ix=np.arange(M)[:,None]; H=H[ix,i0]*(1-q)+H[ix,i0+1]*q
    s.g=g; s.pel=pelo('Melena',H,.000078); return s.pel
def persona_densa(*a,**k): # apóstoles con el pelo y la barba tupidos
    if k.get('principal'):
        vm=Jesus.melena; Jesus.melena=lambda s,g=0,h=0,largo=.27,**q: melena_jc(vm,s,g,h,largo)
        try: return _persona(*a,**k)
        finally: Jesus.melena=vm
    vb,vm=Jesus.barba,Jesus.melena; Jesus.barba=lambda s,n=9000: vb(s,int(n*2.0)); lg=.060+.42*(k.get('largo',.13)-.10); Jesus.melena=lambda s,g=0,h=0,largo=0,**q: melena_ap(s,1000,22,lg,.10)
    try: return _persona(*a,**k)
    finally: Jesus.barba,Jesus.melena=vb,vm
def cena(luna=True):
    CE.persona=persona_densa; I=escenas.cena(); B=bpy.data.objects; pj=B['Manto'].parent; noche(); muros(); manto(); pm=pan_m()
    # panes
    for o in [o for o in B if o.name.split('.')[0]=='Pan']:
        p=tuple(o.location); dim=max(o.dimensions[:2])/2; manos=p[2]>ZM+.10; bpy.data.objects.remove(o)
        if manos: MANOS.append((p,dim)); B_=acimo(p,dim*1.0,.0125,1,pm,(MANOS_X,0,.25)); B_.name='PanManos'
        else: acimo((p[0],p[1],ZM+(.030 if dim<.08 else .020)),dim*(1.12 if dim<.08 else 1.10),.0095 if dim<.08 else .0125,int(abs(p[1]*37+p[0]*91)),pm,(.05,-.04,p[1]*3))
    viandas()
    for o in B: # cera: el resplandor de la llama se pinta, sin el ruido de color del subsuelo
        if o.name.split('.')[0]!='Vela' or o.type!='MESH': continue
        m=o.data.materials[0]; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Subsurface Weight'].default_value=0; b.inputs['Base Color'].default_value=(.74,.56,.35,1); L=nt.links.new; zt=max(v.co.z for v in o.data.vertices); R=nd(nt,'TexCoord').outputs['Object']; sp=nd(nt,'SeparateXYZ'); L(R,sp.inputs[0]); q=math_(nt,'SUBTRACT',zt,sp.outputs[2]); e=math_(nt,'ADD',math_(nt,'MULTIPLY',math_(nt,'EXPONENT',math_(nt,'MULTIPLY',q,-1/.017)),.62),math_(nt,'MULTIPLY',math_(nt,'EXPONENT',math_(nt,'MULTIPLY',q,-1/.060)),.13)); b.inputs['Emission Color'].default_value=(1,.47,.16,1); L(e,b.inputs['Emission Strength'])
    for o in B:
        if o.type!='LIGHT': continue
        n=o.name.split('.')[0]
        if n=='Ventana': ve=o; o.data.color=(.56,.70,1.); o.data.energy=80
        if n=='gen': o.data.energy=9
        if n=='jk': o.data.energy=21; o.data.color=(1,.67,.38)
    j=ve.copy(); j.data=ve.data.copy(); j.name='Jambas'; j.data.energy=5; j.data.color=(.78,.85,1.); bpy.context.collection.objects.link(j)
    j2=ve.copy(); j2.data=ve.data.copy(); j2.name='Contra'; j2.data.energy=13; bpy.context.collection.objects.link(j2)
    ca=[x.name for x in B if x.parent==pj and x.name.split('.')[0] in('Melena','Barba','Cuerpo')]; vg=[x.name for x in B if x.name.startswith('VigaT')]; print('luna suave en',ca,flush=True)
    for l,st,ob in((ve,'EXCLUDE',['VinoC','Fondo']+ca+vg),(j,'INCLUDE',['Fondo']+vg),(j2,'INCLUDE',[q for q in ca if not q.startswith('Cuerpo')])): # la luna no blanquea el vino ni quema el marco
        c=bpy.data.collections.new('L_'+l.name); [c.objects.link(B[x]) for x in ob]
        for x in c.collection_objects: x.light_linking.link_state=st
        l.light_linking.receiver_collection=c
    for i,(o,f,p,s) in enumerate(LL): LL[i]=(o,f,p*1.55,s)
    world((.006,.009,.020),1); return I
MANOS=[]; MANOS_X=.95
