# material de lino basto mojado y soga trenzada
from calvario import *
def lino2(nm,col=(.43,.37,.28),rh=None,sangre=None): # dibujo pegado a la tela (atributo 'rest', en metros)
    m,nt,b=mat(nm,col,.8,Sheen_Weight=.12); L=nt.links.new; at=nd(nt,'Attribute',attribute_name='rest').outputs['Vector']; no=lambda s,d=6,esc=(1,1,1):(lambda n,mp:(L(at,mp.inputs[0]),L(mp.outputs[0],n.inputs['Vector']),n.outputs[0])[2])(nd(nt,'TexNoise',Scale=s,Detail=d,Roughness=.62),(lambda q:(setattr(q.inputs['Scale'],'default_value',esc),q)[1])(nd(nt,'Mapping')))
    a=no(7); hi=math_(nt,'MAXIMUM',no(1,2,(900,60,1)),no(1,2,(60,900,1))); c=mezcla(nt,ramp(nt,hi,.45,.75,0,.45),col,tuple(x*.55 for x in col)); c=mezcla(nt,ramp(nt,a,.42,.66,0,.75),c,tuple(x*y for x,y in zip(col,(.42,.38,.33)))); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); L(at,sx.inputs[0])
    bo=math_(nt,'ADD',sx.outputs[1],math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',no(18,4),.5),.10)); c=mezcla(nt,ramp(nt,bo,.12,.27,0,.62),c,(.085,.060,.042)) # bajo sucio
    s=nd(nt,'Attribute',attribute_name='sangre').outputs['Fac']; sg=ramp(nt,math_(nt,'ADD',s,math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',no(45,5),.5),.6)),.34,.62,0,.9); c=mezcla(nt,sg,c,(.085,.005,.004)); L(c,b.inputs['Base Color']); L(math_(nt,'SUBTRACT',ramp(nt,a,.38,.64,.80,.42),math_(nt,'MULTIPLY',sg,.15)),b.inputs['Roughness'])
    ar=no(1,5,(26,70,1)); h=math_(nt,'ADD',math_(nt,'MULTIPLY',hi,.5),math_(nt,'ADD',math_(nt,'MULTIPLY',ar,3.2),no(210,3))); bp=nd(nt,'Bump',Strength=.55,Distance=.0016); L(h,bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    hf=math_(nt,'ADD',sx.outputs[1],0.); return m
def soga_mat():
    m,nt,b=mat('Soga',(.21,.145,.085),.8); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; n=nd(nt,'TexNoise',Scale=420,Detail=5,Roughness=.7); L(R,n.inputs['Vector']); n2=nd(nt,'TexNoise',Scale=30,Detail=4); L(R,n2.inputs['Vector']); c=mezcla(nt,ramp(nt,n.outputs[0],.38,.66),(.075,.048,.028),(.30,.215,.13)); c=mezcla(nt,ramp(nt,n2.outputs[0],.5,.68,0,.7),c,(.06,.028,.018)); L(c,b.inputs['Base Color']); bp=nd(nt,'Bump',Strength=.7,Distance=.0012); L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def soga(P,m,cerrada,r=.0032,R=.0036,paso=.030): # tres cabos retorcidos
    P=np.asarray(P); d=np.linalg.norm(np.diff(np.concatenate([P,P[:1]]) if cerrada else P,axis=0),axis=1); L=np.r_[0,np.cumsum(d)]; Q=np.concatenate([P,P[:1]]) if cerrada else P; n=int(L[-1]/.0035); s=np.linspace(0,L[-1],n,endpoint=not cerrada); C=np.stack([np.interp(s,L,Q[:,k]) for k in range(3)],1); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; up=np.where(np.abs(T[:,2:])>.8,[[1.,0,0]],[[0,0,1.]]); A=np.cross(T,up); A/=np.linalg.norm(A,axis=1)[:,None]; B=np.cross(T,A); vu=round(L[-1]/paso) if cerrada else L[-1]/paso
    cu=bpy.data.curves.new('Soga','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=2; cu.materials.append(m)
    for k in range(3):
        a=s/L[-1]*vu*2*np.pi+k*2.0944; D=C+R*(np.cos(a)[:,None]*A+np.sin(a)[:,None]*B); sp=cu.splines.new('POLY'); sp.points.add(len(D)-1); sp.points.foreach_set('co',np.concatenate([D,np.ones((len(D),1))],1).astype(np.float32).ravel()); sp.use_cyclic_u=cerrada
    o=bpy.data.objects.new('Soga',cu); bpy.context.collection.objects.link(o); return o
def pano2(raiz=(0,0,0),nm='Lino',col=(.43,.37,.28),herida=None,sub=1,Q=None):
    Q=np.load(A0+'pano2.npz') if Q is None else Q; V=Q['v']+np.array(raiz); F=[tuple(f) for f in Q['f'].tolist()]; sg=mancha(V,herida) if herida else np.zeros(len(V)); o=obj('Pano',V,F,lino2(nm,col),0,dict(rest=Q['rest'],sangre=sg)); so=o.modifiers.new('g','SOLIDIFY'); so.thickness=.0016
    if sub: q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=sub
    ms=soga_mat(); 
    for k in Q.files:
        if k[0]=='c' and k[1].isdigit(): soga(Q[k]+np.array(raiz),ms,k.endswith('_c'))
    return o
