# ¿qué es esto?: la chapa hace de duna, ola, planeta y eclipse (cielos y partículas en paisaje.py); el faro se abre como un ojo y aparece el coche
from lib import *
from taller import monta
FPS=24; END=18.0; REV=13.0; N=int(REV*FPS); ARBOL=False # desde REV sigue revela.py
# (inicio, punto, normal, mirada, altura, distancia, lente, deriva lateral, subida, empuje): duna, ola, planeta, eclipse, ojo
SH=[(0,(1.0694,1.1894,.9198),(.4661,-.1762,.8670),(.3407,.9401,.0079),.2110,.5370,28,.082,.05,.10),
    (3.0,(.3415,-2.2977,.5997),(-.0381,-.6885,.7242),(.9350,.2321,.2694),.1681,.5889,50,-.20,.03,.06),
    (5.8,(-.2060,1.9291,.6357),(-.0269,.9904,.1354),(-.9785,.0010,-.2046),.2280,1.4440,31.5,.02,.10,.05),
    (8.4,(1.12,1.314,.500),(0,0,1),(-1,0,0),.040,3.15,50,.016,.02,.07),
    (10.8,(.62496,-2.18783,.68343),(.07496,-.56066,.82465),(.27150,.80721,.52412),.23355,.61917,28,.05,0,.12)]
