import sys; sys.path.insert(0,'/home/user/coches')
from lib import *; from cuerpo import *
import numpy as np
from mathutils.bvhtree import BVHTree
FORMA={'macrodetails/caucasian-male-young':.70,'macrodetails/african-male-young':.12,'macrodetails/asian-male-young':.18,
'macrodetails/universal-male-young-averagemuscle-averageweight':.30,'macrodetails/universal-male-young-averagemuscle-minweight':.38,'macrodetails/universal-male-young-maxmuscle-minweight':.32,
'head/head-oval':.3,'head/head-fat-decr':.6,'nose/nose-hump-incr':.35,'nose/nose-scale-vert-incr':.35,'chin/chin-width-decr':.2,'torso/torso-vshape-incr':.3,'stomach/stomach-tone-incr':.8,'cheek/l-cheek-bones-incr':.4,'cheek/r-cheek-bones-incr':.4}
E_='expression/units/caucasian/'
OJOS={E_+'eye-left-closure':1.,E_+'eye-right-closure':1.}
DOLOR={E_+'eyebrows-left-inner-up':.5,E_+'eyebrows-right-inner-up':.5,E_+'eyebrows-left-down':.3,E_+'eyebrows-right-down':.3,E_+'mouth-open':.05}
rg=np.random.default_rng(3)
def nd(nt,t,**k):
    n=nt.nodes.new('ShaderNode'+t)
    for a,b in k.items():
        if hasattr(n,a) and a not in('Scale',): setattr(n,a,b)
        else: n.inputs[a.replace('_',' ')].default_value=b
    return n
def mat(nm,col,rough=.5,**k):
    m=bpy.data.materials.new(nm); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m,m.node_tree,b
def obj(nm,v,f,m=None,sub=0,attrs={}):
    me=bpy.data.meshes.new(nm); me.from_pydata(np.asarray(v).tolist(),[],f); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(nm,me); bpy.context.collection.objects.link(o)
    for a,x in attrs.items():
        x=np.asarray(x,np.float32); at=me.attributes.new(a,'FLOAT_VECTOR' if x.ndim==2 else 'FLOAT','POINT'); at.data.foreach_set('vector' if x.ndim==2 else 'value',x.ravel())
    if m: me.materials.append(m)
    if sub: q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=sub
    return o
def ramp(nt,src,a,b,c=0,d=1):
    r=nd(nt,'MapRange'); r.clamp=True; r.interpolation_type='SMOOTHSTEP'; nt.links.new(src,r.inputs[0])
    for i,x in enumerate((a,b,c,d)): r.inputs[1+i].default_value=x
    return r.outputs[0]
def mezcla(nt,f,a,b):
    m=nt.nodes.new('ShaderNodeMix'); m.data_type='RGBA'; L=nt.links.new
    L(f,m.inputs[0]) if not isinstance(f,float) else setattr(m.inputs[0],'default_value',f)
    for i,x in((6,a),(7,b)): L(x,m.inputs[i]) if hasattr(x,'links') else setattr(m.inputs[i],'default_value',(*x,1))
    return m.outputs[2]
def math_(nt,op,a,b=0.):
    m=nt.nodes.new('ShaderNodeMath'); m.operation=op
    for i,x in enumerate((a,b)): nt.links.new(x,m.inputs[i]) if hasattr(x,'links') else setattr(m.inputs[i],'default_value',x)
    return m.outputs[0]
