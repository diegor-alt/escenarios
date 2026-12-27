# el Resucitado montado en la escena: cuerpo con gesto, túnica con brisa, melena suelta, ojos con iris y llagas cicatrizadas
from huerto import *; import resu,corona2; from cabello import *; from resu import manos,pose,gesto
from cabezas_pelo import mate
SERENO={E_+'eyebrows-left-inner-up':.12,E_+'eyebrows-right-inner-up':.12,E_+'eyebrows-left-down':.0,E_+'eyebrows-right-down':.0,E_+'mouth-open':0.,E_+'mouth-corner-puller':.28,E_+'eye-left-slit':.10,E_+'eye-right-slit':.10}
def ojo_vivo(): # iris y pupila mirando a cámara
    for o in [o for o in bpy.data.objects if o.name.split('.')[0]=='Ojo']:
        m,nt,b=mat('Iris',(.60,.54,.48),.10,Coat_Weight=.6); L=nt.links.new; me=o.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix); c=V[np.unique(ix)].mean(0); at=nd(nt,'Attribute',attribute_name='rr').outputs['Fac']; q=me.attributes.new('rr','FLOAT','POINT'); d=V-c; d/=np.linalg.norm(d,axis=1)[:,None]; g=np.array([-.02,-1.,.02]); g/=np.linalg.norm(g); q.data.foreach_set('value',np.degrees(np.arccos(np.clip(d@g,-1,1))).astype(np.float32)/90)
        c_=mezcla(nt,ramp(nt,at,.10,.29),(.050,.021,.008),(.012,.005,.003)); c_=mezcla(nt,ramp(nt,at,.315,.360),c_,(.55,.48,.43)); c_=mezcla(nt,ramp(nt,at,.115,.135),(.002,.002,.002),c_); L(c_,b.inputs['Base Color']); me.materials.clear(); me.materials.append(m)
