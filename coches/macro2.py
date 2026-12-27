# ¿qué es esto?, con el coche pulido
from lib import *
from taller import monta
FPS=24; END=18.0; N=int(END*FPS); REV=13.0
# (inicio, origen del rayo, dirección, tangente de la mirada, altura, distancia, deriva, lente)
SH=[(0,(.72,-1.5,3),(0,0,-1),(-1,.25,0),.10,.62,.42,50),
    (3.0,(-1.0,1.05,3),(0,0,-1),(.5,-1,0),.13,.60,-.40,45),
    (5.8,(.98,1.35,3),(0,0,-1),(-1,-.25,0),.12,.62,.45,45),
    (8.4,(-.80,-1.65,3),(0,0,-1),(.6,1,0),.09,.55,.36,45),
    (10.8,(-3,1.2,.72),(1,0,0),(0,-1,.05),.12,.60,-.40,50)]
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
        for h,t in((True,0),(False,REV)): o.hide_render=h; o.keyframe_insert('hide_render',frame=int(t*FPS))
    ES_.nave(); NL=ES_.luces(1.); nv=['Suelo','Pared','Pared.001','Techo','Tiras','Tiras pared','Tiras coche','Techo coche','Vigas','Fondo']
    for n_ in nv:
        o=bpy.data.objects[n_]
        for h,t in((True,0),(False,REV)): o.hide_render=h; o.keyframe_insert('hide_render',frame=int(t*FPS))
    NE={k:l.data.energy for k,l in NL.items()}
    world((.001,.0012,.002),1); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); sc=bpy.context.scene
    c=cam(50); c.rotation_mode='QUATERNION'; c.data.dof.use_dof=True; c.data.dof.aperture_fstop=1.8; c.data.clip_start=.01
    st=area('tira',(0,0,2),(0,0,0),(.10,2.4),(.92,.96,1),0); st.rotation_mode='QUATERNION'; re=area('contra',(0,0,2),(0,0,0),(.8,.8),(1,.5,.22),0); re.rotation_mode='QUATERNION'
    top=area('techo',(0,0,4.2),(0,0,0),(1.6,5.5),(.95,.97,1),0); lat=area('lado',(-4.5,-2,2),(0,0,0),(1,4),(.45,.65,1),0); aim(lat,(0,0,.6)); fr=area('frente',(3.2,-6.5,2.6),(0,0,0),(2.5,1.2),(1,.86,.7),0); aim(fr,(0,-1,.6))
    for l_ in(top,lat,fr): l_.light_linking.receiver_collection=bpy.data.collections['SinSuelo']; ES_.difumina(l_)
    P=[]
    for (t0,o,d,T,h,ds,dr,ln) in SH:
        r=sc.ray_cast(dg,Vector(o),Vector(d)); print('HIT',r[4].name,[round(x,2) for x in r[1]]); n=r[2].normalized(); n=n if n.dot(Vector(d))<0 else -n; T=Vector(T); T=(T-n*T.dot(n)).normalized(); P.append((r[1].copy(),n,T,T.cross(n)))
    kf=lambda o,p,f: o.keyframe_insert(p,frame=f)
    for f in range(N+2):
        t=f/FPS
        if t<REV:
            i=max(k for k in range(len(SH)) if SH[k][0]<=t+1e-6); t0,_,_,_,h,ds,dr,ln=SH[i]; t1=SH[i+1][0] if i<len(SH)-1 else REV; u=(t-t0)/(t1-t0); p,n,T,B=P[i]
            a=p+B*dr*(u-.5); c.location=a-T*ds*.8+n*(h*2.1+.05*u); zz=(c.location-a-T*.05).normalized(); xx=n.cross(zz).normalized(); c.rotation_quaternion=Matrix((xx,zz.cross(xx),zz)).transposed().to_quaternion(); c.data.lens=ln*1.25; c.data.dof.focus_distance=(a-c.location).length; c.data.dof.aperture_fstop=9
            st.location=a+n*.85+T*(1.35-1.35*u); aim(st,a); st.data.energy=(5 if i<4 else 11)*(1 if i==0 else e(u/.12)); re.location=a+T*1.1+n*.35-B*.8; aim(re,a); re.data.energy=(6 if i<4 else 13)*(1 if i==0 else e(u/.12)); g=0
        else:
            u=e((t-REV)/3.6); an=math.radians(-38+20*u+4*(t-REV)/5); R=2.5+3.5*u; c.location=(R*math.sin(-an),-R*math.cos(an)-.2,.95+.35*u); aim(c,(-.42*u,-1.0*(1-u),.55)); c.data.lens=34-4*u; c.data.dof.focus_distance=max(.5,R-1.7); c.data.dof.aperture_fstop=4
            st.data.energy=0; re.data.energy=0; g=e((t-REV-.15)/1.6)*e((END-.15-t)/.5)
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
    m=M['Headlight']; s=mat_in(m,'Emission Strength')
    for t,v in((0,0),(REV+1.7,0),(REV+1.75,30),(REV+1.85,6),(REV+1.95,30),(17.3,30),(17.8,0)): s.default_value=v; s.keyframe_insert('default_value',frame=t*FPS)
    return None