def piel(mojada=1.):
    m,nt,b=mat('Piel',(.45,.24,.15),.42,Subsurface_Weight=.22,Subsurface_Scale=.006,Coat_Weight=.55*mojada,Coat_Roughness=.12); L=nt.links.new; b.inputs['Subsurface Radius'].default_value=(1,.32,.16)
    R=nd(nt,'Attribute',attribute_name='rest').outputs['Vector']
    def noi(s,d=5,r=.55): n=nd(nt,'TexNoise',Scale=s,Detail=d,Roughness=r); L(R,n.inputs['Vector']); return n.outputs[0]
    c=mezcla(nt,ramp(nt,noi(14),.35,.68),(.30,.135,.075),(.50,.27,.17)); c=mezcla(nt,ramp(nt,noi(55),.45,.75,0,.5),c,(.33,.12,.075))
    lab=nd(nt,'Attribute',attribute_name='labios').outputs['Fac']; c=mezcla(nt,math_(nt,'MULTIPLY',lab,.75),c,(.28,.075,.06)); vello=nd(nt,'Attribute',attribute_name='vello').outputs['Fac']
    c=mezcla(nt,ramp(nt,noi(7,8,.7),.55,.72,0,.65),c,(.085,.05,.032))                      # barro
    c=mezcla(nt,vello,c,(.022,.011,.006)); sg=nd(nt,'Attribute',attribute_name='sangre').outputs['Fac']; sj=math_(nt,'ADD',sg,math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',noi(260,4,.6),.5),.55)); s=ramp(nt,sj,.38,.55)
    c=mezcla(nt,ramp(nt,sg,.02,.5,0,.55),c,(.20,.022,.014)); c=mezcla(nt,s,c,mezcla(nt,ramp(nt,sg,.5,.95),(.16,.006,.004),(.055,.002,.002))); L(c,b.inputs['Base Color'])
    ro=math_(nt,'ADD',.30,math_(nt,'MULTIPLY',noi(38),.25)); L(math_(nt,'SUBTRACT',ro,math_(nt,'MULTIPLY',s,.27)),b.inputs['Roughness'])
    L(math_(nt,'SUBTRACT',.22,math_(nt,'MULTIPLY',s,.2)),b.inputs['Subsurface Weight'])
    v=nd(nt,'TexVoronoi',Scale=900); L(R,v.inputs['Vector']); h=math_(nt,'ADD',math_(nt,'MULTIPLY',v.outputs[0],.42),math_(nt,'MULTIPLY',noi(170,6),.8)); h=math_(nt,'ADD',h,math_(nt,'MULTIPLY',s,.9))
    # gotas de agua sobre la piel
    v2=nd(nt,'TexVoronoi',Scale=150); L(R,v2.inputs['Vector']); g=ramp(nt,v2.outputs[0],.34,.12,0,.9*mojada); g=math_(nt,'MULTIPLY',g,ramp(nt,noi(22),.52,.62)); h=math_(nt,'ADD',h,g)
    bp=nd(nt,'Bump',Strength=.55,Distance=.0011); L(h,bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); L(bp.outputs[0],b.inputs['Coat Normal']); return m
def pelo(nm,cur,rad,col=(.040,.017,.008),rough=.22):
    n=len(cur); k=cur.shape[1]; hc=bpy.data.hair_curves.new(nm); hc.add_curves([k]*n); hc.points.foreach_set('position',cur.astype(np.float32).ravel())
    r=(np.asarray(rad)*np.linspace(1,.35,k)[None,:]*np.ones((n,1))).astype(np.float32); hc.points.foreach_set('radius',r.ravel())
    m=bpy.data.materials.new(nm); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); h=nt.nodes.new('ShaderNodeBsdfPrincipled'); h.name='Pelo'; h.inputs['Base Color'].default_value=(*col,1); h.inputs['Roughness'].default_value=.30; h.inputs['Specular IOR Level'].default_value=.30; o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(h.outputs[0],o.inputs[0]); hc.materials.append(m); ob=bpy.data.objects.new(nm,hc); bpy.context.collection.objects.link(ob); return ob
