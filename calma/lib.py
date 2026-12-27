import bpy,numpy as np,math,sys
from mathutils import Vector
rg=np.random.default_rng(3)
def ini(w=1080,h=1920,sp=128):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=sp; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.transparent_max_bounces=6; c.sample_clamp_indirect=3; c.caustics_reflective=False; c.caustics_refractive=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.film_transparent=True; s.view_settings.view_transform='Standard'; s.render.threads_mode='AUTO'
    v=s.view_layers[0]; v.use_pass_z=True
    for n in('viento','agua'): a=v.aovs.add(); a.name=n; a.type='VALUE'
    W=bpy.data.worlds.new('w'); s.world=W; W.use_nodes=True; return s
def cielo(c,f): b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=(*c,1); b.inputs[1].default_value=f
def camara(p,a,lente=35,foco=None):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.lens=lente; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.clip_end=5000; bpy.context.scene.camera=o; return o
def luz(t,p,e,c=(1,1,1),a=None,r=.1,ang=60,bl=.6):
    l=bpy.data.lights.new('l',t); l.energy=e; l.color=c; o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=p
    if a is not None: o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    if t=='SUN': l.angle=math.radians(r)
    else: l.shadow_soft_size=r
    if t=='SPOT': l.spot_size=math.radians(ang); l.spot_blend=bl
    return o
def malla(n,V,F,mat=None,suave=False,at=None):
    V=np.asarray(V,np.float32); F=np.asarray(F,np.int32); m=bpy.data.meshes.new(n); k=F.shape[1]; m.vertices.add(len(V)); m.vertices.foreach_set('co',V.ravel()); m.loops.add(F.size); m.loops.foreach_set('vertex_index',F.ravel()); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype=np.int32))
    if suave: m.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    if at is not None: a=m.attributes.new('va','FLOAT','POINT'); a.data.foreach_set('value',np.asarray(at,np.float32))
    m.update(calc_edges=True); m.validate()
    if mat: m.materials.append(mat)
    return m
def pon(m,p=(0,0,0),e=1.,r=0.,inc=(0,0)):
    o=bpy.data.objects.new(m.name,m); o.location=p; o.scale=(e,e,e) if np.isscalar(e) else e; o.rotation_euler=(inc[0],inc[1],r); bpy.context.collection.objects.link(o); return o
def mat(n,c1,c2=None,esc=3.,rug=.8,trans=0.,viento=0.,agua=0.,rel=0.,relesc=20.,nieve=None,esp=.3,va=0.,emi=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=rug; b.inputs['Specular IOR Level'].default_value=esp; col=None
    tc=N.new('ShaderNodeTexCoord'); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=esc; no.inputs['Detail'].default_value=8; L.new(tc.outputs['Object'],no.inputs['Vector']); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*c1,1); mx.inputs[7].default_value=(*(c2 or c1),1); rp=N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.35; rp.color_ramp.elements[1].position=.65; L.new(no.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],mx.inputs[0]); col=mx.outputs[2]
    if va: a=N.new('ShaderNodeAttribute'); a.attribute_name='va'; h=N.new('ShaderNodeHueSaturation'); mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=1-va; mr.inputs[4].default_value=1+va; L.new(a.outputs['Fac'],mr.inputs[0]); L.new(mr.outputs[0],h.inputs['Value']); L.new(col,h.inputs['Color']); col=h.outputs[0]
    if nieve is not None: g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],s.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=nieve; mr.inputs[2].default_value=nieve+.25; L.new(s.outputs[2],mr.inputs[0]); m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; L.new(mr.outputs[0],m2.inputs[0]); L.new(col,m2.inputs[6]); m2.inputs[7].default_value=(.8,.85,.92,1); col=m2.outputs[2]
    L.new(col,b.inputs['Base Color']); out=N['Material Output']
    if trans: tr=N.new('ShaderNodeBsdfTranslucent'); L.new(col,tr.inputs[0]); ms=N.new('ShaderNodeMixShader'); ms.inputs[0].default_value=trans; L.new(b.outputs[0],ms.inputs[1]); L.new(tr.outputs[0],ms.inputs[2]); L.new(ms.outputs[0],out.inputs[0])
    if rel: n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=relesc; n2.inputs['Detail'].default_value=10; L.new(tc.outputs['Object'],n2.inputs['Vector']); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=rel; bu.inputs['Distance'].default_value=.08; L.new(n2.outputs[0],bu.inputs['Height']); L.new(bu.outputs[0],b.inputs['Normal'])
    if emi: b.inputs['Emission Color'].default_value=(*emi[0],1); b.inputs['Emission Strength'].default_value=emi[1]
    for nm,v in(('viento',viento),('agua',agua)):
        a=N.new('ShaderNodeOutputAOV'); a.aov_name=nm; a.inputs['Value'].default_value=v
    return m
