# la Última Cena con la melena por mechones y pasada de detalle en rostro, manos y pan
import cena_luna as CL; from cena_luna import *; import cabello,retoque; from cabello import mechones,luce,melena_suelta
_jc=CL.melena_jc
def jc3(vm,s,guias,hijos,largo):
    def base(q):
        g={}
        def vm2(z,*a,**k): vm(z,*a,**k); g['g']=z.g.copy()
        _jc(vm2,q,guias,hijos,largo); return g['g'] # la de antes gasta los mismos números al azar: barba y piel no cambian
    return melena_suelta(s,base,largo,(.0115,.0072,.0050),(.128,.076,.047),(.95,.70,.48),.14,.72,8.)
def cena3():
    CL.melena_jc=jc3; I=CL.cena(); CL.melena_jc=_jc; B=bpy.data.objects; mechones(B['Barba'],4,1.7,(.010,.0062,.0045),(.085,.050,.031)); bpy.context.view_layer.update()
    me=B['Melena']; P=np.empty(len(me.data.points)*3,np.float32); me.data.points.foreach_get('position',P); P=P.reshape(-1,3); a,b=P.min(0),P.max(0); M=me.matrix_world.copy(); K=[M@Vector((x,y,z)) for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])]
    p,d=CL.MANOS[0]; p=Vector(p); H=[p+Vector((x*(d+.085),0,z*(d+.030))) for x in(-1,1) for z in(-1,1)]
    def zonas(f):
        Z=[]
        for q,km in((K,3),(H,2)):
            c=retoque.caja(q,4)
            if c is None: continue
            w=max(c[1]-c[0],c[3]-c[2]); k=min(km,3 if w<430 else 2 if w<820 else 1)
            if k>1: Z.append((c,k,{3:4,2:5}[k]))
        return Z
    I['detalle']=zonas; return I
