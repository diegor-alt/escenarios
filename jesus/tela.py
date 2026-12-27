from figura import *
def simula(gv,gf,cuerpos,cf,pin=None,cuadros=60,masa=.25,flex=.6,enc=0.,guarda=None,calidad=6,sep=.005,auto=False):
    """gv,gf: prenda. cuerpos: lista de mallas (pose por fotograma; la última se mantiene). Devuelve la tela final o lista en 'guarda'."""
    sc=bpy.context.scene; b=obj('Col',cuerpos[0],cf); 
    if len(cuerpos)>1:
        b.shape_key_add(name='B')
        for i,v in enumerate(cuerpos[1:],1):
            k=b.shape_key_add(name=str(i)); k.data.foreach_set('co',np.asarray(v,np.float32).ravel())
            for f,x in((i-1,0),(i,1),(i+1,0 if i<len(cuerpos)-1 else 1)): k.value=x; k.keyframe_insert('value',frame=f+1)
    b.modifiers.new('c','COLLISION'); b.collision.thickness_outer=sep; b.collision.cloth_friction=12
    g=obj('Tela',gv,gf); m=g.modifiers.new('t','CLOTH'); q=m.settings; q.quality=calidad; q.mass=masa; q.tension_stiffness=18; q.compression_stiffness=12; q.shear_stiffness=6; q.bending_stiffness=flex; q.air_damping=1.5; q.tension_damping=8; q.compression_damping=8; q.shrink_min=enc
    if pin is not None: vg=g.vertex_groups.new(name='p'); [vg.add([int(i)],float(w),'REPLACE') for i,w in enumerate(pin) if w>0]; q.vertex_group_mass='p'; q.pin_stiffness=3
    c=m.collision_settings; c.distance_min=sep; c.collision_quality=3; c.use_self_collision=auto; c.self_distance_min=.004
    m.point_cache.frame_start=1; m.point_cache.frame_end=cuadros; out={}
    for f in range(1,cuadros+1):
        sc.frame_set(f)
        if f==cuadros or (guarda and f in guarda):
            e=g.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; a=np.empty(len(e.vertices)*3,np.float32); e.vertices.foreach_get('co',a); out[f]=a.reshape(-1,3).copy()
    for o in(b,g): bpy.data.objects.remove(o)
    sc.frame_set(0); return out if guarda else out[cuadros]
def tubo(cen,rx,ry,z0,z1,n,m,pliegue=.0,npl=17,abre=0.,fase=0):
    V=[];F=[]
    for j in range(m+1):
        u=j/m; z=z0+(z1-z0)*u
        for i in range(n):
            t=i/n*2*math.pi; k=1+abre*u+pliegue*math.sin(npl*t+fase+1.7*math.sin(3*t))*(.4+.6*u); V.append((cen[0]+rx*k*math.sin(t),cen[1]-ry*k*math.cos(t),z+.012*math.sin(2*t+1)*(1-u)))
    for j in range(m):
        for i in range(n): a=j*n; F.append((a+i,a+(i+1)%n,a+n+(i+1)%n,a+n+i))
    return np.array(V),F
def tejido(nm,col,rough=.75,mojado=0.,esc=700,suc=.4):
    m,nt,b=mat(nm,col,rough,Sheen_Weight=.25*(1-mojado),Coat_Weight=.35*mojado,Coat_Roughness=.25); L=nt.links.new; tc=nd(nt,'TexCoord'); 
    R=tc.outputs['Object']; n=nd(nt,'TexNoise',Scale=6,Detail=8,Roughness=.65); L(R,n.inputs['Vector']); d=tuple(x*.25 for x in col); L(mezcla(nt,ramp(nt,n.outputs[0],.45,.72,0,suc),col,d),b.inputs['Base Color'])
    h=None
    for ax in(0,2):
        w=nd(nt,'TexWave',Scale=esc/6.28/ (1),Distortion=1.2); w.bands_direction='XYZ'[ax]; L(R,w.inputs['Vector']); h=w.outputs[1] if h is None else math_(nt,'MAXIMUM',h,w.outputs[1])
    n3=nd(nt,'TexNoise',Scale=60,Detail=5); L(R,n3.inputs['Vector']); h=math_(nt,'ADD',h,math_(nt,'MULTIPLY',n3.outputs[0],1.5)); bp=nd(nt,'Bump',Strength=.35,Distance=.0008); L(h,bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def palma(c,s): # normal de la palma en mundo
    a=c.H[f'finger3-1.{s}']-c.H[f'wrist.{s}']; b=c.H[f'finger5-1.{s}']-c.H[f'finger2-1.{s}']; n=np.cross(a,b); return (-n if s=='L' else n)/np.linalg.norm(n)
def gira_palma(c,P,s,obj_,V=None):
    # reparte el giro del antebrazo para que la palma mire a obj_
    obj_=np.array(obj_,float)
    for _ in range(3):
        c.pose(P); a=c.H[f'finger3-1.{s}']-c.H[f'wrist.{s}']; a/=np.linalg.norm(a); n=palma(c,s); n=n-a*(n@a); o=obj_-a*(obj_@a); g=math.degrees(math.atan2(np.cross(n,o)@a,n@o))
        for h,w in((f'lowerarm01.{s}',.35),(f'lowerarm02.{s}',.4),(f'wrist.{s}',.25)): P.setdefault(h,{}); P[h]['t']=P[h].get('t',0)+g*w
    return P
def dedos(c,P,s,g=(18,22,16),pul=15):
    c.pose(P); a=c.H[f'finger3-1.{s}']-c.H[f'wrist.{s}']; n=palma(c,s); e=np.cross(a,n)
    for f in(2,3,4,5):
        for k in(1,2,3): P[f'finger{f}-{k}.{s}']=dict(r=(e,g[k-1]*(1+.12*(f-3))))
    return P