def ruido(x,y,s=0,o=6,pers=.5):
    def b(x,y,k):
        xi=np.floor(x).astype(np.int64); yi=np.floor(y).astype(np.int64); xf=x-xi; yf=y-yi; u=xf*xf*xf*(xf*(xf*6-15)+10); v=yf*yf*yf*(yf*(yf*6-15)+10)
        h=lambda i,j:np.modf(np.abs(np.sin((i*127.1+j*311.7+k*74.7+s*19.3)%6283.185)*43758.5453))[0]
        return (h(xi,yi)*(1-u)+h(xi+1,yi)*u)*(1-v)+(h(xi,yi+1)*(1-u)+h(xi+1,yi+1)*u)*v
    r=0;a=1;t=0
    for k in range(o): r=r+a*b(x,y,k); t+=a; a*=pers; x=x*2.03+17.1; y=y*2.03+5.7
    return r/t
def suelo(f,m,x=(-40,40),y=(-5,120),n=500,cerca=1.):
    X=np.linspace(*x,n); u=np.linspace(0,1,n); Y=y[0]+(y[1]-y[0])*u**cerca; X,Y=np.meshgrid(X,Y); Z=f(X,Y); V=np.stack([X,Y,Z],2).reshape(-1,3); i=np.arange((n-1)*(n-1)); i=i+i//(n-1); F=np.stack([i,i+1,i+n+1,i+n],1); return pon(malla('suelo',V,F,m,True))
