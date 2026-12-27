# escenas con la melena mojada nueva y zonas de detalle
import sys; import escenas,corona2,cabello,retoque; from corona2 import *; from cabello import melena_moj,mechones,MOJ; from cabezas_pelo import mate
def moj_corona(rad,n):
    MOJ.update(rad=rad,n=n); corona2.melena2=melena_moj; j=corona2._corona2(); b=bpy.data.objects['Barba']; mechones(b,4,1.25,(.0065,.0036,.0026),(.070,.036,.021)); return j
_g,_c=escenas.gancho,escenas.corona
def gancho(): escenas._corona=lambda:moj_corona(1.5,16); I=_g(); return I
def corona(): escenas._corona=lambda:moj_corona(1.2,20); I=_c(); return I
escenas.gancho=gancho; escenas.corona=corona
# --- escenas de cuerpo entero
def _p(o): # esquinas de un objeto en el mundo
    if o.type not in('MESH','CURVES'): return [o.matrix_world@Vector(c) for c in o.bound_box]
    if o.type=='MESH': P=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',P)
    else: P=np.empty(len(o.data.points)*3,np.float32); o.data.attributes['position'].data.foreach_get('vector',P)
    P=P.reshape(-1,3); a,b=P.min(0),P.max(0); return [o.matrix_world@Vector((x,y,z)) for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])]
SPP={2:5,3:4,4:4}
def zona(q,km,mar=3,espejo=None): # caja con el aumento que admite su tamaño
    if espejo is not None: q=[Vector((p[0],p[1],2*espejo-p[2])) for p in q]
    c=retoque.caja(q,mar)
    if c is None: return None
    w=max(c[1]-c[0],c[3]-c[2]); k=min(km,4 if w<240 else 3 if w<430 else 2 if w<900 else 1); return (c,k,SPP[k]) if k>1 else None
def _sin_solape(Z): return [z for z in Z if z]
import camino,cruz2,relampago
def luz_cara(e,obs,dv=(.55,-1.15,.10),en=22.,col=(1,.78,.58)): # luz propia del rostro: va con la cabeza y solo toca la figura
    j=camino.JC; c=Vector(j.hw)+Vector((j.Rh@np.array([0,-.09,.03])).tolist()); d=Vector((j.Rh@np.array(dv)).tolist()); l=L_('cara',c,tuple(d),(.55,.55),col,en); l.parent=e
    k=bpy.data.collections.new('Figura'); bpy.context.scene.collection.children.link(k)
    for o in obs: k.objects.link(o)
    l.light_linking.receiver_collection=k; l.light_linking.blocker_collection=k; return l
def subida():
    MOJ.update(rad=3.4,n=9); camino.melena3=melena_moj; I=relampago.cambia(camino._subida(),relampago.SUBIDA); B=bpy.data.objects; mechones(B['Barba'],4,1.6,(.0065,.0036,.0026),(.070,.036,.021)); o=[B[k] for k in('Melena','Corona') if k in B]
    luz_cara(B['Cab'],[B[k] for k in('Melena','Barba','Corona','Espinas','Cuerpo','Tunica') if k in B])
    def torso(): # de las manos a la cadera: madera, túnica y brazos al doble de resolución
        H=camino.JC.c.H; return [Vector(H[k]) for k in('wrist.L','wrist.R','finger3-3.L','finger3-3.R','finger1-3.L','finger1-3.R','upperleg01.L','upperleg01.R','upperarm01.L','upperarm01.R')]
    I['detalle']=lambda f:(bpy.context.view_layer.update(),_sin_solape([zona(torso()+(ca:=sum((_p(x) for x in o),[])),2,10),zona(ca,3)]))[1]; return I
JJ={}; _cv=cruz2._calvario2
def _cv2(*a,**k): j=_cv(*a,**k); JJ['j']=j; return j
def cruz():
    MOJ.update(rad=2.3,n=12); cruz2.melena3=melena_moj; cruz2._calvario2=_cv2; I=relampago.cambia(cruz2.cruz(),relampago.CRUZ); j=JJ['j']; import mano_cruz; mano_cruz.pon(j); mechones(bpy.data.objects['Barba'],4,1.4,(.0065,.0036,.0026),(.070,.036,.021)); bpy.context.view_layer.update(); B=bpy.data.objects
    u0=I['up']; I['up']=lambda f:(u0(f),j.cae(f)); ca=_p(j.pel); cu=_p(j.o); do=sum((_p(o) for o in B if o.parent and o.parent.name.startswith('D_') and o.type in('MESH','CURVES')),[])
    I['detalle']=lambda f:_sin_solape([zona(cu,2),zona(do,2),zona(ca,4)] if f>=112 else [zona(ca,2)] if f>=36 else [zona([Vector(j.punto)+Vector((x,0,z)) for x in(-.047,.047) for z in(-.062,.034)],2)]); return I
def charco(): MOJ.update(rad=3.4,n=9); cruz2.melena3=melena_moj; cruz2._calvario2=_cv2; return cruz2.charco()
escenas.subida=subida; escenas.cruz=cruz; escenas.charco=charco