def lino_vivo(nm='Lino blanco',col=(.80,.755,.68),tr=.30): # lino blanco: deja pasar el sol por detrás
    m,nt,b=mat(nm,col,.86,Sheen_Weight=.25,Specular_IOR_Level=.2); L=nt.links.new; at=nd(nt,'Attribute',attribute_name='rest').outputs['Vector']; no=lambda s,d=6,e=(1,1,1):(lambda n,mp:(L(at,mp.inputs[0]),L(mp.outputs[0],n.inputs['Vector']),n.outputs[0])[2])(nd(nt,'TexNoise',Scale=s,Detail=d,Roughness=.62),(lambda q:(setattr(q.inputs['Scale'],'default_value',e),q)[1])(nd(nt,'Mapping')))
    hi=math_(nt,'MAXIMUM',no(1,3,(420,420,26)),no(1,3,(26,26,420))); c=mezcla(nt,ramp(nt,hi,.48,.74,0,.34),col,tuple(x*.70 for x in col)); c=mezcla(nt,ramp(nt,no(5),.40,.68,0,.28),c,tuple(x*y for x,y in zip(col,(.86,.80,.70)))); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); L(at,sx.inputs[0]); c=mezcla(nt,ramp(nt,math_(nt,'ADD',sx.outputs[2],math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',no(12),.5),.16)),.15,.33,.42,0),c,(.52,.42,.30)); L(c,b.inputs['Base Color'])
    h=math_(nt,'ADD',math_(nt,'MULTIPLY',hi,.8),math_(nt,'ADD',math_(nt,'MULTIPLY',no(30,5,(1,1,.55)),2.6),no(240,3))); bp=nd(nt,'Bump',Strength=.55,Distance=.0019); L(h,bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); t=nt.nodes.new('ShaderNodeBsdfTranslucent'); L(mezcla(nt,.35,c,(1.,.80,.55)),t.inputs[0]); L(bp.outputs[0],t.inputs['Normal']); x=nt.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=tr; L(b.outputs[0],x.inputs[1]); L(t.outputs[0],x.inputs[2]); L(x.outputs[0],nt.nodes['Material Output'].inputs[0]); return m
def seca(m): # piel seca y limpia: sin barro ni brillo de porcelana, sobre todo en los pies
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; sx=nt.nodes.new('ShaderNodeSeparateXYZ'); L(nd(nt,'Attribute',attribute_name='rest').outputs['Vector'],sx.inputs[0]); k=ramp(nt,sx.outputs[2],.22,.55); r=b.inputs['Roughness'].links[0].from_socket
    L(math_(nt,'ADD',r,math_(nt,'SUBTRACT',.30,math_(nt,'MULTIPLY',k,.21))),b.inputs['Roughness']); L(math_(nt,'ADD',.10,math_(nt,'MULTIPLY',k,.30)),b.inputs['Specular IOR Level']); L(math_(nt,'MULTIPLY',k,.045),b.inputs['Coat Weight'])
def vivo(xy=(0,4.),npz=None,pelo_=True,giro=0.):
    Q=np.load(npz or A0+'resu.npz'); TT=Q['t']; NN=len(TT); c0=Cuerpo(FORMA); resu._T.clear(); pose(0,c0); antes=set(bpy.data.objects); j=Jesus(manos(c0,pose(1),1),ojos=False,forma=SERENO,semilla=3)
    if pelo_: melena_suelta(j); j.barba(5200); luce(bpy.data.objects['Barba'].data.materials[0],k=.18); mechones(bpy.data.objects['Barba'],4,1.7,(.020,.009,.0045),(.105,.050,.024))
    else: j.melena(300,2); j.barba(200)
    H=j.c.H; T=[]
    for s in 'LR': # llagas
        q=H[f'wrist.{s}']*.42+H[f'finger3-1.{s}']*.58; h=j.bvh.ray_cast(Vector(q+np.array([0,-.2,0])),Vector((0,1,0)))[0]
        if h: T+=[(np.array([h]),np.array([.0062])),(np.array(h)[None]+j.rg.normal(size=(5,3))*.0028,np.full(5,.0034))]
        q=H[f'foot.{s}']*.26+H[f'toe3-1.{s}']*.74; h=j.bvh.ray_cast(Vector(q+np.array([0,0,.2])),Vector((0,0,-1)))[0]
        if h: T+=[(np.array([h]),np.array([.0068]))]
    W=j.c.W; ix={b:i for i,b in enumerate(j.c.orden)}; ma=W[:,[i for b,i in ix.items() if any(k in b for k in('wrist','finger','metacarpal'))]].sum(1); an=W[:,[i for b,i in ix.items() if 'lowerarm02' in b]].sum(1); V=j.c.V; ve=(ma>.05)|(an>.35)|(V[:,2]>1.24)&(np.abs(V[:,0])<.16)|(V[:,2]<.62); j.caras=[f for f in j.caras if ve[list(f)].any()] # solo la piel que se puede ver
    o=j.cuerpo(T,2,mojada=.10); seca(o.data.materials[0]); ojo_vivo(); R0=j.c.R['head'].copy(); h0=j.c.H['head'].copy(); base=obj('Base',j.v,j.caras); q=base.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2; base.hide_render=True; e=bpy.data.objects.new('Cab',None); bpy.context.collection.objects.link(e)
    for ob in bpy.data.objects:
        if ob.name.split('.')[0] in('Melena','Barba','Ojo') and ob not in antes: ob.parent=e
    fi=resu.Fino(Q['f'],TT.shape[1]); re=fi(Q['r']); tu=obj('Tunica',fi(TT[0]),fi.F,lino_vivo(),0,dict(rest=re)); E=bpy.data.objects.new('Vivo',None); bpy.context.collection.objects.link(E); z=float(np.max(fuera(xy[0]+np.array([-.14,-.13,.13,.14,0]),xy[1]+np.array([-.10,.02,.02,-.10,-.05]))))-float(Q['z0'])-.003
    for ob in set(bpy.data.objects)-antes-{E}:
        if ob.parent is None: ob.parent=E
    E.location=(xy[0],xy[1],z); E.rotation_euler.z=math.radians(giro); mate(); dg=bpy.context.evaluated_depsgraph_get
    if pelo_: # brisa en el pelo: más en las puntas y menos donde choca con el cuello
        Hp=j.H.astype(np.float32); K=Hp.shape[1]; t=np.linspace(0,1,K)**1.7; r=Hp[:,0]-h0; lado=np.where(r[:,0]>-.01,1.,.34); g=np.random.default_rng(6); fa=(Hp[:,0]@np.array([23.,17.,29.])+g.normal(size=len(Hp))*.5); am=(.75+.5*g.random(len(Hp)))*lado
    def anima(f):
        u=gesto(f); v=j.c.pose(manos(j.c,pose(u),u)); base.data.vertices.foreach_set('co',v.astype(np.float32).ravel()); base.data.update(); ev=base.evaluated_get(dg()).data; a_=np.empty(len(ev.vertices)*3,np.float32); ev.vertices.foreach_get('co',a_); o.data.vertices.foreach_set('co',a_); o.data.update()
        M=j.c.R['head']@R0.T; e.matrix_local=Matrix.Translation(Vector(j.c.H['head']))@Matrix(M.tolist()).to_4x4()@Matrix.Translation(-Vector(h0)); tu.data.vertices.foreach_set('co',fi(TT[min(f,NN-1)]).ravel()); tu.data.update()
        if pelo_:
            tt=f/24; w=(.026+.011*math.sin(tt*2.1)+.012*np.sin(tt*3.3+fa*.35)+.006*np.sin(tt*7.1+fa))*am; D=np.zeros_like(Hp); D[...,0]=w[:,None]*t; D[...,1]=-.30*w[:,None]*t; D[...,2]=.22*np.abs(w)[:,None]*t; j.pel.data.points.foreach_set('position',(Hp+D).ravel()); j.pel.data.update_tag()
    def zonas(f): # cara con melena y manos, para la pasada de detalle
        import retoque; bpy.context.view_layer.update(); M=e.matrix_world; P=j.H if pelo_ else np.array([h0]); a,b=P.reshape(-1,3).min(0),P.reshape(-1,3).max(0); Z=[(retoque.caja([M@Vector((x,y,z)) for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])],2),3,4)]
        for s_ in 'LR': q=np.array([j.c.H[f'wrist.{s_}'],*[j.c.H[f'finger{i}-3.{s_}'] for i in range(1,6)]]); c=q.mean(0); r=np.abs(q-c).max(0)+.035; Z.append((retoque.caja([E.matrix_world@Vector(c+r*np.array(g)) for g in((-1,0,-1),(1,0,-1),(-1,0,1),(1,0,1))],2),3,4))
        return Z
    anima.zonas=zonas; return anima