class Jesus:
    def __init__(s,pose,ojos=True,forma=None,semilla=3,raiz=(0,0,0)):
        s.rg=np.random.default_rng(semilla); s.c=c=Cuerpo({**FORMA,**DOLOR,**(OJOS if ojos else {}),**(forma or {})}); s.v=c.pose(pose,raiz=raiz)
        s.caras=[f for f,g in zip(c.F,c.G) if g=='body']; s.tri=[t for f in s.caras for t in((f[0],f[1],f[2]),(f[0],f[2],f[3]))]
        s.bvh=BVHTree.FromPolygons(s.v.tolist(),s.caras); T=np.array(s.tri); a,b,d=(s.v[T[:,i]] for i in range(3)); s.nt=np.cross(b-a,d-a); s.at=np.linalg.norm(s.nt,axis=1)/2; s.nt/=2*s.at[:,None]+1e-12; s.T=T
        s.Rh=c.R['head']; s.h0=c.B['head'][1]; s.hw=c.H['head']; s.up=s.Rh@np.array([0,0,1.])
    def cab(s,p): return (np.asarray(p)-s.h0)@s.Rh.T+s.hw    # coordenadas de reposo de la cabeza -> mundo
    def cuerpo(s,trazos=(),sub=2,mojada=1.):
        c=s.c; V=c.V; lab=np.zeros(len(V))
        lp=(np.abs(V[:,0])<.028)&(V[:,1]<-.118)&(V[:,2]>s.boca()-.010)&(V[:,2]<s.boca()+.009); lab[lp]=1
        o=obj('Cuerpo',s.v,s.caras,None,0,dict(rest=V,labios=lab,vello=s.vello())); q=o.modifiers.new('s','SUBSURF'); q.levels=sub; bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.modifier_apply(modifier='s'); me=o.data
        P=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); sg=np.zeros(len(P))
        from scipy.spatial import cKDTree
        if trazos:
            K=cKDTree(P)
            for (Q,w) in trazos:
                for q,r in zip(Q,w):
                    i=K.query_ball_point(q,r*2.2)
                    if i: d=np.linalg.norm(P[i]-q,axis=1)/r; sg[i]=np.maximum(sg[i],np.exp(-d**2*.75))
        a=me.attributes.new('sangre','FLOAT','POINT'); a.data.foreach_set('value',sg.astype(np.float32)); me.materials.append(piel(mojada))
        for lado in 'lr':
            fs=[f for f,g in zip(c.F,c.G) if g==f'helper-{lado}-eye']; m,nt,b=mat('Ojo',(.5,.45,.4),.08,Coat_Weight=1); obj('Ojo',s.v,fs,m,1)
        s.o=o; return o
    def vello(s):
        V=s.c.V; w=np.zeros(len(V)); hd=V[:,2]>s.c.V[:,2].max()*.0+s.h0[2]-.10
        if hasattr(s,'cuero'): w[s.cuero(V)&hd]=.95
        if hasattr(s,'zona'): w[s.zona(V)&hd&(w==0)]=.6
        return w
    def boca(s):
        a=target('mouth/mouth-lowerlip-volume-incr')[0]; b=target('mouth/mouth-upperlip-volume-incr')[0]; return (s.c.V[a][:,2].mean()+s.c.V[b][:,2].mean())/2
    def reguero(s,p,largo,ancho=.0035,vag=.35,paso=.0012):
        p=Vector(p); Q=[];W=[]; n=int(largo/paso); a=s.rg.normal()*.5
        for i in range(n):
            q,no,_,_=s.bvh.find_nearest(p)
            if q is None: break
            g=Vector((0,0,-1)); t=g-no*g.dot(no); L=t.length
            if L<.12: break
            t.normalize(); a=a*.97+s.rg.normal()*.085*vag; t=(t+no.cross(t)*a).normalized(); Q.append(np.array(q)); u=i/n; W.append(ancho*(1-.55*u)*(1+.25*math.sin(i*.11+a*4))*(1.5 if i>n-8 else 1)); p=q+t*paso+no*.0004
        return np.array(Q),np.array(W)
    def raices(s,fn,n):
        c=s.c; R=c.V[s.T].mean(1); ok=fn(R); i=np.flatnonzero(ok); w=s.at[i]/s.at[i].sum(); k=s.rg.choice(i,n,p=w); u=s.rg.random((n,2)); f=u.sum(1)>1; u[f]=1-u[f]; A,B,C=(s.v[s.T[k,j]] for j in range(3)); p=A+(B-A)*u[:,:1]+(C-A)*u[:,1:]
        A,B,C=(c.V[s.T[k,j]] for j in range(3)); r=A+(B-A)*u[:,:1]+(C-A)*u[:,1:]; return p,s.nt[k],r
    def crece(s,p,n,d0,largo,pasos,grav=.16,sep=.004,ruido=.05,g=(0,0,-1)):
        G=Vector(g); out=np.zeros((len(p),pasos,3)); 
        for i in range(len(p)):
            q=Vector(p[i]); d=Vector(d0[i]).normalized(); st=largo[i]/pasos; off=sep*((.5+2.2*s.rg.random()**2) if pasos>20 else 1+s.rg.random()); j=Vector(s.rg.normal(size=3))*ruido
            f1=s.rg.random()*6.28; am=.10*s.rg.random() if pasos>20 else 0; ej=Vector(s.rg.normal(size=3)).normalized()
            for k in range(pasos):
                out[i,k]=q; d=d+ej*am*math.sin(k*.55+f1); d=(d+G*grav+j*.5+Vector(s.rg.normal(size=3))*ruido*.4).normalized(); q=q+d*st; r,no,_,dist=s.bvh.find_nearest(q)
                if r is not None and dist<.06:
                    h=(q-r).dot(no)
                    if h<off: q=r+no*off; d=(d-no*min(0,d.dot(no))).normalized()
                    elif k<pasos*.33 and pasos>20 and h>off*1.4: q=r+no*(off*1.4+(h-off*1.4)*k/pasos)
        return out
    def hijos(s,cur,n,radio,punta=.15,ruido=.0012):
        N,K,_=cur.shape; t=np.linspace(0,1,K); of=s.rg.normal(size=(N,n,3))*radio; pr=(1-(1-punta)*(np.minimum(1,t*3.2)**.7 if K>20 and punta<.3 else t**.7))[None,None,:,None]; w=s.rg.normal(size=(N,n,6,3))*ruido; w=w+(s.rg.normal(size=(N,1,6,3))*ruido*2.4 if K>20 else 0); W=np.zeros((N,n,K,3))
        x=t*5; i0=np.minimum(x.astype(int),4); fr=(x-i0)[None,None,:,None]; W=w[:,:,i0]*(1-fr)+w[:,:,i0+1]*fr
        return (cur[:,None]+of[:,:,None]*pr+W*np.minimum(1,t*3)[None,None,:,None]).reshape(-1,K,3)
    def melena(s,guias=1500,hijos=22,largo=.33,grav=.30,mojado=True):
        V=s.c.V; ojo=np.mean([V[list(s.c.jv['joint-l-eye'])].mean(0),V[list(s.c.jv['joint-r-eye'])].mean(0)],0); s.ojo=ojo; ez,ey=ojo[2],ojo[1]; top=V[s.T].reshape(-1,3)[:,2].max()
        def cuero(R): # línea del pelo
            y=R[:,1]-ey; z=R[:,2]-ez; x=np.abs(R[:,0]); return (z>.058-1.05*np.clip(y-.016,0,1))&(z>-.045)&~((y<.080)&(z<.012))
        s.cuero=cuero; p,n,r=s.raices(cuero,guias); lado=np.sign(r[:,0]+s.rg.normal(size=guias)*.004); d=np.stack([lado*1.,.45+0*lado,0*lado],1)@s.Rh.T; d=d-n*(d*n).sum(1)[:,None]+n*.10
        L=largo*(.75+.35*s.rg.random(guias)); g=s.crece(p,n,d,L,30,grav=grav); s.g=g; H=s.hijos(g,hijos,.0036 if mojado else .006,.07 if mojado else .5,.0016)
        s.pel=pelo('Melena',H,.00005 if len(H)>20000 else .00009); return s.pel
    def barba(s,n=9000):
        V=s.c.V; ez,ey=s.ojo[2],s.ojo[1]; bz=s.boca()
        def zona(R):
            x=np.abs(R[:,0]); y=R[:,1]; z=R[:,2]; dz=z-bz
            labio=(x<.030)&(np.abs(dz+.001)<.0095)&(y<ey+.02)
            bajo=(dz<.004+ .75*np.clip(x-.030,0,1))&(dz>-.062)&(y<ey+.085); big=(dz>.006)&(dz<.021-.25*x)&(x<.036)&(y<ey+.01); patilla=(x>.055)&(y>ey+.03)&(y<ey+.080)&(z<ez-.0)&(dz>-.02)
            return ((bajo|big|patilla)&~labio)
        s.zona=zona
        def crea(z,n,L,nm,ch,dd):
            p,no,r=s.raices(z,n); sx=np.sign(r[:,0]); d=no*.45+np.stack([sx*dd,-.15+0*sx,-1+0*sx],1)@s.Rh.T; b=(r[:,2]-bz); l=L*(.7+.6*s.rg.random(n))*np.clip(1.15-np.abs(r[:,0])*9,.35,1)*np.where(b>.004,.38,1); g=s.crece(p,no,d,l,9,grav=.10,sep=.0015,ruido=.09); return s.hijos(g,ch,.0016,.5,.0009)
        H=crea(zona,n,.050,'b',4,.12); ce=lambda R:(np.abs(R[:,0])>.013)&(np.abs(R[:,0])<.052)&(R[:,2]-ez>.017-.12*np.abs(np.abs(R[:,0])-.032))&(R[:,2]-ez<.0265-.22*np.abs(np.abs(R[:,0])-.028))&(R[:,1]<ey+.03)
        def ceja(R): # arco que se afina hacia la sien
            x=np.abs(R[:,0]); u=np.clip((x-.012)/.042,0,1); cen=ez+.0205+.0055*np.sin(np.pi*np.clip(u*.85,0,1))-.004*u**3; an=.0036*(1-.75*u**2)*np.clip(u*7+.25,0,1); return (x>.012)&(x<.054)&(np.abs(R[:,2]-cen)<an*1.0+.0006)&(R[:,1]<ey+.035)
        # muestreo fino: las caras son grandes, así que se filtran las raíces una a una
        def cj(m):
            V_=s.c.V[s.T].mean(1); i=np.flatnonzero((np.abs(V_[:,0])<.07)&(np.abs(V_[:,2]-ez-.022)<.022)&(V_[:,1]<ey+.05)); w=s.at[i]/s.at[i].sum(); k=s.rg.choice(i,m,p=w); u=s.rg.random((m,2)); f=u.sum(1)>1; u[f]=1-u[f]; X=lambda W:(W[s.T[k,0]]+(W[s.T[k,1]]-W[s.T[k,0]])*u[:,:1]+(W[s.T[k,2]]-W[s.T[k,0]])*u[:,1:]); r=X(s.c.V); q=ceja(r)&(s.rg.random(m)<.9); return X(s.v)[q],s.nt[k][q],r[q]
        p,no,r=cj(14000); n_=len(p); sx=np.sign(r[:,0]); u=np.clip((np.abs(r[:,0])-.012)/.042,0,1); d=no*.30+np.stack([sx*(.35+.9*u),0*sx+.05,.85-1.25*u+s.rg.normal(size=n_)*.18],1)@s.Rh.T; g=s.crece(p,no,d,.0085*(.6+.6*s.rg.random(n_)),9,grav=.0,sep=.0006,ruido=.05)
        # pestañas
        PE=[]
        for f,gn in zip(s.c.F,s.c.G):
            if 'eyelashes' in gn and len(f)==4:
                ds=[s.bvh.find_nearest(Vector(s.v[v]))[3] for v in f]; o_=np.argsort(ds); a_,b_=s.v[f[o_[0]]],s.v[f[o_[1]]]; c_,d_=s.v[f[o_[2]]],s.v[f[o_[3]]]
                if np.linalg.norm(c_-a_)+np.linalg.norm(d_-b_)>np.linalg.norm(d_-a_)+np.linalg.norm(c_-b_): c_,d_=d_,c_
                for _ in range(5): t=s.rg.random(); q=a_+(b_-a_)*t; e=c_+(d_-c_)*(t+s.rg.normal()*.15); PE.append(q+(e-q)*np.linspace(0,1,9)[:,None]*(.6+.4*s.rg.random()))
        if PE: g=np.concatenate([g,np.array(PE)])
        pelo('Barba',np.concatenate([H,g]),.00008); 
    def corona(s,dz=.052,nsp=95):
        c0=np.array([0,s.ojo[1]+.075,s.ojo[2]+dz]); inc=.16; m,nt,b=mat('Espino',(.045,.026,.014),.6,Coat_Weight=.22,Coat_Roughness=.3); L=nt.links.new; tc=nd(nt,'TexCoord'); n=nd(nt,'TexNoise',Scale=160,Detail=6); L(tc.outputs['Object'],n.inputs['Vector']); L(mezcla(nt,ramp(nt,n.outputs[0],.4,.62),(.02,.011,.006),(.13,.075,.04)),b.inputs['Base Color']); bp=nd(nt,'Bump',Strength=.7,Distance=.0012); L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
        cu=bpy.data.curves.new('Corona','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=3; cu.materials.append(m); th=np.linspace(0,2*np.pi,72,endpoint=False); s.espinas=[]; tv=[];tf=[]
        bv=BVHTree.FromPolygons(s.c.V.tolist(),s.caras); R0=[]
        for t in th:
            d=np.array([math.sin(t),-math.cos(t),-inc*math.cos(t)*0]); h=bv.ray_cast(Vector(c0+d*.4+np.array([0,0,.010*math.cos(t)*-1])),Vector(-d)); R0.append(np.linalg.norm(np.array(h[0])[:2]-c0[:2]) if h[0] else .09)
        R0=np.array(R0)
        def pt(t,r,z): i=(t/(2*np.pi)*72)%72; a=int(i); f=i-a; q=R0[a]*(1-f)+R0[(a+1)%72]*f+r; return c0+np.array([math.sin(t)*q,-math.cos(t)*q,z+.012*math.cos(t+3.14)])
        for k in range(6):
            f1,f2=s.rg.random(2)*6.28; w=s.rg.integers(3,6); am=.0065; rr=.0021+.0012*s.rg.random(); sp=cu.splines.new('POLY'); sp.points.add(143); sp.use_cyclic_u=True; ce=[]
            for i in range(144):
                t=i/144*2*np.pi; q=s.cab(pt(t,.0105+am*math.sin(w*t+f1)+.0012*math.sin(23*t+f2),am*1.35*math.cos(w*t+f1)+.0015*math.sin(17*t+f1))); ce.append(q); sp.points[i].co=(*q,1); sp.points[i].radius=rr*(1+.18*math.sin(29*t+f1))
            ce=np.array(ce); cen=ce.mean(0)
            for _ in range(nsp//6):
                i=s.rg.integers(144); q=ce[i]; o=(q-cen); o/=np.linalg.norm(o); tg=ce[(i+1)%144]-q; tg/=np.linalg.norm(tg); d=o*(.75+.5*s.rg.random())+tg*s.rg.normal()*.55+s.up*s.rg.normal()*.75
                if s.rg.random()<.22: d=-o*.6+s.up*s.rg.normal()*.4
                d/=np.linalg.norm(d); Lg=.016+.018*s.rg.random(); a=np.cross(d,tg); a/=np.linalg.norm(a)+1e-9; b2=np.cross(d,a); j=len(tv); bend=a*Lg*.12*s.rg.normal()
                for u,r in((0,.0021),(.18,.0013),(.55,.0007),(1,.00006)): tv+= [q+d*Lg*u+bend*u*u+r*(a*math.cos(x)+b2*math.sin(x)) for x in np.arange(8)*math.pi/4]
                for l in range(3): tf+=[(j+l*8+x,j+l*8+(x+1)%8,j+l*8+8+(x+1)%8,j+l*8+8+x) for x in range(8)]
                s.espinas.append((q+d*Lg+bend,d,q))
        o=bpy.data.objects.new('Corona',cu); bpy.context.collection.objects.link(o); obj('Espinas',tv,tf,m); s.c0=c0
    def sangre_frente(s,n=11):
        T=[]
        for i in range(n+4):
            t=(-1 if i%2 else 1)*(.13+.95*((i//2+s.rg.random()*.8)/((n+4)/2))); d=np.array([math.sin(t),-math.cos(t),0]); p=s.cab(s.c0+d*.095+np.array([0,0,-.005+.006*s.rg.random()])); L=(.018+.045*s.rg.random()) if i%5 in(2,3) else (.065+.10*s.rg.random()); Q,w=s.reguero(p,L,.0014+.0015*s.rg.random(),vag=.8)
            if len(Q): T.append((Q,w)); T.append((Q[-1:],w[-1:]*1.9)); T.append((Q[:3],w[:3]*2.2))
        return T
