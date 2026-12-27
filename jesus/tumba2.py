# la Resurrección, rehecha. Sustituye a escenas.tumba
from huerto import *; from vivo import vivo,lino_vivo
YC=4.0 # dónde está Él
def tumba():
    N=128; cal=caliza(); camara(cal); boca(cal); lecho(cal); suelo_g(caliza('CalizaS',(.40,.31,.21),(.24,.175,.115))); pi=piedra(caliza('CalizaP',(.43,.335,.23),(.25,.185,.125))); g=0
    def den(x0,x1,y0,y1): return lambda g,n:(x0+(x1-x0)*g.random(n),y0+(y1-y0)*g.random(n))
    suelta('Cascajo',bpy.data.materials['CalizaS'],[(3,60,.018,.060,den(-.62,1.45,-3.2,1.9)),(2,2600,.0035,.014,den(-.64,1.5,-3.3,1.95))],alto,6); huerto()
    Q=np.load(os.environ.get('LIEN',A0+'lienzos.npz')); li=lino_vivo('Lienzos',(.78,.73,.65),.15)
    for k,nm in(('s','Sudario'),('p','Lienzo')): obj(nm,Q[k+'v'],[tuple(f) for f in Q[k+'f'].tolist()],li,1,dict(rest=Q[k+'r']+np.array([0,0,.6])))
    an=vivo((0,YC),os.environ.get('RESU'),os.environ.get('PELO','1')=='1') if os.environ.get('FIGURA','1')=='1' else None
    den_=bpy.data.collections.new('Dentro'); [den_.objects.link(o) for o in bpy.data.objects if o.name.split('.')[0] in('Camara','Boca','Lecho','SueloG','Cascajo','Lienzo','Sudario')]
    sol=L_('Sol',(0,YC,1.4),(1.35,9.5,2.6),(1.6,1.6),(1,.72,.44),1500); ha=L_('haz',(-.75,.5,.5),(4.4,7.6,2.95),(.5,.5),(1,.72,.42),5200); ha.light_linking.receiver_collection=den_; L_('int',(-.2,1.2,1.0),(1.0,-5.2,1.1),(1.2,1.2),(.40,.55,.95),16); re=L_('rel',(0,YC,1.25),(-.9,-3.0,.35),(1.1,1.1),(.86,.93,1.),34); fig=bpy.data.collections.new('Figura'); [fig.objects.link(o) for o in bpy.data.objects if o.name.split('.')[0] in('Cuerpo','Tunica','Melena','Barba','Ojo')]; ca=L_('cara',(0,YC,1.32),(-2.25,1.15,2.15),(.90,.90),(1,.94,.86),95); re.visible_glossy=False; bpy.data.objects['int'].visible_glossy=False; ca.light_linking.receiver_collection=fig; ca.light_linking.blocker_collection=fig # luz que modela la figura sin tocar la roca
    world((.10,.12,.17),.35); k=cam(26)
    for m in bpy.data.materials:
        if m.name.startswith(('CieloAlba','Colina','LomaCiudad','Ciudad')): m.cycles.emission_sampling='NONE'
    def up(f):
        if an: an(f)
        t=f/FPS; u=sm(t,.30,3.10); x=u*2.62; pi.location=(x,2.86,1.13+.010*math.sin(x*9)); pi.rotation_euler=(0,x/1.20,0); re.data.energy=34*sm(t,.9,2.9)+.05; ca.data.energy=150+135*sm(f,44,104); s=f/N; a=sm(s,.10,1.02); lz(k,mx((.80,-3.25,1.26),(.03,.50,1.10),a),mx((-.24,1.2,.80),(0,YC,1.13),sm(s,.02,.72)),26+6*a,mx((-.7,-.2,.6),(0,YC-.1,1.2),sm(s,.18,.50)),2.2)
    return dict(N=N,paso=list(range(0,N,2)),rayo=False,up=up,detalle=(lambda f:an.zonas(f) if f>=14 else []) if an else None)
escenas.tumba=tumba
