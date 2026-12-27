# la gota y el motor, versión pulida: misma física, en la nave de luz, con metales, tornillería y letras de verdad
from gota import *
import gota as g0, estreno as ES_, pulido as pu, taller as ta, detalle as de
import numpy as np
FPS=g0.FPS; END=g0.END; N=g0.N; ARBOL=False; MUESTRAS=8 # medido: misma calidad, 30 % más rápido
def esc(m,k=.1): # los materiales están pensados en metros; aquí 1 unidad = 10 cm
    m=getattr(m,'m',m)
    for x in m.node_tree.nodes:
        if x.type in('TEX_NOISE','TEX_VORONOI') and not any(l.from_node.type=='MAPPING' for l in x.inputs['Vector'].links): x.inputs['Scale'].default_value*=k
        if x.type=='MAPPING': x.inputs['Scale'].default_value=[v*k for v in x.inputs['Scale'].default_value]
        if x.type=='BUMP': x.inputs['Distance'].default_value/=k
        if x.type=='AMBIENT_OCCLUSION': x.inputs['Distance'].default_value/=k
    return m
def cuentavueltas(): # el suelo es un cuentavueltas gigante de luz; la aguja tiembla en el 9
    M=bpy.data.materials; A0=math.radians(-38); w=emis('Esfera',(.78,.89,1.),7.); r=emis('Esfera roja',(1.,.040,.018),9.); 
    for m in(w,r): m.cycles.emission_sampling='NONE'
    z=-3.385; an=lambda n:math.radians(225-27*n)+A0; P=lambda R,a:Vector((R*math.cos(a),R*math.sin(a),z)); L=[];Lr=[]
    def barra(R0_,R1,a,g,m,Q): d=Vector((math.cos(a),math.sin(a),0)); q=Vector((-math.sin(a),math.cos(a),0)); Q.append(ta.malla('b',[d*R0_+q*g+Vector((0,0,z)),d*R1+q*g+Vector((0,0,z)),d*R1-q*g+Vector((0,0,z)),d*R0_-q*g+Vector((0,0,z))],[(3,2,1,0)],m,False))
    def arco(R0_,R1,a0,a1,m,Q,n=160): v=[]; [v.extend([P(R0_,a0+(a1-a0)*i/n),P(R1,a0+(a1-a0)*i/n)]) for i in range(n+1)]; Q.append(ta.malla('a',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],m,False))
    for i in range(51):
        n=i/5; g=i%5==0; m,Q=(r,Lr) if n>=8.99 else (w,L); barra(5.35 if g else 5.72,6.05,an(n),.045 if g else .018,m,Q)
    arco(6.16,6.21,an(0),an(8.94),w,L); arco(6.10,6.27,an(9),an(10),r,Lr,30); arco(7.9,7.925,0,2*math.pi,w,L,240)
    up=Vector((-math.sin(A0),math.cos(A0),0)); de_=Vector((math.cos(A0),math.sin(A0),0))
    for n in range(11): m,Q=(r,Lr) if n>=9 else (w,L); Q.append(de.rotulo('n',str(n),'SairaCondensed-800',.62,m,P(4.72,an(n)),de_,up,.004))
    L.append(de.rotulo('rp','x1000 r/min','BarlowCondensed-600',.30,w,-up*4.55+Vector((0,0,z)),de_,up,.004,1.1)); L.append(de.rotulo('op','OPUS 5.6','Michroma',.30,w,-up*5.35+Vector((0,0,z)),de_,up,.004,1.1))
    ta.junta('Esfera',L); ta.junta('Esfera roja',Lr); a=ta.malla('Aguja',[(1.2,-.075,0),(5.62,-.014,0),(5.62,.014,0),(1.2,.075,0)],[(0,1,2,3)],r,False); a.location=(0,0,z+.03); rn=random.Random(4)
    for f in range(0,N+2): a.rotation_euler=(0,0,an(9)+math.radians(rn.gauss(0,.55)+.7*math.sin(f*.9))); a.keyframe_insert('rotation_euler',index=2,frame=f)