# por plano: color/energía de la luz de contra (el sol), de la tira, y del cielo
LU=[((1,.50,.18),12,(1,.62,.36),2.2,(.050,.030,.030)),((.30,.72,1),9,(.62,.90,1),2.6,(.008,.018,.028)),((1,.78,.55),13,(.55,.72,1),.45,(.002,.003,.006)),((1,.56,.22),7,(1,.80,.55),5,(.005,.004,.004)),((.55,.70,1),7,(.75,.86,1),1.6,(.003,.004,.007))]
def e(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def build():
    root,NV=monta(); M=bpy.data.materials; import pulido; co=pulido.pintura('PinturaCobre',(.62,.25,.085),(.88,.45,.17)); import detalle,estreno as ES_; cf=detalle.recorta(pulido.pintura('PinturaCobre frontal',(.62,.25,.085),(.88,.45,.17)))
    for o in bpy.data.objects:
        if o.type=='MESH':
            for k,m in enumerate(o.data.materials):
                if m and m.name=='Pintura': o.data.materials[k]=co
                if m and m.name=='Pintura frontal': o.data.materials[k]=cf
    # hasta la revelación solo existe la chapa
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        ok=o.name in('BodyHood','BodyRearPanelsColor1','BodyDoorLColor1','BodyDoorRColor1','BodyPillars') or any('PinturaCobre' in (x.material.name if x.material else '') for x in o.material_slots)
        if ok: continue
        for h,t in((True,0),(False,SH[4][0])): o.hide_render=h; o.keyframe_insert('hide_render',frame=int(t*FPS))
    ES_.nave(); NL=ES_.luces(1.); nv=['Suelo','Pared','Pared.001','Techo','Tiras','Tiras pared','Tiras coche','Techo coche','Vigas','Fondo']
    for n_ in nv:
        o=bpy.data.objects[n_]
        for h,t in((True,0),(False,REV)): o.hide_render=h; o.keyframe_insert('hide_render',frame=int(t*FPS))
    NE={k:l.data.energy for k,l in NL.items()}
    world((.001,.0012,.002),1); bpy.context.view_layer.update(); sc=bpy.context.scene; sc.world.cycles_visibility.camera=False
    c=cam(50); c.rotation_mode='QUATERNION'; c.data.dof.use_dof=True; c.data.dof.aperture_fstop=1.8; c.data.clip_start=.01
    st=area('tira',(0,0,2),(0,0,0),(.42,2.6),(.92,.96,1),0); st.rotation_mode='QUATERNION'; re=area('contra',(0,0,2),(0,0,0),(.55,1.1),(1,.5,.22),0); re.rotation_mode='QUATERNION'
    top=area('techo',(0,0,4.2),(0,0,0),(1.6,5.5),(.95,.97,1),0); lat=area('lado',(-4.5,-2,2),(0,0,0),(1,4),(.45,.65,1),0); aim(lat,(0,0,.6)); fr=area('frente',(3.2,-6.5,2.6),(0,0,0),(2.5,1.2),(1,.86,.7),0); aim(fr,(0,-1,.6))
    for l_ in(top,lat,fr): l_.light_linking.receiver_collection=bpy.data.collections['SinSuelo']; ES_.difumina(l_)
    P=[]
    for (t0,p,n,T,al,ds,ln,dr,dz,em) in SH: p,n,T=Vector(p),Vector(n).normalized(),Vector(T).normalized(); z_=(-T*ds*.8+n*al-T*.05).normalized(); x_=n.cross(z_).normalized(); p=p+x_*(.028 if t0==0 else 0); P.append((p,n,T,x_))
    ES_.difumina(st); ES_.difumina(re); w_=sc.world.node_tree.nodes['Background'].inputs[0]
    kf=lambda o,p,f: o.keyframe_insert(p,frame=f)
    for f in range(N+2):
        t=f/FPS
        if t<REV:
            i=max(k for k in range(len(SH)) if SH[k][0]<=t+1e-6); t0,_,_,_,al,ds,ln,dr,dz,em=SH[i]; t1=SH[i+1][0] if i<len(SH)-1 else REV; u=(t-t0)/(t1-t0); p,n,T,X=P[i]; c1,e1,c2,e2,ci=LU[i]
            a=p+X*dr*(u-.5)*ds; c.location=a-T*ds*.8*(1+em*(.5-u))+n*(al+dz*(u-.5)); zz=(c.location-a-T*.05).normalized(); xx=n.cross(zz).normalized(); c.rotation_quaternion=Matrix((xx,zz.cross(xx),zz)).transposed().to_quaternion(); c.data.lens=ln*1.25; c.data.dof.focus_distance=(a-c.location).length; c.data.dof.aperture_fstop=11
            re.location=a+T*2.3+X*.55+n*(.62+.10*u); aim(re,a); re.data.color=c1; re.data.energy=e1*1.; st.location=a+n*1.5+X*(1.1-1.9*u)+T*.25; aim(st,a); st.data.color=c2; st.data.energy=e2
            if i==3: re.location=(1.50,1.314,.384); aim(re,(1.1,1.314,.384)); st.location=(1.75,1.314-.8+1.6*u,1.75); aim(st,(1.,1.314,.80))
            g=0; w_.default_value=(*ci,1)
        else:
            u=e((t-REV)/3.6); an=math.radians(-38+20*u+4*(t-REV)/5); R=2.5+3.5*u; c.location=(R*math.sin(-an),-R*math.cos(an)-.2,.95+.35*u); aim(c,(-.42*u,-1.0*(1-u),.55)); c.data.lens=34-4*u; c.data.dof.focus_distance=max(.5,R-1.7); c.data.dof.aperture_fstop=4
            st.data.energy=0; re.data.energy=0; w_.default_value=(.010,.013,.020,1); g=e((t-REV-.15)/1.6)*e((END-.15-t)/.5)
        top.data.energy=60*g; lat.data.energy=120*g; fr.data.energy=120*g
        for k_,l in NL.items(): l.data.energy=NE[k_]*g*.8; l.data.keyframe_insert('energy',frame=f)
        for m_,v_ in(('Tira',14.),('Panel suave',None),('Panel techo',None)):
            if v_: q_=next(x for x in M[m_].node_tree.nodes if x.type=='EMISSION').inputs[1]; q_.default_value=v_*g; q_.keyframe_insert('default_value',frame=f)
        q=c.rotation_quaternion.copy()
        if f and q.dot(pq)<0: q=-q; c.rotation_quaternion=q
        pq=q
        for o in(c,st,re): kf(o,'location',f); kf(o,'rotation_quaternion',f)
        kf(c.data,'lens',f); kf(c.data.dof,'focus_distance',f); kf(c.data.dof,'aperture_fstop',f)
        for l in(st,re,top,lat,fr): kf(l.data,'energy',f)
        kf(st.data,'color',f); kf(re.data,'color',f); w_.keyframe_insert('default_value',frame=f)
    m=M['Headlight']; s=mat_in(m,'Emission Strength')
    for t,v in((0,0),(12.18,0),(12.22,26),(12.27,3),(12.33,0),(12.40,30),(12.46,9),(12.52,34),(12.9,60),(REV,60),(REV+.1,30),(17.3,30),(17.8,0)): s.default_value=v; s.keyframe_insert('default_value',frame=t*FPS)
    return None
