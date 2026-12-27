from tela import *; import poses,json
from mathutils import noise
A0='/home/user/jesus/'
def fbm(P,o=5,H=.55,l=2.1): # ruido vectorizado (gradiente por rejilla) para miles de puntos
    P=np.asarray(P,float); t=np.zeros(len(P)); a=1.
    for k in range(o): t+=a*vn(P+37.7*k); P=P*l; a*=H
    return t
_T=np.random.default_rng(11).random((64,64,64))*2-1
def vn(P):
    i=np.floor(P).astype(int); f=P-i; f=f*f*f*(f*(f*6-15)+10); r=0
    for d in range(8):
        o=np.array([d&1,d>>1&1,d>>2&1]); w=np.prod(np.where(o,f,1-f),1); q=(i+o)&63; r=r+w*_T[q[:,0],q[:,1],q[:,2]]
    return r
def madera(nm='Madera',col=(.085,.052,.032)):
    m,nt,b=mat(nm,col,.4,Coat_Weight=.5,Coat_Roughness=.18); L=nt.links.new; R=nd(nt,'Attribute',attribute_name='rest').outputs['Vector']; mp=nd(nt,'Mapping'); mp.inputs['Scale'].default_value=(1,1,.045); L(R,mp.inputs[0])
    n=nd(nt,'TexNoise',Scale=75,Detail=9,Roughness=.68,Distortion=.6); L(mp.outputs[0],n.inputs['Vector']); n2=nd(nt,'TexNoise',Scale=5,Detail=6); L(R,n2.inputs['Vector'])
    c=mezcla(nt,ramp(nt,n.outputs[0],.36,.66),tuple(x*.18 for x in col),tuple(x*1.9 for x in col)); c=mezcla(nt,ramp(nt,n2.outputs[0],.42,.68,0,.7),c,tuple(x*.4 for x in col))
    sg=nd(nt,'Attribute',attribute_name='sangre').outputs['Fac']; s=ramp(nt,math_(nt,'ADD',sg,math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',n.outputs[0],.5),.7)),.35,.6); c=mezcla(nt,s,c,(.075,.003,.002)); L(c,b.inputs['Base Color'])
    L(ramp(nt,n2.outputs[0],.35,.65,.22,.6),b.inputs['Roughness']); bp=nd(nt,'Bump',Strength=.8,Distance=.006); L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def viga(largo,ax,ay,semilla=0,nl=260):
    n=56; V=[];t=np.linspace(0,2*np.pi,n,endpoint=False); c,s_=np.cos(t),np.sin(t); p=7.; r=(np.abs(c)**p+np.abs(s_)**p)**(-1/p); X=r*c*ax/2; Y=r*s_*ay/2; z=np.linspace(0,largo,nl)
    P=np.stack([np.tile(X,nl),np.tile(Y,nl),np.repeat(z,n)],1); q=P*np.array([26,26,1.6])+semilla*13.3; d=fbm(q,4)*.0055+fbm(P*np.array([5,5,1.4])+semilla*7,3)*.010; g=-np.clip(np.abs(vn(P*np.array([34,34,.9])+semilla*3+5))*-1+.045,0,1)*.32; N=np.stack([np.tile(c,nl),np.tile(s_,nl),0*P[:,0]],1); P=P+N*(d+g)[:,None]
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(nl-1) for i in range(n)]; F+=[tuple(range(n))[::-1],tuple(range((nl-1)*n,nl*n))]; return P,F
def mancha(P,trazos):
    from scipy.spatial import cKDTree
    sg=np.zeros(len(P)); K=cKDTree(P)
    for Q,w in trazos:
        for q,r in zip(Q,w):
            i=K.query_ball_point(q,r*2.4)
            if i: sg[i]=np.maximum(sg[i],np.exp(-(np.linalg.norm(P[i]-q,axis=1)/r)**2*.75))
    return sg
def suelo(rad=26,n=560,monte=1.35,sem=0,charco=.06):
    u=np.linspace(-1,1,n); g=np.sign(u)*np.abs(u)**1.9*rad; X,Y=np.meshgrid(g,g); P=np.stack([X.ravel(),Y.ravel(),np.zeros(n*n)],1); r=np.hypot(P[:,0],P[:,1])
    h=monte*(np.exp(-(r/7.5)**2)-1); q=P*.42+sem; h+=.30*(1-np.abs(fbm(q,5))*1.7)*np.clip(r/3,.18,1); h+=.05*fbm(P*3.1+sem,5)+.012*np.clip(fbm(P*13,3),-.3,1); P[:,2]=h-h[np.argmin(r)]
    F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]
    m,nt,b=mat('Tierra',(.05,.036,.027),.5); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; a=nd(nt,'TexNoise',Scale=2.2,Detail=10,Roughness=.62); L(R,a.inputs['Vector']); c2=nd(nt,'TexNoise',Scale=38,Detail=8,Roughness=.7); L(R,c2.inputs['Vector'])
    L(mezcla(nt,ramp(nt,a.outputs[0],.38,.64),(.016,.012,.010),(.085,.062,.048)),b.inputs['Base Color']); L(ramp(nt,a.outputs[0],.40,.60,.10,.55),b.inputs['Roughness']); h=math_(nt,'ADD',c2.outputs[0],math_(nt,'MULTIPLY',a.outputs[0],2.)); bp=nd(nt,'Bump',Strength=.8,Distance=.02); L(h,bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); o=obj('Suelo',P,F,m); o['h']=1; return o,P,h
