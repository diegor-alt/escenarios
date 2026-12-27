# cámara continua entre planos: python continuo.py <escena> <dir> <pct> <spp> <f,f,..>
import sys,os,json,math,time
import estreno as e; from estreno import *
S='/tmp/claude-0/s/805329790446/scratchpad/car/'; v,d,pct,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); FR=[int(x) for x in sys.argv[5].split(',')]; ST=dict(prologo=0,piezas=72,escape=340,salida=418,carretera=510)
def lee(sc,f): z=json.load(open(f'{S}y_{sc}/{f:05d}.json')); M=z['M']; return Vector((M[0][3],M[1][3],M[2][3])),-Vector((M[0][2],M[1][2],M[2][2])),z['l']
def est(sc,f,fd): p,w,l=lee(sc,f); return p,p+w*fd,l,fd
cil=lambda p:(math.atan2(p.y,p.x),math.hypot(p.x,p.y),p.z)
def vuelo(A,B,a,b,g,suave=1.): # A,B=(escena,fotograma,distancia de foco): del estado en a al estado en b (fotogramas globales), con la velocidad que ya llevaba
    (sa,fa,da),(sb,fb,db)=A,B; P0,L0,l0,_=est(sa,fa,da); Pm,Lm,_,_=est(sa,fa-1,da); P1,L1,l1,_=est(sb,fb,db); Pn,Ln,_,_=est(sb,fb+1,db); T=b-a; u=(g-a)/T; h=(2*u**3-3*u*u+1,u**3-2*u*u+u,-2*u**3+3*u*u,u**3-u*u)
    c0,cm,c1,cn=map(cil,(P0,Pm,P1,Pn)); w=lambda x:(x+math.pi)%(2*math.pi)-math.pi; dl=w(c1[0]-c0[0]); H=lambda x0,v0,x1,v1:h[0]*x0+h[1]*T*v0+h[2]*x1+h[3]*T*v1
    an=H(0,w(c0[0]-cm[0]),dl,w(cn[0]-c1[0]))+c0[0]; r=H(c0[1],c0[1]-cm[1],c1[1],cn[1]-c1[1]); z=max(.22,H(c0[2],c0[2]-cm[2],c1[2],cn[2]-c1[2])); L=Vector([H(L0[i],L0[i]-Lm[i],L1[i],Ln[i]-L1[i]) for i in range(3)])
    return Vector((r*math.cos(an),r*math.sin(an),z)),L,h[0]*l0+h[2]*l1+(h[1]+h[3])*0
CU=[(51,64,3.6,3.),(104,117,2.0,2.4),(139,152,1.9,3.),(172,186,2.8,4.)] # piezas: salida, llegada, focos
if __name__=='__main__':
    info=getattr(e,v)(); s=bpy.context.scene; k=s.camera; N0=ST[v]
    def pon(f,p,L,l): k.location=p; aim(k,L); k.data.lens=l; k.data.dof.focus_distance=(L-p).length; k.keyframe_insert('location',frame=f); k.keyframe_insert('rotation_quaternion',frame=f); k.data.keyframe_insert('lens',frame=f); k.data.dof.keyframe_insert('focus_distance',frame=f)
    if v=='prologo': # el objetivo se quedaba con la animación de la escena siguiente y saltaba a 50 mm
        fo=[]; 
        for f in range(74): s.frame_set(f); fo.append(k.data.dof.focus_distance)
        k.data.animation_data_clear(); k.data.lens=30; k.data.dof.aperture_fstop=9
        for f in range(74): u=e3(f,40,72); k.data.lens=30; k.data.keyframe_insert('lens',frame=f); k.data.dof.aperture_fstop=9; k.data.dof.keyframe_insert('aperture_fstop',frame=f); k.data.dof.focus_distance=fo[min(f,57)]*(1-u)+fo[0]*u; k.data.dof.keyframe_insert('focus_distance',frame=f)
    if v=='piezas':
        for a,b,da,db in CU:
            for f in range(a,b+1): pon(f,*vuelo((v,a,da),(v,b,db),a,b,f))
    if v in('piezas','escape'):
        for g in range(334,349):
            if 0<=g-N0<=info['N']+1: pon(g-N0,*vuelo(('piezas',262,4.2),('escape',8,1.47),334,348,g))
    if v in('escape','salida'):
        for g in range(412,428):
            if 0<=g-N0<=info['N']+1: pon(g-N0,*vuelo(('escape',72,2.9),('salida',9,3.57),412,427,g))
    def giro(f,an): s.frame_set(f); q=k.rotation_quaternion.copy(); return Quaternion((0,0,1),math.radians(an))@q
    if v=='salida': Q=[(f,giro(f,-105*max(0,(f-84)/8)**3)) for f in range(84,94)]
    if v=='carretera': Q=[(f,giro(f,105*max(0,1-(f+1)/8)**3)) for f in range(-1,9)]
    if v in('salida','carretera'):
        for f,q in Q: k.rotation_quaternion=q; k.keyframe_insert('rotation_quaternion',frame=f)
    try: 
        for o in (k,k.data): 
            for c in o.animation_data.action.fcurves: 
                for q in c.keyframe_points: q.interpolation='LINEAR'
    except Exception as x: pass
    setup(pct=pct,spp=spp); c=s.cycles; c.denoising_prefilter='FAST'; c.use_light_tree=v=='carretera'; c.samples=spp; c.max_bounces=5; c.glossy_bounces=3; c.adaptive_threshold=.05; r=s.render; r.fps=24; s.view_settings.look='AgX - Medium High Contrast'; r.image_settings.file_format='PNG'; r.image_settings.color_depth='16'; r.image_settings.color_mode='RGB'; r.motion_blur_shutter=.36 if v=='carretera' else .5
    os.makedirs(d,exist_ok=True)
    for f in FR:
        p=f'{d}/{f:05d}.png'
        if os.path.exists(p): continue
        t=time.time(); s.frame_set(f); M=k.matrix_world; json.dump(dict(M=[list(x) for x in M],l=k.data.lens),open(p[:-3]+'json','w')); c.seed=f; r.filepath=f'{d}/tmp{os.getpid()}.png'; bpy.ops.render.render(write_still=True); os.rename(r.filepath,p); print('F',v,f,round(time.time()-t,1),flush=True)
    print('FIN',v)
