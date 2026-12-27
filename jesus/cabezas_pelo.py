# melena nueva para cualquier escena (Jesús y ladrones) y cuero cabelludo mate
import corona2; from corona2 import *; from corona2 import _m
PELOS=[]
def melena3(s,guias=1500,hijos=22,**k):
    if k.get('largo')==.12: _m(s,guias,hijos,**k); viejo=s.rg; s.rg=np.random.default_rng(41+guias); bpy.data.objects.remove(s.pel); _m(s,1650,12,largo=.155); s.rg=viejo
    else: melena2(s,guias,hijos,**k)
    PELOS.append(s.pel); return s.pel
def mate():
    for m in bpy.data.materials:
        if not m.name.startswith('Piel') or not m.node_tree: continue
        nt=m.node_tree; L=nt.links.new; b=nt.nodes['Principled BSDF']; ve=nd(nt,'Attribute',attribute_name='vello').outputs['Fac']; no=math_(nt,'SUBTRACT',1.,ramp(nt,ve,.05,.75)); c0=b.inputs['Coat Weight'].default_value
        cb=b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else tuple(b.inputs['Base Color'].default_value)[:3]; L(mezcla(nt,ramp(nt,ve,.62,.90,0,.93),cb,(.016,.008,.005)),b.inputs['Base Color']) # cuero oscuro: entre los mechones se ve pelo, no piel
        if not b.inputs['Coat Weight'].is_linked: L(math_(nt,'MULTIPLY',no,c0),b.inputs['Coat Weight'])
        if not b.inputs['Specular IOR Level'].is_linked: L(math_(nt,'MULTIPLY',no,.5),b.inputs['Specular IOR Level'])
