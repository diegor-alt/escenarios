# primer plano de la mano clavada: líneas de la palma, sangre con grosor, clavo forjado y madera manchada
from camino import *; import cv2; from figura import nd,mat,ramp,mezcla,math_; from scipy.interpolate import splprep,splev
RES=.12; U0,U1,V0,V1=-85.,205.,-105.,100. # milímetros en el plano de la palma: u hacia los dedos, v hacia el pulgar
MW,MH=int(round((U1-U0)/RES)),int(round((V1-V0)/RES))
def sm_(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
class Mapa: # lienzo en milímetros
    def __init__(s,u0,u1,v0,v1,r): s.u0,s.v1,s.r=u0,v1,r; s.W,s.H=int(round((u1-u0)/r)),int(round((v1-v0)/r)); s.e=(u0,u1,v0,v1)
    def cero(s): return np.zeros((s.H,s.W),np.float32)
    def px(s,p): p=np.asarray(p,float); return np.stack([(p[...,0]-s.u0)/s.r,(s.v1-p[...,1])/s.r],-1)
    def cerca(s,p,mar): # distancia (mm) a una curva y punto de la curva más cercano (0..1), en la ventana que la rodea
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; n=max(8,int(L[-1]/s.r*1.6)); t=np.linspace(0,L[-1],n); q=s.px(np.stack([np.interp(t,L,p[:,0]),np.interp(t,L,p[:,1])],1)); m=int(mar/s.r)+3
        a=np.floor(q.min(0)).astype(int)-m; b=np.ceil(q.max(0)).astype(int)+m+1; x0,y0=np.maximum(a,0); x1,y1=min(s.W,b[0]),min(s.H,b[1])
        if x1-x0<4 or y1-y0<4: return None
        g=np.full((y1-y0,x1-x0),255,np.uint8); i=np.round(q-[x0,y0]).astype(int); ok=(i[:,0]>=0)&(i[:,1]>=0)&(i[:,0]<x1-x0)&(i[:,1]<y1-y0)
        if not ok.any(): return None
        i=i[ok]; u=(np.arange(n)/(n-1))[ok]; g[i[:,1],i[:,0]]=0; d,la=cv2.distanceTransformWithLabels(g,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); T=np.zeros(la.max()+1); T[la[i[:,1],i[:,0]]]=u; return (slice(y0,y1),slice(x0,x1)),d*s.r,T[la]
    def ruido(s,esc,sem=0,oct_=5): # nube de detalle, esc = tamaño en mm de la mancha mayor
        g=np.random.default_rng(sem); o=s.cero(); a=1.; t=0.
        for k in range(oct_):
            c=esc/2**k/s.r
            if c<1.5: break
            n=g.normal(size=(int(s.H/c)+4,int(s.W/c)+4)).astype(np.float32); z=cv2.resize(n,None,fx=c,fy=c,interpolation=cv2.INTER_CUBIC); y,x=(z.shape[0]-s.H)//2,(z.shape[1]-s.W)//2; o+=a*z[y:y+s.H,x:x+s.W]; t+=a*a; a*=.55
        return o/math.sqrt(t)
def spl(p,n=300): p=np.asarray(p,float); return np.stack(splev(np.linspace(0,1,n),splprep(p.T,s=0,k=min(3,len(p)-1))[0]),1)
def ejes(j):
    B=j.c.B; W=B['wrist.R'][1]; u=B['finger3-1.R'][1]-W; u/=np.linalg.norm(u); v=B['finger2-1.R'][1]-B['finger5-1.R'][1]; v-=u*(u@v); v/=np.linalg.norm(v); return W,np.stack([u,v,np.cross(u,v)])
def palma(j,sem=5): # -> alturas de piel (mm), color y sangre
    M=Mapa(U0,U1,V0,V1,RES); W,E=ejes(j); g=np.random.default_rng(sem); J=lambda k:((j.c.B[k+'.R'][1]-W)@E.T)[:2]*1000; K2=lambda k:((j.c.B[k+'.R'][2]-W)@E.T)[:2]*1000; h=M.cero(); cr=M.cero(); ar=M.cero(); ve=M.cero()
    def surco(p,A,s1,A2=0.,s2=2.,tap=.18,c=1.):
        q=M.cerca(p,max(3.2*s1,2.6*s2 if A2 else 0)+.4)
        if q is None: return
        v,d,t=q; w=sm_(t,0,tap)*sm_(1-t,0,tap)*(.72+.28*np.sin(t*23+p[0,0])); x=np.exp(-(d/s1)**2)*w; h[v]-=A*x+A2*np.exp(-(d/s2)**2)*w-.16*A*np.exp(-((d-2.3*s1)/s1)**2)*w; cr[v]=np.maximum(cr[v],np.clip(x+.30*np.exp(-(d/(2.6*s1))**2)*w,0,1)*c)
    tem=lambda p,k=.35:spl(p)+np.cumsum(g.normal(size=(300,2))*k*.12,0)*np.linspace(0,1,300)[:,None]*np.linspace(1,0,300)[:,None]*3
    for p,A,s1,A2,s2 in(([(84,37),(76,27),(65,17),(50,10),(33,6),(13,7)],.62,.42,.75,2.6),([(84,36),(80,25),(72,10),(63,-7),(54,-22),(46,-34)],.52,.38,.55,2.3),([(77,-51),(82,-36),(89,-19),(96,-4),(105,9)],.58,.40,.65,2.5),([(17,-3),(40,-5),(62,-4),(86,-2)],.20,.30,.25,2.),([(-4,30),(1.5,14),(2.5,-2),(.5,-17),(-5,-33)],.26,.42,.42,2.6),([(-11,29),(-6,13),(-5.5,-4),(-8,-19),(-14,-33)],.20,.40,.34,2.4),([(-13,12),(-12,2),(-13,-9)],.12,.34,.2,2.),([(98,-38),(103,-25),(107,-12),(109,-2)],.20,.28,.2,1.8),([(56,12),(63,1),(67,-9)],.16,.25,0,1),([(40,8),(46,-6),(47,-18)],.14,.25,0,1),([(30,32),(40,24),(47,13)],.12,.25,0,1),([(24,28),(33,21),(40,11)],.12,.25,0,1),([(72,-44),(70,-30),(74,-18)],.13,.25,0,1)): surco(tem(p),A,s1,A2,s2)
    for i in range(2,6): # pliegues de los dedos
        a,b,c,e=J(f'finger{i}-1'),J(f'finger{i}-2'),J(f'finger{i}-3'),K2(f'finger{i}-3')
        for o,dr,A,hl,dob in((a+(b-a)*(.36 if i<5 else .30),b-a,.50,11.5,2.3),(b,c-a,.52,10.,2.0),(c,e-b,.44,9.,0)):
            dr=dr/np.linalg.norm(dr); n=np.array([-dr[1],dr[0]])
            for z in((0,dob) if dob else (0,)): q=np.linspace(-1,1,7)[:,None]; surco(tem(o+dr*(z-dob/2)+n*q*hl+dr*(q**2-.4)*(1.3 if z else -.8)+g.normal(size=(7,2))*.22,.2),A*(1 if z==0 else .7),.34,A*.8,1.7,.10)
            for _ in range(7): q=np.linspace(-1,1,5)[:,None]; surco(tem(o+dr*g.normal()*3.2+n*(q*hl*g.uniform(.25,.7)+g.normal()*3)+g.normal(size=(5,2))*.2,.2),.10*g.uniform(.5,1.4),.20,c=.4)
    a,b,c,e=J('finger1-1'),J('finger1-2'),J('finger1-3'),K2('finger1-3')
    for o,dr,A in((c,e-b,.50),(b+(c-b)*.28,c-b,.38)):
        dr=dr/np.linalg.norm(dr); n=np.array([-dr[1],dr[0]])
        for z in(0,2.2): q=np.linspace(-1,1,7)[:,None]; surco(tem(o+dr*z+n*q*15+dr*(q**2-.4)*2.0+g.normal(size=(7,2))*.25,.2),A*(1 if z==0 else .6),.36,A*.9,1.9,.22)
    for _ in range(1500): # red de arrugas finas
        o=np.array([g.uniform(-12,190),g.uniform(-75,85)]); th=(g.normal(.5*np.pi,.42) if g.random()<.62 else g.normal(0.,.42)); L=g.gamma(2.2,2.6)+1.5; q=np.linspace(-.5,.5,4)[:,None]; surco(spl(o+np.array([math.cos(th),math.sin(th)])*q*L+g.normal(size=(4,2))*L*.05,60),g.uniform(.02,.085),g.uniform(.13,.22),tap=.35,c=.22)
    for _ in range(26): # rozaduras de las caídas, en la base de la mano
        o=np.array([g.normal(26,9),g.normal(-22,9)]) if g.random()<.7 else np.array([g.normal(34,7),g.normal(30,7)]); th=g.normal(.25,.22); L=g.uniform(5,17); q=M.cerca(spl(o+np.array([math.cos(th),math.sin(th)])*np.linspace(-.5,.5,4)[:,None]*L+g.normal(size=(4,2))*.3,80),1.6)
        if q: v,d,t=q; x=np.exp(-(d/g.uniform(.18,.42))**2)*sm_(t,0,.3)*sm_(1-t,0,.3); ar[v]=np.maximum(ar[v],x*g.uniform(.4,1)); h[v]-=.10*x
    for p,s1,A in(([(-85,6),(-60,8),(-30,5),(-6,8),(10,12)],1.5,.42),([(-85,-9),(-55,-6),(-30,-12),(-10,-9),(6,-14)],1.3,.36),([(-50,-5),(-36,2),(-22,3)],1.0,.25),([(-85,21),(-50,18),(-20,22),(8,31)],1.4,.35)): # venas de la muñeca
        v,d,t=M.cerca(tem(p),5*s1); x=np.exp(-(d/s1)**2)*sm_(1-t,0,.35); ve[v]=np.maximum(ve[v],x); h[v]+=A*np.exp(-(d/(1.3*s1))**2)*sm_(1-t,0,.35)
    for p,A in(([(-85,1),(-40,1.5),(-4,2)],.85),([(-85,10),(-40,9.5),(-4,8)],.65)): v,d,t=M.cerca(spl(p),9); h[v]+=A*np.exp(-(d/2.5)**2)*sm_(1-t,0,.3) # tendones
    h+=.028*M.ruido(2.4,3,4)+.012*M.ruido(.9,4,2); su=np.clip(sm_(M.ruido(26,8,6),.35,1.5)*.8+cr*sm_(M.ruido(34,9,4),-.9,.9)*.9,0,1)
    mo=.5+.16*M.ruido(17,21,4); yy,xx=np.mgrid[0:M.H,0:M.W].astype(np.float32); X=M.u0+(xx+.5)*M.r; Y=M.v1-(yy+.5)*M.r
    for k,r_,a_ in((K2('finger2-3'),13,.55),(K2('finger3-3'),13,.55),(K2('finger4-3'),13,.55),(K2('finger5-3'),12,.55),(e,14,.55),(np.array([38,30]),20,.32),(np.array([40,-30]),19,.28),(np.array([96,8]),12,.24),(np.array([95,-14]),12,.24),(np.array([66,-4]),17,-.34)): mo+=a_*np.exp(-((X-k[0])**2+(Y-k[1])**2)/r_**2).astype(np.float32)
    mo=np.clip(mo,0,1)
    # --- sangre: charco alrededor del clavo y regueros que siguen la gravedad
    G=(E@(j.c.R['wrist.R'].T@np.array([0,0,-1.])))[:2]; G/=np.linalg.norm(G); lat=np.array([-G[1],G[0]]); c0=((j.c.B['wrist.R'][1]*.42+j.c.B['finger3-1.R'][1]*.58-W)@E.T)[:2]*1000; t_=M.cero(); ti=M.cero(); FIN=[]
    yy,xx=np.mgrid[0:M.H,0:M.W].astype(np.float32); X=M.u0+(xx+.5)*M.r-c0[0]; Y=M.v1-(yy+.5)*M.r-c0[1]; a=X*G[0]+Y*G[1]; b=X*lat[0]+Y*lat[1]; r=np.hypot(b,np.where(a>0,a*.62,a*1.05)); th=np.arctan2(b,a); ra=10.6*(1+.10*np.sin(3*th+1)+.07*np.sin(5*th+2.2)+.05*np.sin(9*th+.5)); t_=np.maximum(t_,.62*np.sqrt(np.clip(1-(r/ra)**2,0,1)).astype(np.float32))
    def hilo(o,L,w0,T,mea=1.,sigue=True):
        p=[np.array(o,float)]; an=g.normal()*.18; n=int(L/.3)
        for k in range(n): an=an*.975+g.normal()*.036*mea; d=G*math.cos(an)+lat*math.sin(an); p.append(p[-1]+d*.3)
        p=np.array(p); q=M.cerca(p,w0*3.2+1)
        if q is None: return p
        v,d,t=q; w=w0*(1+.20*np.sin(t*L*.21+o[0])+.11*np.sin(t*L*.63+o[1]))*(1.15-.35*t); bu=0 if sigue else 1; w=w*(1+bu*.55*np.exp(-((1-t)/.035)**2)); x=T*np.sqrt(np.clip(1-(d/w)**2,0,1)); t_[v]=np.maximum(t_[v],x+bu*.25*x*np.exp(-((1-t)/.05)**2)); ti[v]=np.maximum(ti[v],.55*np.exp(-(d/(w*1.9))**2)*(.35+.65*sm_(1-t,0,.6))); return p
    for o,L,w0,T,s_ in((-8.6,95,.95,.34,True),(-4.6,100,1.55,.46,True),(.4,100,1.05,.38,True),(4.6,96,1.75,.50,True),(8.8,90,.80,.30,True),(-10.6,24,.75,.30,False),(10.9,17,.62,.27,False)): FIN.append((hilo(c0+G*math.sqrt(max(0,81-o*o))*.8+lat*o,L,w0,T,1.,s_),w0) if s_ else (hilo(c0+G*3+lat*o,L,w0,T,1.4,s_),0))
    for _ in range(70): # salpicaduras
        o=c0+g.normal(size=2)*np.array([20,17]); rr=.16+.75*g.random()**3; q=M.cerca(np.array([o,o+G*rr*g.uniform(.2,1.6)]),rr*1.6+.3)
        if q: v,d,t=q; t_[v]=np.maximum(t_[v],.30*rr*np.sqrt(np.clip(1-(d/rr)**2,0,1)))
    t_=cv2.GaussianBlur(t_,(0,0),1.1); ti=np.clip(cv2.GaussianBlur(ti,(0,0),5)*(.75+.35*M.ruido(9,12,4)),0,.8)
    return M,dict(h=h,cr=cr,su=su,ve=ve,ar=ar,t=t_,ti=ti,mo=mo),[x for x in FIN if x[1]],E,W
def imagen(nm,M,*c): # tres canales -> imagen de datos
    im=bpy.data.images.new(nm,M.W,M.H,alpha=False,float_buffer=True,is_data=True); a=np.ones((M.H,M.W,4),np.float32)
    for i,x in enumerate(c): a[...,i]=x
    im.pixels.foreach_set(a[::-1].ravel()); im.update(); im.pack(); return im
def lee_img(nt,im,x,y):
    v=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(x,v.inputs[0]); nt.links.new(y,v.inputs[1]); t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; t.extension='CLIP'; t.interpolation='Linear'; nt.links.new(v.outputs[0],t.inputs[0]); s=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(t.outputs[0],s.inputs[0]); return s.outputs[0],s.outputs[1],s.outputs[2]
def mezN(nt,f,a,b): # mezcla de normales
    m=nt.nodes.new('ShaderNodeMix'); m.data_type='VECTOR'; I=[i for i in m.inputs if i.type=='VECTOR' and i.name in('A','B')]; nt.links.new(f,[i for i in m.inputs if i.name=='Factor' and i.type=='VALUE'][0]); nt.links.new(a,I[0]); nt.links.new(b,I[1]); n=nd(nt,'VectorMath',operation='NORMALIZE'); nt.links.new([o for o in m.outputs if o.type=='VECTOR'][0],n.inputs[0]); return n.outputs[0]
def roja(nt,t): return mezcla(nt,ramp(nt,t,.04,.42),(.24,.010,.007),(.042,.0022,.0018))
def piel_mano(j,M,D,E,W):
    o=j.o; me=o.data; n=len(me.vertices); R=np.empty(n*3,np.float32); me.attributes['rest'].data.foreach_get('vector',R); R=R.reshape(-1,3); q=(R-W)@E.T*1000; F=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',F); F=F.reshape(-1,4); nn=np.cross(R[F[:,2]]-R[F[:,0]],R[F[:,3]]-R[F[:,1]]); N=np.zeros_like(R)
    for k in range(4): np.add.at(N,F[:,k],nn)
    N/=np.linalg.norm(N,axis=1)[:,None]+1e-12; den=(q[:,0]>U0)&(q[:,0]<U1)&(q[:,1]>V0)&(q[:,1]<V1)&(np.abs(q[:,2])<70); fr=-(N@E[2]); pa=np.where(den,sm_(fr,-.55,-.05),0)*sm_(q[:,0],U0,-55); me.attributes.new('palma','FLOAT','POINT').data.foreach_set('value',pa.astype(np.float32)); a=np.empty(n,np.float32); me.attributes['sangre'].data.foreach_get('value',a); a[den&(q[:,0]>-40)]*=0; me.attributes['sangre'].data.foreach_set('value',a) # la sangre vieja de esta mano se cambia por la nueva
    m=me.materials[0]; nt=m.node_tree; L=nt.links.new; b=nt.nodes['Principled BSDF']; re=nd(nt,'Attribute',attribute_name='rest').outputs['Vector']; s=nd(nt,'VectorMath',operation='SUBTRACT'); L(re,s.inputs[0]); s.inputs[1].default_value=tuple(W); C=[]
    for ax,(p0,p1) in zip(E[:2],((U0,U1),(V0,V1))): d=nd(nt,'VectorMath',operation='DOT_PRODUCT'); L(s.outputs[0],d.inputs[0]); d.inputs[1].default_value=tuple(ax*1000/(p1-p0)); C.append(math_(nt,'ADD',d.outputs['Value'],-p0/(p1-p0)))
    h,t,ti=lee_img(nt,imagen('PalmaA',M,D['h'],D['t'],D['ti']),*C); cr,su,ve=lee_img(nt,imagen('PalmaB',M,D['cr'],D['su'],D['ve']),*C); ar,mo,_=lee_img(nt,imagen('PalmaC',M,D['ar'],D['mo'],D['ar']*0),*C); pm=nd(nt,'Attribute',attribute_name='palma').outputs['Fac']; X=lambda f,k:math_(nt,'MULTIPLY',math_(nt,'MULTIPLY',f,pm),k)
    c=b.inputs['Base Color'].links[0].from_socket; c=mezcla(nt,math_(nt,'MULTIPLY',pm,.52),c,mezcla(nt,ramp(nt,mo,.30,.70),(.60,.345,.245),(.47,.205,.145))); c=mezcla(nt,X(ve,.34),c,(.24,.19,.20)); c=mezcla(nt,X(cr,.78),c,(.17,.060,.038)); c=mezcla(nt,X(su,.50),c,(.085,.050,.033)); c=mezcla(nt,X(ar,.75),c,(.26,.030,.020)); c=mezcla(nt,X(ti,.80),c,(.27,.030,.020)); co=math_(nt,'MULTIPLY',ramp(nt,t,.015,.075),pm); c=mezcla(nt,co,c,roja(nt,t)); L(c,b.inputs['Base Color'])
    r0=b.inputs['Roughness'].links[0].from_socket; no=math_(nt,'SUBTRACT',1.,co); L(math_(nt,'ADD',math_(nt,'MULTIPLY',r0,no),math_(nt,'MULTIPLY',co,.10)),b.inputs['Roughness']); w0=b.inputs['Subsurface Weight'].links[0].from_socket; L(math_(nt,'MULTIPLY',w0,no),b.inputs['Subsurface Weight'])
    n0=b.inputs['Normal'].links[0].from_socket; ge=nt.nodes.new('ShaderNodeNewGeometry').outputs['Normal']; nb=mezN(nt,math_(nt,'MULTIPLY',pm,.72),n0,ge); B1=nd(nt,'Bump',Strength=1.,Distance=.001); L(math_(nt,'MULTIPLY',h,pm),B1.inputs['Height']); L(nb,B1.inputs['Normal']); B2=nd(nt,'Bump',Strength=1.,Distance=.001); L(math_(nt,'ADD',t,math_(nt,'MULTIPLY',h,.25)),B2.inputs['Height']); nf=mezN(nt,co,B1.outputs[0],B2.outputs[0]); L(nf,b.inputs['Normal']); L(nf,b.inputs['Coat Normal'])
    return q,pa
def clavo_forjado(p,giro=17,inc=(.10,.06)): # cabeza cuadrada, martilleada, de cuatro caras
    pr=[(-.020,.0040),(.0002,.0043),(.0006,.0084),(.0012,.0094),(.0030,.0097),(.0038,.0092),(.0062,.0044),(.0071,.0014),(.0072,.0)]; z=np.interp(np.linspace(0,1,60),np.linspace(0,1,len(pr)),[a for a,_ in pr]); r=np.interp(np.linspace(0,1,60),np.linspace(0,1,len(pr)),[b for _,b in pr]); n=128; a=np.arange(n)/n*2*np.pi; k=(np.abs(np.cos(a))**7+np.abs(np.sin(a))**7)**(-1/7.); P=np.stack([(r[:,None]*k*np.cos(a)).ravel(),(r[:,None]*k*np.sin(a)).ravel(),np.repeat(z,n)],1); su=ss(P[:,2],.0002,.0016)
    q=P*np.array([1,1,1.]); P=P+np.stack([fbm(q*150+3,2),fbm(q*150+31,2),fbm(q*160+57,2)],1)*(.00042*su)[:,None]+np.stack([0*z.repeat(n),0*z.repeat(n),-np.abs(fbm(q*95+9,2))*.0006*su],1); F=[(i*n+c,i*n+(c+1)%n,(i+1)*n+(c+1)%n,(i+1)*n+c) for i in range(59) for c in range(n)]
    g=math.radians(giro); ez=np.array([inc[0],-1,inc[1]]); ez/=np.linalg.norm(ez); ex=np.cross([0,0,1.],ez); ex/=np.linalg.norm(ex); ey=np.cross(ez,ex); ex,ey=ex*math.cos(g)+ey*math.sin(g),ey*math.cos(g)-ex*math.sin(g); V=P[:,:1]*ex+P[:,1:2]*ey+P[:,2:]*ez+np.array(p)
    m,nt,b=mat('HierroF',(.05,.044,.040),.42,Metallic=.92,Coat_Weight=.35,Coat_Roughness=.10); L=nt.links.new; at=nd(nt,'Attribute',attribute_name='loc').outputs['Vector']
    def noi(s_,d=5): x=nd(nt,'TexNoise',Scale=s_,Detail=d,Roughness=.6); L(at,x.inputs['Vector']); return x.outputs[0]
    ox=ramp(nt,noi(230),.50,.68); c=mezcla(nt,ox,(.050,.044,.040),(.150,.050,.020)); sg=nd(nt,'Attribute',attribute_name='pie').outputs['Fac']; sa=ramp(nt,math_(nt,'ADD',sg,math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',noi(420,3),.5),.9)),.42,.58); c=mezcla(nt,sa,c,(.060,.0028,.0022)); L(c,b.inputs['Base Color']); L(math_(nt,'SUBTRACT',math_(nt,'SUBTRACT',.92,math_(nt,'MULTIPLY',ox,.75)),sa),b.inputs['Metallic']); L(math_(nt,'SUBTRACT',math_(nt,'ADD',.33,math_(nt,'MULTIPLY',ox,.35)),math_(nt,'MULTIPLY',sa,.22)),b.inputs['Roughness'])
    v=nd(nt,'TexVoronoi',Scale=260,feature='SMOOTH_F1'); L(at,v.inputs['Vector']); bp=nd(nt,'Bump',Strength=.55,Distance=.0004); L(math_(nt,'ADD',v.outputs[0],math_(nt,'MULTIPLY',noi(1100,3),.35)),bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return obj('ClavoF',V,F,m,0,dict(loc=P,pie=1-ss(P[:,2],.0008,.0036)))
def madera_mano(j,FIN,mundo): # la sangre sigue por el madero, se corre un poco por la veta y cuelga del canto
    o=bpy.data.objects['Travesano']; P=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',P); P=P.reshape(-1,3); xc=float(j.pal['R'][0]); ce=P[np.abs(P[:,0]-xc)<.12]; zb,zt=float(ce[:,2].min()),float(ce[:,2].max()); yf=float(np.percentile(ce[:,1],3)); CAM=np.array(j.pal['R'])+np.array([-.175,-.615,-.10]); M=Mapa(xc*1000-170,xc*1000+170,zb*1000-6,zt*1000+6,.15); t_=M.cero(); ti=M.cero(); g=np.random.default_rng(9); GO=[]; USO=[]
    for p,w0 in FIN:
        W3=mundo(p); k=int(np.argmin(np.where(np.isfinite(W3[:,2]),W3[:,2],9.))); f_=(yf-CAM[1])/(W3[k,1]-CAM[1]); x0,z0=(CAM[0]+(W3[k,0]-CAM[0])*f_)*1000,(CAM[2]+(W3[k,2]-CAM[2])*f_)*1000+9; L=z0-zb*1000+3; n=int(L/.3)
        if n<20: continue
        an=0; q=[np.array([x0,z0])]; fin=x0
        for a in USO:
            if abs(fin-a)<7.: fin=a+(7.5 if fin>=a else -7.5)
        USO.append(fin); ab=(fin-x0)/L*1.05
        for i in range(n): an=an*.965+g.normal()*.055; q.append(q[-1]+np.array([math.sin(an)+ab*min(1.,i/40)*(1.25 if i<n*.8 else .4),-math.cos(an)])*.3)
        q=np.array(q); r=M.cerca(q,w0*4+8)
        if r is None: continue
        v,d,t=r; w=w0*(1.05+.22*np.sin(t*L*.17+x0)+.12*np.sin(t*L*.5))*(1-.18*t); t_[v]=np.maximum(t_[v],.42*np.sqrt(np.clip(1-(d/w)**2,0,1))); ti[v]=np.maximum(ti[v],np.exp(-(d/(w*1.25))**2)); GO.append((float(q[-1][0])/1000,w0))
    ve=cv2.GaussianBlur(ti,(0,0),sigmaX=30,sigmaY=.8)*5.; b_=cv2.resize(np.random.default_rng(3).normal(size=(M.H//3,24)).astype(np.float32),(M.W,M.H),interpolation=cv2.INTER_CUBIC); ti=np.clip(np.maximum(ti*.75,ve*sm_(b_,-.1,1.4)),0,.9); t_=cv2.GaussianBlur(t_,(0,0),1.)
    m=o.data.materials[0].copy(); m.name='MaderaMano'; o.data.materials[0]=m; nt=m.node_tree; L=nt.links.new; b=nt.nodes['Principled BSDF']; ge=nt.nodes.new('ShaderNodeNewGeometry'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); L(ge.outputs['Position'],sx.inputs[0]); u0,u1,v0,v1=[x/1000 for x in M.e]; X=math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',sx.outputs[0],u0),1/(u1-u0)); Y=math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',sx.outputs[2],v0),1/(v1-v0)); t,s,_=lee_img(nt,imagen('MaderaS',M,t_,ti,ti*0),X,Y); sn=nt.nodes.new('ShaderNodeSeparateXYZ'); L(ge.outputs['Normal'],sn.inputs[0]); fr=ramp(nt,math_(nt,'MULTIPLY',sn.outputs[1],-1.),.05,.45); co=math_(nt,'MULTIPLY',ramp(nt,t,.015,.08),fr)
    c=b.inputs['Base Color'].links[0].from_socket; c=mezcla(nt,math_(nt,'MULTIPLY',math_(nt,'MULTIPLY',s,fr),.88),c,(.070,.0045,.0035)); c=mezcla(nt,co,c,mezcla(nt,ramp(nt,t,.04,.40),(.215,.0085,.006),(.135,.0048,.0036))); L(c,b.inputs['Base Color']); L(math_(nt,'SUBTRACT',.5,math_(nt,'MULTIPLY',co,.42)),b.inputs['Specular IOR Level']); r0=b.inputs['Roughness'].links[0].from_socket; L(math_(nt,'ADD',math_(nt,'MULTIPLY',r0,math_(nt,'SUBTRACT',1.,co)),math_(nt,'MULTIPLY',co,.30)),b.inputs['Roughness']); L(math_(nt,'SUBTRACT',.5,math_(nt,'MULTIPLY',co,.5)),b.inputs['Coat Weight']); n0=b.inputs['Normal'].links[0].from_socket; B2=nd(nt,'Bump',Strength=1.,Distance=.001); L(t,B2.inputs['Height']); B3=nd(nt,'Bump',Strength=.35,Distance=.001); L(t,B3.inputs['Height']); L(n0,B3.inputs['Normal']); L(mezN(nt,math_(nt,'MULTIPLY',co,.7),B3.outputs[0],B2.outputs[0]),b.inputs['Normal']); return GO,zb
def gotas(GO,zb,y): # gotas a punto de caer en el canto de abajo; la mayor engorda y cae
    m,nt,b=mat('GotaM',(.040,.0008,.0010),.10,Coat_Weight=.6,Coat_Roughness=.05,IOR=1.36); u=np.linspace(0,1,18); n=28; a=np.arange(n)/n*2*np.pi; O=[]
    def una(x,R):
        r=R*np.sin(np.pi*(1-u)**.60)**.80; z=-R*2.9*u; V=np.stack([(r[:,None]*np.cos(a)).ravel(),(r[:,None]*np.sin(a)).ravel(),np.repeat(z,n)],1); o=obj('GotaM',V,[(k*n+c,k*n+(c+1)%n,(k+1)*n+(c+1)%n,(k+1)*n+c) for k in range(17) for c in range(n)],m,1); o.location=(x,y,zb+.0016); return o
    for i,(x,w) in enumerate(GO): O.append(una(x,(.0011+.00085*w)*(.62,.95,.74,.55,.86)[i%5]))
    i=int(np.argmax([w for _,w in GO])); x,w=GO[i]; g=O[i]; R=.0013+.00095*w; bpy.data.objects.remove(g); g=una(x,R); q=una(x,R*.5); z0=zb+.0016
    def cae(f):
        k=min(1.,f/19.); d=(f-19.3)/24
        if d<=0: g.location.z=z0; g.scale=(.70+.30*k,.70+.30*k,.66+.50*k**3); q.hide_render=True
        else: g.location.z=z0-.0015-1.55*d*d; g.scale=(.86,.86,1.05); q.hide_render=False; e=min(1.,d*3); q.scale=(.8+.2*e,.8+.2*e,.7+.3*e); g.hide_render=d>.7
        for o in(g,q): o.hide_viewport=False
    return cae
def pon(j):
    M,D,FIN,E,W=palma(j); q,pa=piel_mano(j,M,D,E,W); me=j.o.data; P=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); k=np.flatnonzero(pa>.35)
    from scipy.spatial import cKDTree
    K=cKDTree(q[k][:,:2]); mu=lambda p:(lambda d,i:np.where((d<6.)[:,None],P[k][i],np.inf))(*K.query(p)); GO,zb=madera_mano(j,FIN,mu); pr=np.array(j.pal['R'])
    v=min((o for o in bpy.data.objects if o.name.split('.')[0]=='Clavo'),key=lambda o:np.linalg.norm(np.mean([list(x.co) for x in o.data.vertices],0)-pr)); bpy.data.objects.remove(v); h=j.bvh.ray_cast(Vector(pr+np.array([0,-.2,0])),Vector((0,1,0)))[0]; clavo_forjado(np.array(h)+np.array([0,-.0008,0])); T=bpy.data.objects['Travesano']; Q=np.empty(len(T.data.vertices)*3,np.float32); T.data.vertices.foreach_get('co',Q); Q=Q.reshape(-1,3); c=Q[(np.abs(Q[:,0]-pr[0])<.12)&(Q[:,2]<zb+.02)]; j.cae=gotas(GO,zb,float(c[:,1].min())+.012); j.punto=Vector(h); return j
if __name__=='__main__': # vista rápida de los mapas
    import sys; j=type('x',(),{})(); from cuerpo import Cuerpo; j.c=Cuerpo(FORMA); j.c.pose(pose_cruz(),raiz=(0,0,Z0)); M,D,FIN,E,W=palma(j); gx=cv2.Sobel(D['h'],5,1,0)/.96; gy=cv2.Sobel(D['h'],5,0,1)/.96; so=np.clip(.62-gx*.9-gy*.9,0,1)[...,None]; c=np.array([.215,.30,.56])*so; mz=lambda c,f,k,co:c*(1-(f*k)[...,None])+np.array(co)*(f*k)[...,None]; c=mz(c,D['cr'],.7,(.038,.06,.17)); c=mz(c,D['su'],.5,(.033,.05,.085)); c=mz(c,D['ve'],.34,(.2,.19,.24)); c=mz(c,D['ar'],.75,(.02,.03,.26)); c=mz(c,D['ti'],.8,(.02,.03,.27)); c=mz(c,sm_(D['t'],.015,.075),1.,(.004,.006,.12)); cv2.imwrite(sys.argv[1],(np.clip(c,0,1)**(1/2.2)*255).astype(np.uint8))