def camara(): # 1) la gota llena la pantalla con la nave dentro  2) vértigo: el motor, un metro más abajo  3) caída  4) impacto
    from scipy.interpolate import PchipInterpolator as PI
    O=bpy.data.objects; c=bpy.context.scene.camera; c.animation_data_clear(); c.data.animation_data_clear(); bk=[O['gotaL'],O['gotaR']]
    for l in bk: l.animation_data_clear(); l.data.animation_data_clear()
    K=[(0,-7,7,.262,36,3.2),(1.9,-13,12,.30,34,3.4),(3.5,-34,77,.40,20,7),(9.4,-42,70,.47,19,8),(12.9,-17,33,1.10,26,12),(TI,-6,23,1.85,30,14),(END,11,27,2.05,31,14.5)]; T_=[k[0] for k in K]; F=[PI(T_,[k[i] for k in K]) for i in range(1,6)]; X0=XC[HIT]; pq=None
    for fr in range(N+2):
        t=min(fr/FPS,END); an,e,d,le,fs=(float(f(t)) for f in F); an,e=math.radians(an),math.radians(e); z=zdrop(fr/FPS); zc=pin(th(fr/FPS))+.32; tz=z if t<TI else zc+.10*ss((t-TI)/1.5); T=Vector((X0,0,tz)); of=Vector((math.sin(an)*math.cos(e),-math.cos(an)*math.cos(e),math.sin(e))); c.location=T+of*d
        aim(c,T-Vector((0,0,.13))*ss((t-2.)/2)*(1-ss((t-12.5)/2))+Vector((0,0,.018))*(1-ss((t-1.5)/1.5))); q=c.rotation_quaternion.copy()
        if pq and q.dot(pq)<0: q=-q; c.rotation_quaternion=q
        pq=q; c.data.lens=le; c.data.dof.focus_distance=d-(.03 if t<3 else 0); c.data.dof.aperture_fstop=fs
        for p in('location','rotation_quaternion'): c.keyframe_insert(p,frame=fr)
        c.data.keyframe_insert('lens',frame=fr); c.data.dof.keyframe_insert('focus_distance',frame=fr); c.data.dof.keyframe_insert('aperture_fstop',frame=fr); sd=Vector((math.cos(an),math.sin(an),0))
        for l,s_ in zip(bk,(-1,1)): l.location=T+sd*s_*1.0-of*.7+Vector((0,0,.2)); aim(l,T); l.keyframe_insert('location',frame=fr); l.keyframe_insert('rotation_quaternion',frame=fr); l.data.energy=9
