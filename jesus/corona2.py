# primeros planos mejorados: melena mojada con ondas y puntas desiguales, cuero cabelludo mate y sangre que nace dentro del pelo
import escenas; from escenas import *
_c0=escenas._corona
def ss_(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def ondea(s,g,amp=.0042):
    K=g.shape[1]; t=np.linspace(0,1,K); p=g[:,0]; r_=s.rg; d=g[:,-1]-g[:,0]; d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; a=np.cross(d,[0,1.,0]); a/=np.linalg.norm(a,axis=1)[:,None]+1e-9; b=np.cross(d,a); L=np.linalg.norm(np.diff(g,axis=1),axis=2).sum(1)
    w=np.random.default_rng(7).normal(size=(5,3))*55; f=sum(np.sin(p@w[i]+i*1.7) for i in range(5))*1.1+r_.normal(size=len(g))*.35; la=.070+.020*np.sin(p@w[0]*.6); am=ss_(t,.18,.60)*amp*(.6+.8*r_.random(len(g)))[:,None]; ph=2*np.pi*(L/la)[:,None]*t+f[:,None]
    return g+(am*np.sin(ph))[...,None]*a[:,None]+(am*.8*np.cos(ph))[...,None]*b[:,None]
def puntas(s,H,q=.30):
    M,K,_=H.shape; t=np.linspace(0,1,K); fr=1-q*s.rg.random(M)**1.5; x=t[None]*fr[:,None]*(K-1); i0=np.minimum(x.astype(int),K-2); u=(x-i0)[...,None]; ix=np.arange(M)[:,None]; return H[ix,i0]*(1-u)+H[ix,i0+1]*u
APARTA=False
def aparta(s,g): # pelo mojado echado hacia atrás: deja ver la cara (solo a la altura del rostro)
    if not APARTA: return g
    e=np.mean([s.v[list(s.c.jv['joint-l-eye'])].mean(0),s.v[list(s.c.jv['joint-r-eye'])].mean(0)],0); q=(g-e)@s.Rh; z=q[...,2]; w=ss_(z,-.19,-.135)*(1-ss_(z,.034,.060)); li=.056+.016*ss_(-z,.0,.09)+.010*np.sin(g[:,:1,0]*900); y2=np.maximum(q[...,1],li); q[...,1]=q[...,1]*(1-w)+y2*w; mv=(w>.02)&(np.abs(y2-(g-e)@s.Rh[:,1])>.002); o=q@s.Rh.T+e
    for i,k in zip(*np.nonzero(mv)):
        r,no,_,d=s.bvh.find_nearest(Vector(o[i,k])); v=Vector(o[i,k])-r
        if r is not None and v.dot(no)<.0065: o[i,k]=r+no*.0065
    t=np.linspace(0,1,g.shape[1]); c=o.copy()
    for _ in range(3): c[:,1:-1]=c[:,1:-1]*.5+(c[:,:-2]+c[:,2:])*.25
    return c
def melena2(s,guias,hijos,**k): # misma base que la original (mismos números al azar para corona y sangre) y encima, lo nuevo
    _m(s,guias,hijos,**k); bpy.data.objects.remove(s.pel); viejo=s.rg; s.rg=np.random.default_rng(99); ez,ey=s.ojo[2],s.ojo[1]
    H=[puntas(s,s.hijos(aparta(s,ondea(s,s.g)),hijos,.0036,.09,.0016))]
    fn=lambda R:s.cuero(R)&(R[:,1]-ey<.115)&(R[:,2]-ez>.040); n=1500; p,no,r=s.raices(fn,n); lado=np.sign(r[:,0]+s.rg.normal(size=n)*.006); d=np.stack([lado*1.,.40+.35*s.rg.random(n),0*lado],1)@s.Rh.T; d=d-no*(d*no).sum(1)[:,None]+no*.07; g=s.crece(p,no,d,.31*(.70+.40*s.rg.random(n)),30,grav=.30,sep=.0036); H.append(puntas(s,s.hijos(aparta(s,ondea(s,g)),22,.0034,.09,.0015)))
    s.pel=pelo('Melena',np.concatenate(H),.000052); m=s.pel.data.materials[0].node_tree.nodes['Pelo'].inputs; m['Roughness'].default_value=.26; s.rg=viejo; return s.pel
_m=Jesus.melena
def reguero2(s,p,largo,ancho=.0035,**k):
    Q,w=_r(s,p,largo,ancho,**k)
    if abs(ancho-.0030)<1e-9 and len(Q): # los cuatro regueros gruesos: nacen finos, entre el pelo
        u=np.arange(len(w)); w=w*(.30+.70*ss_(u,2,26))*(.86+.18*np.sin(u*.31+largo*90))
    return Q,w
_r=Jesus.reguero
def _corona2():
    Jesus.melena=melena2; Jesus.reguero=reguero2
    try: j=_c0()
    finally: Jesus.melena=_m; Jesus.reguero=_r
    for m in bpy.data.materials: # cuero cabelludo mate: el brillo de mojado se queda en la piel
        if not m.name.startswith('Piel') or not m.node_tree: continue
        nt=m.node_tree; L=nt.links.new; b=nt.nodes['Principled BSDF']; ve=nd(nt,'Attribute',attribute_name='vello').outputs['Fac']; no=math_(nt,'SUBTRACT',1.,ramp(nt,ve,.05,.75)); c0=b.inputs['Coat Weight'].default_value; L(math_(nt,'MULTIPLY',no,c0),b.inputs['Coat Weight']); L(math_(nt,'MULTIPLY',no,.5),b.inputs['Specular IOR Level'])
    return j
escenas._corona=_corona2