def cielo(y=70,ancho=170,alto=110,z0=-12,giro=0,claro=.33,abajo=.0,calido=(.95,.36,.13),k=1.):
    an=np.linspace(-2.6,2.6,66); V=[(y*math.sin(a),y*math.cos(a),h) for h in(0,alto) for a in an]; me=obj('Cielo',V,[(i,i+1,67+i,66+i) for i in range(65)],None,0,dict(plano=[(a*y+giro,0,h) for h in(0,alto) for a in an])); me.location=(0,0,z0)
    m=bpy.data.materials.new('Cielo'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links.new; R=nd(nt,'Attribute',attribute_name='plano').outputs['Vector']; mp=nd(nt,'Mapping'); mp.inputs['Scale'].default_value=(.030,1,.060); L(R,mp.inputs[0]); w=nd(nt,'TexNoise',Scale=1.1,Detail=5,Roughness=.55); L(mp.outputs[0],w.inputs['Vector'])
    ad=nt.nodes.new('ShaderNodeVectorMath'); ad.operation='MULTIPLY_ADD'; L(w.outputs[1],ad.inputs[0]); ad.inputs[1].default_value=(.9,.9,.9); L(mp.outputs[0],ad.inputs[2]); mv=nd(nt,'Mapping'); L(ad.outputs[0],mv.inputs[0]); n=nd(nt,'TexNoise',Scale=1.5,Detail=11,Roughness=.60); L(mv.outputs[0],n.inputs['Vector'])
    sx=nt.nodes.new('ShaderNodeSeparateXYZ'); L(R,sx.inputs[0]); z=sx.outputs[2]; d=ramp(nt,n.outputs[0],.36,.70)
    c=mezcla(nt,d,(.0035,.0048,.0075),(.075,.094,.125)); br=math_(nt,'MULTIPLY',ramp(nt,z,-z0+3,-z0+13,1,0),ramp(nt,n.outputs[0],.40,.62,.25,1)); c=mezcla(nt,math_(nt,'MULTIPLY',br,.85),c,tuple(x*claro for x in calido))
    e=nt.nodes.new('ShaderNodeEmission'); L(c,e.inputs[0]); e.inputs[1].default_value=k; e.name='E'
    # el rayo enciende las nubes desde dentro
    v=nt.nodes.new('ShaderNodeVectorMath'); v.operation='DISTANCE'; L(R,v.inputs[0]); v.name='foco'; v.inputs[1].default_value=(8,0,38); dd=ramp(nt,v.outputs['Value'],2,46,1,0); f=math_(nt,'MULTIPLY',math_(nt,'POWER',dd,2.2),ramp(nt,n.outputs[0],.34,.72,.06,1)); e2=nt.nodes.new('ShaderNodeEmission'); e2.name='R'; e2.inputs[1].default_value=0; L(mezcla(nt,f,(0,0,0),(.62,.72,1)),e2.inputs[0])
    s=nt.nodes.new('ShaderNodeAddShader'); L(e.outputs[0],s.inputs[0]); L(e2.outputs[0],s.inputs[1]); o=nt.nodes.new('ShaderNodeOutputMaterial'); L(s.outputs[0],o.inputs[0]); me.data.materials.append(m); me['mv']=1; return me,nt,mv
def rayo(a,b,sem=0,gr=.07,mat_=None,ramas=5):
    g=np.random.default_rng(sem); a,b=np.array(a,float),np.array(b,float); cu=bpy.data.curves.new('Rayo','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=1
    def linea(a,b,r,n=6):
        P=[a,b]; amp=np.linalg.norm(b-a)*.16
        for _ in range(n):
            Q=[P[0]]
            for p,q in zip(P,P[1:]): Q+=[(p+q)/2+g.normal(size=3)*np.array([1,.2,.5])*amp*.5,q]
            P=Q; amp*=.53
        s=cu.splines.new('POLY'); s.points.add(len(P)-1)
        for i,p in enumerate(P): s.points[i].co=(*p,1); s.points[i].radius=r*(1-.6*i/len(P))
        return P
    P=linea(a,b,gr)
    for _ in range(ramas): i=g.integers(6,len(P)-12); p=P[i]; d=(b-a)*(.12+.2*g.random())+g.normal(size=3)*np.array([1,.1,.3])*np.linalg.norm(b-a)*.13; linea(p,p+d,gr*.4,5)
    o=bpy.data.objects.new('Rayo',cu); bpy.context.collection.objects.link(o); cu.materials.append(mat_ or emis('RayoM',(.72,.80,1),60)); o['rayo']=1; return o
def hierro():
    m,nt,b=mat('Hierro',(.06,.052,.048),.42,Metallic=.9); n=nd(nt,'TexNoise',Scale=300,Detail=4); bp=nd(nt,'Bump',Strength=.5,Distance=.001); nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal']); return m
def clavo(p,d,m,r=.0048,L=.035,cab=.0125):
    d=Vector(d).normalized(); e=d.orthogonal().normalized(); f=d.cross(e); V=[];p=Vector(p); prof=((-.02,r),(L-.007,r),(L-.006,cab*.9),(L-.004,cab),(L,cab*.86),(L+.002,cab*.4)); n=14
    for z,q in prof: V+=[tuple(p+d*z+(e*math.cos(a)+f*math.sin(a))*q*(1+.07*math.sin(5*a+z*900))) for a in np.arange(n)*2*math.pi/n]
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]+[tuple(range((len(prof)-1)*n,len(prof)*n))]; return obj('Clavo',V,F,m)
def tranf(P,ex,ey,ez,o): return P[:,:1]*np.array(ex)+P[:,1:2]*np.array(ey)+P[:,2:]*np.array(ez)+np.array(o)
Z0=.95
def pose_cruz():
    Q=poses.cruz((11,-8,-8)); c=Cuerpo(FORMA)
    for s in 'LR':
        x=1 if s=='L' else -1
        for h,y in(('upperarm01',.13),('upperarm02',.16),('lowerarm01',.16),('lowerarm02',.17),('wrist',.10)): Q[f'{h}.{s}']['d']=(x,y,Q[f'{h}.{s}']['d'][2])
    Q['upperleg02.R']['d']=(.10,-.53,-1); Q['lowerleg01.R']['d']=Q['lowerleg02.R']['d']=(.22,.335,-1)
    for s in 'LR': gira_palma(c,Q,s,(0,-1,0)); dedos(c,Q,s)
    return Q
def crucificado(guias=2200,hij=14,barba=5000,sub=2,raiz=(0,0,Z0)):
    """Cristo en la cruz completo, con madero, clavos, paño, corona y sangre."""
    j=Jesus(pose_cruz(),raiz=raiz); H=j.c.H; j.melena(guias,hij); j.barba(barba); j.corona(); T=j.sangre_frente(11)
    pal={s:H[f'wrist.{s}']*.42+H[f'finger3-1.{s}']*.58 for s in 'LR'}; m=hierro(); extra=[]
    for s in 'LR':
        h=j.bvh.ray_cast(Vector(pal[s]+np.array([0,-.2,0])),Vector((0,1,0)))[0]; p=np.array(h); clavo(p,(0,-1,0),m,L=.022)
        for _ in range(4): T.append(j.reguero(p+j.rg.normal(size=3)*.004+np.array([0,-.004,-.003]),.10+.22*j.rg.random(),.0035+.002*j.rg.random()))
        T.append((np.array([p]),np.array([.011])))
        for _ in range(3): a=p+np.array([j.rg.normal()*.012,.03,-.03]); extra.append((a+np.stack([np.cumsum(j.rg.normal(size=70)*.0006),np.linspace(0,.02,70),-np.linspace(0,.20,70)],1),np.linspace(.008,.004,70)))
    pf=(H['foot.R']*.55+H['toe3-1.R']*.45); h=j.bvh.ray_cast(Vector(pf+np.array([0,-.3,.12])),Vector((0,1,-.4)).normalized())[0]; pf=np.array(h); clavo(pf,(0,-1,.45),m,r=.0055,L=.026,cab=.014)
    for _ in range(7): T.append(j.reguero(pf+j.rg.normal(size=3)*.006,.05+.12*j.rg.random(),.0035+.002*j.rg.random()))
    T.append((np.array([pf]),np.array([.013])))
    # costado (la lanza), a su derecha
    c=j.bvh.ray_cast(Vector((H['spine02'][0]-.4,H['spine02'][1]-.06,H['spine02'][2]+.02)),Vector((1,0,0)))[0]
    if c:
        c=np.array(c)
        for k in range(7): T.append(j.reguero(c+np.array([0,(k-3)*.004,.002*k]),.14+.18*j.rg.random(),.0032+.002*j.rg.random()))
        T.append((np.array([c+np.array([0,(k-3)*.004,.002*k]) for k in range(7)]),np.full(7,.006)))
    j.cuerpo(T,sub); Q=np.load(A0+'pano.npz'); 
    o=obj('Pano',Q['v']+np.array(raiz),[tuple(f) for f in Q['f'].tolist()],tejido('Lino',(.40,.35,.27),.8,.6),1)
    zb=(pal['L'][2]+pal['R'][2])/2; yb=max(pal['L'][1],pal['R'][1])+.018; md=madera(); j.pal=pal; j.pf=pf; j.zb=zb
    P,F=viga(zb+1.15,.19,.14,1,420); P=tranf(P,(1,0,0),(0,1,0),(0,0,1),(0,yb+.075,-.6)); goteo=[(np.stack([np.cumsum(j.rg.normal(size=90)*.0009)+x,np.full(90,yb+.004),H['foot.L'][2]-.05-np.linspace(0,.55,90)*(1+x*3)],1),np.linspace(.010,.004,90)) for x in(-.03,-.01,.012,.035)]
    obj('Poste',P,F,md,0,dict(rest=P,sangre=mancha(P,goteo)))
    P,F=viga(2.05,.155,.12,2,300); P=tranf(P,(0,0,1),(0,1,0),(1,0,0),(-1.025,yb+.066,zb)); obj('Travesano',P,F,md,0,dict(rest=P[:,[1,2,0]],sangre=mancha(P,extra)))
    P,F=viga(.20,.13,.17,3,40); P=tranf(P,(0,-.42,1),(0,1,.42),(1,0,0),(-.10,H['foot.L'][1]+.075,H['foot.L'][2]-.105)); obj('Apoyo',P,F,md,0,dict(rest=P[:,[1,2,0]],sangre=mancha(P,[(np.array([[0,H['foot.L'][1]+.0,H['foot.L'][2]-.05]]),np.array([.05]))])))
    # títulus: INRI
    P,F=viga(.40,.19,.025,4,60); P=tranf(P,(0,0,1),(0,1,0),(1,0,0),(-.20,yb-.012,zb+.42)); obj('Titulo',P,F,madera('MaderaClara',(.17,.115,.07)),0,dict(rest=P[:,[1,2,0]]))
    cu=bpy.data.curves.new('INRI','FONT'); cu.body='INRI'; cu.size=.13; cu.extrude=.0015; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.space_character=1.15; o=bpy.data.objects.new('INRI',cu); bpy.context.collection.objects.link(o); o.location=(0,yb-.030,zb+.42); o.rotation_euler.x=math.pi/2; cu.materials.append(mat('Tinta',(.008,.005,.004),.6)[0])
    try: cu.font=bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf')
    except Exception: pass
    return j