def build():
    inf=g0.build(); O=bpy.data.objects; M=bpy.data.materials; O.remove(O['Suelo']); c=bpy.context.scene.camera; c.data.clip_end=3000
    luz=[o for o in O if o.type=='LIGHT']; pu.plastico(); pu.metal('Satinado',(.10,.10,.11),.34,.6); pu.nuevo('Hollin',(.012,.011,.010),.85); R,_=ES_.nave(); R.scale=(10,)*3; R.location=(0,0,-3.4); O.remove(O['Tiras coche']); O.remove(O['Techo coche']); world((.006,.008,.012),1)
    nc=bpy.data.collections.new('NoSuelo'); nc.objects.link(O['Suelo']); nc.collection_objects[0].light_linking.link_state='EXCLUDE'
    sr=bpy.data.collections.new('SinTecho'); sr.objects.link(O['Suelo']); sr.collection_objects[0].light_linking.link_state='EXCLUDE'; O['Tiras'].light_linking.receiver_collection=sr
    for l in luz:
        l.light_linking.receiver_collection=nc
        if not l.name.startswith('gota'): ES_.difumina(l)
    # metales
    esc(pu.metal('Acero',(.62,.63,.65),.15,.5,(40,40,4))); esc(pu.metal('Alu',(.78,.79,.81),.18,.6,(60,60,6))); esc(pu.metal('Dorado',(.86,.56,.20),.17,.4,(50,50,5))); esc(pu.fundido('Negro',(.17,.175,.185))); esc(pu.metal('Tornillo',(.60,.61,.63),.18)); esc(pu.metal('Laton',(.88,.58,.22),.18)); pu.nuevo('Grabado',(.012,.012,.014),.42,.6)
    t=pu.titanio('Titanio',2,1.55); esc(t); q=[x for x in t.node_tree.nodes if x.type=='MATH' and x.operation=='MULTIPLY']
    g=pu.nuevo('Camisa',(.55,.55,.56),.17,1.,Anisotropic=.4); o=g.obj(); sp=g.n('SeparateXYZ'); g.l(o,sp.inputs[0]); an=g.M('MULTIPLY',g.M('ARCTAN2',sp.outputs[1],sp.outputs[0]),.435) # bruñido en cruz y tinte por calor arriba
    f1=g.M('SINE',g.M('MULTIPLY',g.M('ADD',an,g.M('MULTIPLY',sp.outputs[2],1.7)),330.)); f2=g.M('SINE',g.M('MULTIPLY',g.M('SUBTRACT',an,g.M('MULTIPLY',sp.outputs[2],1.7)),330.)); g.bump(g.M('ADD',f1,f2),.10,.004); zt=g.M('ADD',g.M('MULTIPLY',sp.outputs[2],-1.),g.M('MULTIPLY',g.M('SUBTRACT',g.ruido(o,2.2,4),.5),.35)); g.l(g.rampa(zt,[(0,(.10,.30,.66)),(.10,(.12,.13,.62)),(.20,(.52,.13,.36)),(.32,(.84,.54,.22)),(.55,(.66,.63,.60)),(1,(.56,.56,.57))]),g.b.inputs['Base Color'])
    for o in O:
        if o.name.startswith('Camisa'): o.data.materials[0]=g.m
    # colector al rojo: más caliente junto al motor, se enfría hacia abajo
    g=pu.nuevo('Rojo vivo',(.10,.055,.04),.42,1.); o=g.obj(); sp=g.n('SeparateXYZ'); g.l(o,sp.inputs[0]); ca=g.M('ADD',g.rango(sp.outputs[2],-2.0,-.25,0,1),g.M('MULTIPLY',g.M('SUBTRACT',g.ruido(o,3.5,6,.65),.5),.55),clamp=True); g.l(g.rampa(ca,[(0,(.02,.001,0)),(.35,(.22,.004,.0004)),(.7,(.85,.040,.002)),(1,(1.,.13,.010))]),g.b.inputs['Emission Color']); g.l(g.M('MULTIPLY',g.M('POWER',ca,2.6),1.05),g.b.inputs['Emission Strength'])
    # letras grabadas en la cabeza de cada pistón
    A,F=de.letras('OPUS 5.6','Michroma',.050,.006,1.15); B,FB=de.letras('V8  9000 RPM','SairaCondensed-800',.050,.006,1.25)
    for k in range(4):
        p=O['Piston%d'%k]; v=[]; ff=[]
        for V,Q,cen,ins in((A,F,-math.pi/2,1),(B,FB,math.pi/2,1)):
            r=.363-V[:,1]+0*V[:,1]; t_=cen+V[:,0]/.363; b=sum(len(x) for x in v); v.append(np.stack([r*np.cos(t_),r*np.sin(t_),.3500+V[:,2]-.001],1)); ff+=[tuple(b+i for i in x) for x in Q]
        o=ta.malla('Letras%d'%k,np.concatenate(v),ff,M['Grabado'],False); o.parent=p
        L=[ta.torno('v',[(.118,.3202),(.118,.3245),(.106,.3245),(.106,.3202)],M['Dorado'],(0,0,0),(0,0,1),64)]; a=ta.junta('AroP%d'%k,L); a.parent=p
    # tornillería y tapas
    L=[]
    for x in [-2.16,-1.08,0,1.08,2.16]:
        for y in(.10,.44): L+=ta.tornillo((x,y,-2.45),(0,0,1),M['Tornillo'],.060,.055)
        L+=ta.tornillo((x,-.062,-2.62),(0,-1,0),M['Tornillo'],.050,.045)+ta.tornillo((x,-.062,-2.98),(0,-1,0),M['Tornillo'],.050,.045)
    for i in range(13): L+=ta.tornillo((-2.2+i*4.4/12,.35,-3.05),(0,-1,0),M['Tornillo'],.045,.04)
    for i in range(14): L+=ta.tornillo((-2.2+i*4.4/13,.56,-.02),(0,0,1),M['Tornillo'],.040,.035)
    for x in XC:
        for a in range(4): t_=math.pi/4+a*math.pi/2; L+=ta.tornillo((x+.225*math.cos(t_),.52,-.32+.225*math.sin(t_)),(0,-1,0),M['Tornillo'],.034,.03)
    ta.junta('Tornilleria',L); L=[]
    for i in range(10): t_=2*math.pi*i/10; L+=ta.tornillo((2.55,.84*math.cos(t_),.84*math.sin(t_)),(-1,0,0),M['Tornillo'],.045,.04)
    CK=O['Cig']; b=ta.junta('TornilleriaVol',L); b.parent=CK
    cuentavueltas(); camara(); return inf