def tubos(P,m,lados=7):  # P: lista de (puntos[k,3], radios[k])
    VV=[];FF=[];o=0
    for p,r in P:
        p=np.asarray(p,float); k=len(p); d=np.gradient(p,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; ref=np.where(np.abs(d[:,2:3])>.9,[[1,0,0]],[[0,0,1]]); a=np.cross(d,ref); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; b=np.cross(d,a); t=np.arange(lados)*2*np.pi/lados; V=p[:,None]+(a[:,None]*np.cos(t)[None,:,None]+b[:,None]*np.sin(t)[None,:,None])*np.asarray(r)[:,None,None]; VV.append(V.reshape(-1,3)); i,j=np.meshgrid(np.arange(k-1),np.arange(lados),indexing='ij'); q=np.stack([i*lados+j,i*lados+(j+1)%lados,(i+1)*lados+(j+1)%lados,(i+1)*lados+j],2).reshape(-1,4)+o; FF.append(q); o+=k*lados
    return malla('ramas',np.concatenate(VV),np.concatenate(FF),m,True)
def hojas(p,d,larg,anch,m,n='hojas',cae=0.):  # hojas en rombo doblado: centro p, dirección d
    N=len(p); d=np.asarray(d,float)+rg.normal(0,.25,(N,3)); d[:,2]-=cae; d/=np.linalg.norm(d,axis=1,keepdims=True); s=np.cross(d,rg.normal(0,1,(N,3))); s/=np.linalg.norm(s,axis=1,keepdims=True)+1e-9; nn=np.cross(d,s); L=(larg*rg.uniform(.7,1.3,N))[:,None]; A=(anch*rg.uniform(.7,1.3,N))[:,None]
    V=np.stack([p,p+d*L*.45+s*A+nn*A*.4,p+d*L,p+d*L*.45-s*A+nn*A*.4],1).reshape(-1,3); i=np.arange(N)*4; F=np.concatenate([np.stack([i,i+1,i+2],1),np.stack([i,i+2,i+3],1)]); return malla(n,V,F,m,False,np.repeat(rg.random(N),4))
def crece(p,d,L,r,niv,cfg,R,T,seg=7):
    """rama recursiva. cfg por nivel: (hijas, ángulo, razón largo, gravedad, torcido)"""
    d=np.asarray(d,float); d/=np.linalg.norm(d); h,ang,q,gr,to=cfg[niv]; pts=[np.array(p,float)]; rr=[r]; D=[d]
    for k in range(seg):
        d=d+rg.normal(0,to,3); d[2]+=gr; d/=np.linalg.norm(d); pts.append(pts[-1]+d*L/seg); rr.append(r*(1-.62*(k+1)/seg)); D.append(d)
    R.append((np.array(pts),np.array(rr)))
    if niv==len(cfg)-1: T.append((np.array(pts),np.array(D))); return
    ph=rg.random()*6.28
    for j in range(h):
        u=(.35 if niv else .55)+(.65 if niv else .45)*(j+rg.random()*.6)/h; i=min(int(u*seg),seg); b=D[i]; a=ph+j*2.4+rg.normal(0,.3); ref=np.array([1,0,0]) if abs(b[2])>.8 else np.array([0,0,1.]); x=np.cross(b,ref); x/=np.linalg.norm(x); y=np.cross(b,x); g=math.radians(ang*rg.uniform(.75,1.25)); nd=b*math.cos(g)+(x*math.cos(a)+y*math.sin(a))*math.sin(g); crece(pts[i],nd,L*q*rg.uniform(.75,1.2),rr[i]*.68,niv+1,cfg,R,T,seg)
def arbol(tipo,mc,mh,dens=1.,e=1.):
    R=[];T=[]
    if tipo=='sauce':
        crece((0,0,-.2),(.06,0,1),3.4,.42,0,[(9,46,1.35,.03,.07),(7,42,.62,.06,.12),(6,45,.6,-.01,.16),(0,0,0,-.10,.18)],R,T); P=[];D=[]
        for pts,dr in T:
            for q in range(int(7*dens)):
                i=rg.integers(1,len(pts)); b=pts[i]+rg.normal(0,.12,3); lg=rg.uniform(1.,3.1)*min(1.,(b[2]-1.3)/3.2); 
                if lg<.4: continue
                k=int(lg*17); s=np.linspace(0,1,k)[:,None]; o=rg.normal(0,.22,3); o[2]=0; st=b+o*np.sqrt(s)*1.2+np.array([0,0,-1.])*lg*s+dr[i]*.35*np.sqrt(s); P.append(st+rg.normal(0,.012,st.shape)); D.append(np.tile([0,0,-1.],(k,1))+rg.normal(0,.35,(k,3)));
                if q<3: R.append((st[::4],np.full(len(st[::4]),.006)))
        return tubos(R,mc),hojas(np.concatenate(P),np.concatenate(D),.15,.013,mh)
    cf={'roble':(2.6,.38,[(6,50,1.1,.02,.08),(6,48,.66,.03,.16),(5,48,.62,.02,.2),(5,50,.6,0,.22),(0,0,0,0,.25)],.085,.03,26),
        'olivo':(2.1,.40,[(5,38,.95,.07,.14),(6,45,.66,.05,.22),(6,48,.6,.0,.24),(0,0,0,-.03,.28)],.075,.010,75),
        'acacia':(3.2,.26,[(5,38,1.25,.0,.08),(5,40,.66,-.02,.14),(6,46,.55,-.03,.16),(5,55,.5,-.03,.2),(0,0,0,0,.2)],.045,.012,46)}[tipo]
    crece((0,0,-.2),(.04,.03,1),cf[0],cf[1],0,cf[2],R,T); P=[];D=[]
    for pts,dr in T:
        k=int(cf[5]*dens); u=rg.random(k)*(len(pts)-1.001); i=u.astype(int); f=(u-i)[:,None]; P.append(pts[i]*(1-f)+pts[i+1]*f+rg.normal(0,.10 if tipo!='acacia' else .13,(k,3))*([1,1,1] if tipo!='acacia' else [1,1,.35])); D.append(dr[i]+rg.normal(0,.9,(k,3)))
    return tubos(R,mc),hojas(np.concatenate(P),np.concatenate(D),cf[3],cf[4],mh)
def pino(mc,mh,H=11.,W=2.6,dens=1.,s=0):
    R=[(np.stack([np.sin(np.linspace(0,2,9)+s)*.06,np.zeros(9),np.linspace(-.3,H,9)],1),np.linspace(.17*H/11,.012,9))]; P=[];D=[]; z=H*.09
    while z<H*.985:
        u=1-z/H; n=int(5+4*u)
        for j in range(n):
            a=rg.random()*6.283; L=W*(u**.8)*rg.uniform(.7,1.1)+.12; d=np.array([math.cos(a),math.sin(a),0.]); s_=np.linspace(0,1,7)[:,None]; pts=np.array([0,0,z+rg.normal(0,.05)])+d*L*s_+np.array([0,0,1.])*(-.42*L*s_**1.3+.16*L*s_**3); R.append((pts,np.linspace(.03*u+.006,.003,7))); ns=int(9*L*dens)+3
            for q in range(ns):
                v=rg.uniform(.12,1); b=pts[0]+d*L*v; b[2]=np.interp(v,s_[:,0],pts[:,2]); sd=1 if q%2 else -1; e=np.array([-d[1],d[0],0])*sd*.8+d*.75+[0,0,-.28]; l=(.18+.50*L*.45*(1-v*.65)); k=int(l*95*dens)+4; w=np.linspace(0,1,k)[:,None]; P.append(b+e*l*w); D.append(np.tile(e*.7,(k,1))+rg.normal(0,.75,(k,3)))
        z+=H*.021+.05*rg.random()
    return tubos(R,mc,5),hojas(np.concatenate(P),np.concatenate(D),.085,.0065,mh,'agujas')
def palmera(mc,mh,H=8.,c=1.2):
    t=np.linspace(0,1,26); tr=np.stack([c*t**1.7,.15*np.sin(t*4),H*t-.2],1); R=[(tr,.17-.07*t+.012*(np.arange(26)%2))]; P=[];D=[];LL=[]; top=tr[-1]
    for j in range(26):
        a=j*2.4+rg.normal(0,.15); el=.92-1.6*(j/26)+rg.normal(0,.1); d=np.array([math.cos(a),math.sin(a),0]); L=rg.uniform(2.7,3.5); s=np.linspace(0,1,14); ang=el-1.5*s**1.4; st=np.cumsum(np.stack([np.cos(ang),np.sin(ang)],1),0)*L/14; pts=top+d*st[:,:1]+np.array([0,0,1.])*st[:,1:]; R.append((pts,np.linspace(.028,.004,14)))
        for k in np.linspace(.12,1,70):
            b=np.array([np.interp(k,s,pts[:,i]) for i in range(3)]); f=np.array([math.cos(el-1.5*k**1.4)*d[0],math.cos(el-1.5*k**1.4)*d[1],math.sin(el-1.5*k**1.4)])
            for sd in(-1,1): P.append(b); D.append(np.array([-d[1],d[0],0])*sd*.9+f*.65+np.array([0,0,-.42])); LL.append(.78*math.sin(math.pi*(.12+.8*k))**.6)
    P=np.array(P);D=np.array(D); N=len(P); d=D+rg.normal(0,.07,D.shape); d/=np.linalg.norm(d,axis=1,keepdims=True); LL=np.array(LL)[:,None]; s_=np.cross(d,[0,0,1.]); s_/=np.linalg.norm(s_,axis=1,keepdims=True); dn=np.array([0,0,-1.])
    V=np.stack([P-s_*.013,P+s_*.013,P+d*LL*.5+s_*.02+dn*LL*.05,P+d*LL*.5-s_*.02+dn*LL*.05,P+d*LL+dn*LL*.3],1).reshape(-1,3); i=np.arange(N)*5; F=np.concatenate([np.stack([i,i+1,i+2],1),np.stack([i,i+2,i+3],1),np.stack([i+3,i+2,i+4],1)]); return tubos(R,mc,9),malla('hojas',V,F,mh,False,np.repeat(rg.random(N),5))
def mata(m,n=2600,R=1.2,h=.22,w=.005,inc=.45,n_='hierba',esp=False):
    a=rg.random(n)*6.283; r=R*np.sqrt(rg.random(n)); p=np.stack([r*np.cos(a),r*np.sin(a),np.full(n,-.02)],1); L=(h*rg.uniform(.45,1.25,n))[:,None]; q=rg.random(n)*6.283; d=np.stack([np.cos(q),np.sin(q),0*q],1); s=np.stack([-np.sin(q),np.cos(q),0*q],1)*w; up=np.array([0,0,1.]); I=(inc*rg.uniform(.2,1.4,n))[:,None]; m1=p+up*L*.55+d*L*I*.25; e=p+up*L*(1-.25*I)+d*L*I
    V=np.stack([p-s,p+s,m1+s*.8,m1-s*.8,e],1).reshape(-1,3); i=np.arange(n)*5; F=[np.stack([i,i+1,i+2],1),np.stack([i,i+2,i+3],1),np.stack([i+3,i+2,i+4],1)]
    if esp: # espigas
        t=e; dd=(e-m1); dd/=np.linalg.norm(dd,axis=1,keepdims=True); k=9; b=(t[:,None]-dd[:,None]*np.linspace(0,.10,k)[None,:,None]).reshape(-1,3); D=np.repeat(dd,k,0)+rg.normal(0,.35,(n*k,3)); g=np.cross(D,rg.normal(0,1,D.shape)); g/=np.linalg.norm(g,axis=1,keepdims=True); V2=np.stack([b-g*.006,b+g*.006,b+D*.03],1).reshape(-1,3); j=np.arange(n*k)*3+len(V); V=np.concatenate([V,V2]); F.append(np.stack([j,j+1,j+2],1))
    return malla(n_,V,np.concatenate(F),m,False,rg.random(len(V)))
def siembra(ms,f,n,x,y,e=(.7,1.3),cond=None,cam=None,pot=1.):
    k=0
    for _ in range(n*4):
        if k>=n: break
        X=rg.uniform(*x); Y=y[0]+(y[1]-y[0])*rg.random()**pot
        if cam is not None and abs(X-cam[0])>(Y-cam[1])*cam[2]+1.5: continue
        if cond and not cond(X,Y): continue
        pon(ms[rg.integers(len(ms))],(X,Y,float(f(np.array(X),np.array(Y)))),rg.uniform(*e),rg.random()*6.28); k+=1
def caja(p,s,m,r=0): V=np.array([(x,y,z) for x in(-.5,.5) for y in(-.5,.5) for z in(0,1)])*s; F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; return pon(malla('caja',V,F,m),p,1,r)
def bola(p,r,m): 
    n=24; t=np.linspace(0,np.pi,n); ph=np.linspace(0,2*np.pi,2*n,endpoint=False); T,Q=np.meshgrid(t,ph,indexing='ij'); V=np.stack([np.sin(T)*np.cos(Q),np.sin(T)*np.sin(Q),np.cos(T)],2).reshape(-1,3)*r; F=[(i*2*n+j,(i+1)*2*n+j,(i+1)*2*n+(j+1)%(2*n),i*2*n+(j+1)%(2*n)) for i in range(n-1) for j in range(2*n)]; return pon(malla('bola',V,F,m,True),p)
def saca(n):
    s=bpy.context.scene; s.render.image_settings.media_type='MULTI_LAYER_IMAGE'; s.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; s.render.image_settings.color_depth='16'; s.render.filepath=n; bpy.ops.render.render(write_still=True)
