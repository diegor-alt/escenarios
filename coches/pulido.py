# materiales y piezas de detalle para la versión pulida
from lib import *
import numpy as np
class G: # atajo para montar nodos
    def __init__(s,m): s.m=m; s.nt=m.node_tree; s.b=next(x for x in s.nt.nodes if x.type=='BSDF_PRINCIPLED')
    def n(s,t,**k):
        x=s.nt.nodes.new('ShaderNode'+t)
        for a,v in k.items(): setattr(x,a,v)
        return x
    def l(s,a,b): s.nt.links.new(a,b)
    def M(s,op,a,b=None,c=None,clamp=False):
        x=s.n('Math',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: s.l(v,x.inputs[i])
        return x.outputs[0]
    def rampa(s,f,e):
        r=s.n('ValToRGB'); q=r.color_ramp.elements; q[0].position,q[0].color=e[0][0],(*e[0][1],1); q[1].position,q[1].color=e[-1][0],(*e[-1][1],1)
        for p,c in e[1:-1]: y=q.new(p); y.color=(*c,1)
        s.l(f,r.inputs[0]); return r.outputs[0]
    def rango(s,f,a,b,c,d):
        r=s.n('MapRange'); 
        for i,v in enumerate((a,b,c,d)): r.inputs[i+1].default_value=v
        s.l(f,r.inputs[0]); return r.outputs[0]
    def ruido(s,co,sc,det=4,rough=.55):
        x=s.n('TexNoise'); x.inputs['Scale'].default_value=sc; x.inputs['Detail'].default_value=det; x.inputs['Roughness'].default_value=rough; s.l(co,x.inputs['Vector']); return x.outputs[0]
    def bump(s,h,st,d,to='Normal',prev=None):
        x=s.n('Bump'); x.inputs['Strength'].default_value=st; x.inputs['Distance'].default_value=d; s.l(h,x.inputs['Height'])
        if prev is not None: s.l(prev,x.inputs['Normal'])
        s.l(x.outputs[0],s.b.inputs[to]); return x.outputs[0]
    def obj(s): return s.n('TexCoord').outputs['Object']
    def plano(s): # proyección por la cara dominante -> (u,v) sin estirones
        tc=s.n('TexCoord'); sp=s.n('SeparateXYZ'); s.l(tc.outputs['Object'],sp.inputs[0]); ge=s.n('SeparateXYZ'); s.l(tc.outputs['Normal'],ge.inputs[0]); X,Y,Z=sp.outputs; a=[s.M('ABSOLUTE',o) for o in ge.outputs]
        fz=s.M('GREATER_THAN',a[2],s.M('MAXIMUM',a[0],a[1])); fx=s.M('MULTIPLY',s.M('SUBTRACT',1,fz),s.M('GREATER_THAN',a[0],a[1])); mix=lambda f,p,q:s.M('ADD',s.M('MULTIPLY',f,p),s.M('MULTIPLY',s.M('SUBTRACT',1,f),q))
        return mix(fx,Y,X),mix(fz,Y,Z)
def nuevo(n,c,r,me=0.,**k):
    m=bpy.data.materials.get(n) or bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); b=nt.nodes.new('ShaderNodeBsdfPrincipled'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(b.outputs[0],o.inputs[0])
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=me
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return G(m)
def pintura(n='Pintura',c0=(.20,.0006,.003),c1=(.42,.003,.006)):
    g=nuevo(n,c0,.30,.82,Coat_Weight=1.,Coat_Roughness=.018,Coat_IOR=1.55); co=g.obj(); lw=g.n('LayerWeight'); lw.inputs[0].default_value=.45; g.l(g.rampa(lw.outputs['Facing'],[(0,c1),(.55,c0),(1,(c0[0]*.35,0,.004))]),g.b.inputs['Base Color'])
    v=g.n('TexVoronoi'); v.inputs['Scale'].default_value=1150; g.l(co,v.inputs['Vector']); g.bump(v.outputs['Color'],.20,.0006); g.bump(g.ruido(co,150,1),.006,.0006,'Coat Normal'); return g.m
def carbono(n='Carbono',s=165.):
    g=nuevo(n,(.02,.02,.022),.32,.35,Coat_Weight=1.,Coat_Roughness=.03,Anisotropic=.6); u,v=g.plano(); U,V=g.M('MULTIPLY',u,s),g.M('MULTIPLY',v,s); i,j=g.M('FLOOR',U),g.M('FLOOR',V); k=g.M('LESS_THAN',g.M('FLOORED_MODULO',g.M('ADD',i,j),4),1.5); fu,fv=g.M('FRACT',U),g.M('FRACT',V)
    ar=lambda f:g.M('SINE',g.M('MULTIPLY',f,math.pi)); alt=g.M('ADD',g.M('MULTIPLY',k,ar(fv)),g.M('MULTIPLY',g.M('SUBTRACT',1,k),ar(fu))); hilo=g.M('ADD',g.M('MULTIPLY',k,g.M('SINE',g.M('MULTIPLY',V,44.))),g.M('MULTIPLY',g.M('SUBTRACT',1,k),g.M('SINE',g.M('MULTIPLY',U,44.))))
    lw=g.n('LayerWeight'); lw.inputs[0].default_value=.5; br=g.M('ADD',g.M('MULTIPLY',k,.040),g.M('ADD',.012,g.M('MULTIPLY',hilo,.004))); cc=g.n('CombineColor'); [g.l(br,cc.inputs[q]) for q in range(3)]; g.l(cc.outputs[0],g.b.inputs['Base Color']); g.bump(g.M('ADD',alt,g.M('MULTIPLY',hilo,.05)),.55,.0008); return g.m
def metal(n,c,r,veta=0,raya=(1,60,60),suc=.35,co=None):
    g=nuevo(n,c,r,1.); o=g.obj(); mp=g.n('Mapping'); mp.inputs['Scale'].default_value=raya; g.l(o,mp.inputs[0]); q=g.ruido(mp.outputs[0],14,6,.7); s=g.ruido(o,9,6,.65); g.l(g.M('ADD',g.rango(s,.3,.7,r*(1-suc),r*(1+suc)),g.M('MULTIPLY',g.M('SUBTRACT',q,.5),.25*veta)),g.b.inputs['Roughness'])
    if veta: g.bump(q,.12*veta,.0006)
    return g.m
def fundido(n='Fundido',c=(.42,.43,.45)): # aluminio de fundición: grano de arena y grasa en los huecos
    g=nuevo(n,c,.5,1.); o=g.obj(); a=g.ruido(o,420,3,.7); s=g.ruido(o,14,5); g.bump(a,.45,.0012); ao=g.n('AmbientOcclusion'); ao.inputs['Distance'].default_value=.03; ao.samples=4; h=g.M('POWER',ao.outputs['AO'],1.7); g.l(g.rampa(h,[(.1,(.03,.026,.022)),(.75,c)]),g.b.inputs['Base Color']); g.l(g.rango(s,.3,.7,.36,.62),g.b.inputs['Roughness']); return g.m
def cuero(n,c,cost=(.9,.85,.8),rombo=0):
    g=nuevo(n,c,.42,0.,Coat_Weight=.12,Coat_Roughness=.35); o=g.obj(); v=g.n('TexVoronoi',feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value=330; g.l(o,v.inputs['Vector']); gr=g.rango(v.outputs[0],0,.12,0,1); p=g.bump(gr,.32,.0009); 
    w=g.ruido(o,5,3); g.l(g.rango(w,.3,.7,.34,.52),g.b.inputs['Roughness'])
    if rombo: # acolchado en rombos con pespunte
        a,b=g.plano(); s=rombo; p1=g.M('MULTIPLY',g.M('ADD',a,b),s); p2=g.M('MULTIPLY',g.M('SUBTRACT',a,b),s); d=lambda x:g.M('ABSOLUTE',g.M('SUBTRACT',g.M('FRACT',x),.5)); d1,d2=d(p1),d(p2); e=g.M('SUBTRACT',.5,g.M('MAXIMUM',d1,d2)); al=g.M('POWER',g.M('MULTIPLY',e,2.,clamp=True),.45); g.bump(al,.9,.010,prev=p)
        pt=lambda x,y:g.M('MULTIPLY',g.M('GREATER_THAN',d(x),.476),g.M('GREATER_THAN',g.M('FRACT',g.M('MULTIPLY',y,9.)),.38)); hi=g.M('MAXIMUM',pt(p1,p2),pt(p2,p1)); mx=g.n('Mix',data_type='RGBA'); g.l(hi,mx.inputs[0]); mx.inputs[6].default_value=(*c,1); mx.inputs[7].default_value=(*cost,1); g.l(mx.outputs[2],g.b.inputs['Base Color'])
    return g.m
def ante(n,c):
    g=nuevo(n,c,.95,0.,Sheen_Weight=.30,Sheen_Roughness=.35,Specular_IOR_Level=.25); o=g.obj(); g.bump(g.ruido(o,900,4,.8),.5,.0008); w=g.ruido(o,11,4); g.l(g.rampa(w,[(.3,tuple(x*.7 for x in c)),(.7,tuple(x*1.5 for x in c))]),g.b.inputs['Base Color']); return g.m
def plastico(n='Plastico',c=(.018,.018,.02),r=.48):
    g=nuevo(n,c,r); o=g.obj(); g.bump(g.ruido(o,520,2),.22,.0007); g.l(g.rango(g.ruido(o,7,4),.3,.7,r*.8,r*1.2),g.b.inputs['Roughness']); return g.m
def titanio(n='Escape',eje=1,largo=1.): # azules y dorados del calor a lo largo del tubo
    g=nuevo(n,(.6,.5,.4),.20,1.,Anisotropic=.5); o=g.obj(); sp=g.n('SeparateXYZ'); g.l(o,sp.inputs[0]); t=g.M('ADD',g.M('MULTIPLY',sp.outputs[eje],1/largo),g.M('MULTIPLY',g.M('SUBTRACT',g.ruido(o,6,4),.5),.35)); g.l(g.rampa(g.M('FRACT',t),[(0,(.62,.58,.54)),(.22,(.85,.55,.22)),(.36,(.55,.13,.32)),(.50,(.10,.13,.62)),(.64,(.12,.42,.70)),(.82,(.60,.62,.62)),(1,(.62,.58,.54))]),g.b.inputs['Base Color']); g.l(g.rango(g.ruido(o,30,5),.3,.7,.12,.30),g.b.inputs['Roughness']); return g.m
