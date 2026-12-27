# Mira la cabeza con luz de verdad (Cycles): python ver.py malla.npz salida.jpg material vistas ancho muestras
import bpy,numpy as np,sys,math,cv2,time
F,O,MAT,VI,W,SP=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4].split(','),int(sys.argv[5]),int(sys.argv[6])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;d=np.load(F);P=d['P'];nu,nv=P.shape[:2]
me=bpy.data.meshes.new('c');V=P.reshape(-1,3);V=np.stack([V[:,0],-V[:,2],V[:,1]],1) # a ejes de Blender: hocico hacia -y
i=np.arange(nu-1)[:,None]*nv;j=np.arange(nv)[None];a=(i+j);b=(i+(j+1)%nv);Fz=np.stack([a,b,b+nv,a+nv],-1).reshape(-1,4)
me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype('f4').ravel());me.loops.add(Fz.size);me.loops.foreach_set('vertex_index',Fz.ravel().astype('i4'));me.polygons.add(len(Fz));me.polygons.foreach_set('loop_start',np.arange(0,Fz.size,4,dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(Fz),4,'i4'));me.polygons.foreach_set('use_smooth',np.ones(len(Fz),bool));me.update();me.validate()
at=me.color_attributes.new('dat','FLOAT_COLOR','POINT');cv=np.stack([np.clip(d['D']/.010,0,1),d['azar'],d['ojo'],np.ones_like(d['ojo'])],-1).reshape(-1,4);at.data.foreach_set('color',cv.astype('f4').ravel())
o=bpy.data.objects.new('c',me);sc.collection.objects.link(o)
def nodo(m):
    m.use_nodes=True;nt=m.node_tree;return nt,nt.nodes['Principled BSDF'],lambda t,**k:(lambda n:[setattr(n,a,b) for a,b in k.items()] and n or n)(nt.nodes.new(t))
m=bpy.data.materials.new('piel');nt,bs,N=nodo(m);L=nt.links.new;A=N('ShaderNodeVertexColor',layer_name='dat');sp=N('ShaderNodeSeparateColor');L(A.outputs[0],sp.inputs[0])
rp=N('ShaderNodeValToRGB');L(sp.outputs[0],rp.inputs[0]);e=rp.color_ramp.elements
if MAT=='negra':
    e[0].color=(.0018,.0016,.0014,1);e[1].color=(.0085,.0080,.0078,1);e[1].position=.45;x=rp.color_ramp.elements.new(.16);x.color=(.030,.026,.022,1);bs.inputs['Roughness'].default_value=.36;bs.inputs['Coat Weight'].default_value=.35;bs.inputs['Coat Roughness'].default_value=.16;bs.inputs['Specular IOR Level'].default_value=.62
if MAT=='oro':
    e[0].color=(.045,.016,.005,1);e[1].color=(.93,.56,.24,1);e[1].position=.35;bs.inputs['Metallic'].default_value=1;bs.inputs['Roughness'].default_value=.22
if MAT=='marmol':
    e[0].color=(.42,.40,.37,1);e[1].color=(.86,.85,.82,1);e[1].position=.4;bs.inputs['Roughness'].default_value=.32;bs.inputs['Subsurface Weight'].default_value=.25;bs.inputs['Subsurface Radius'].default_value=(.02,.018,.015)
if MAT=='yeso': e[0].color=e[1].color=(.5,.5,.5,1);bs.inputs['Roughness'].default_value=.6
L(rp.outputs[0],bs.inputs['Base Color']);me.materials.append(m)
for cx,cy,cz,nx,ny,nz,r in d['ojos']:
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=64,radius=r,location=(cx,-cz,cy));q=bpy.context.object;bpy.ops.object.shade_smooth()
    # iris: anillos por ángulo con el eje de la mirada; pupila vertical
    k=bpy.data.materials.new('ojo');nt,bs,N=nodo(k);L=nt.links.new;g=N('ShaderNodeNewGeometry');n=np.array([nx,ny,nz])*.72+np.array([0,.0,.60]);n/=np.linalg.norm(n);u=np.cross([0,1,0],n);u/=np.linalg.norm(u);w=np.cross(n,u);b3=lambda a:(a[0],-a[2],a[1])
    def dot(a):
        x=N('ShaderNodeVectorMath',operation='DOT_PRODUCT');L(g.outputs['Normal'],x.inputs[0]);x.inputs[1].default_value=b3(a);return x.outputs['Value']
    def mt(op,a,b=0,c=0):
        x=N('ShaderNodeMath',operation=op)
        for i,y in enumerate((a,b,c)):
            if isinstance(y,(int,float)): x.inputs[i].default_value=y
            else: L(y,x.inputs[i])
        return x.outputs[0]
    a,bb,c=dot(u),dot(w),dot(n);R=mt('SQRT',mt('ADD',mt('MULTIPLY',a,a),mt('MULTIPLY',bb,bb)));pu=mt('SQRT',mt('ADD',mt('POWER',mt('DIVIDE',a,.13),2),mt('POWER',mt('DIVIDE',bb,.80),2)));an=mt('ARCTAN2',bb,a);no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=9;no.inputs['Detail'].default_value=5;co=N('ShaderNodeCombineXYZ');L(mt('MULTIPLY',an,3.),co.inputs[0]);L(mt('MULTIPLY',R,.6),co.inputs[1]);L(co.outputs[0],no.inputs['Vector'])
    fr=N('ShaderNodeValToRGB');L(mt('ADD',mt('MULTIPLY',R,.75),mt('MULTIPLY',mt('SUBTRACT',no.outputs[0],.5),.9)),fr.inputs[0]);E=fr.color_ramp.elements;E[0].color=(.55,.95,.18,1);E[1].color=(.004,.05,.012,1);E[1].position=.80;x=E.new(.34);x.color=(.09,.55,.10,1)
    mx=N('ShaderNodeMix',data_type='RGBA');fa=N('ShaderNodeMapRange');L(pu,fa.inputs[0]);fa.inputs[1].default_value=.88;fa.inputs[2].default_value=1.05;L(fa.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=(.0005,.0005,.0005,1);L(fr.outputs[0],mx.inputs[7]);L(mx.outputs[2],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.25;bs.inputs['Coat Weight'].default_value=1;bs.inputs['Coat Roughness'].default_value=.01;L(mx.outputs[2],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.16;q.data.materials.append(k)
def luz(p,t,e,s,c=(1,1,1),s2=None):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.color=c;l.shape='RECTANGLE';l.size=s;l.size_y=s2 or s;b=bpy.data.objects.new('l',l);b.location=p;sc.collection.objects.link(b);import mathutils;b.rotation_euler=(mathutils.Vector(t)-mathutils.Vector(p)).to_track_quat('-Z','Y').to_euler()
C=(0,-.5,0);luz((-1.5,-2.3,2.2),C,60,1.1,s2=1.6);luz((1.9,-.1,.8),C,55,.6,(.25,1,.55),1.6);luz((-2.0,.4,.3),C,26,.5,(.35,1,.6),1.6);luz((.5,-2.6,-1.2),C,7,1.6);luz((0,.8,2.6),C,30,2.2,s2=.5)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.018,.015,1)
cam=bpy.data.objects.new('k',bpy.data.cameras.new('k'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.lens=105;import mathutils
VS={'fr':((0,-4.2,.55),(0,-.55,.0)),'tq':((-2.3,-3.5,.95),(0,-.5,.0)),'la':((-4.1,-.55,.3),(0,-.52,.0)),'ar':((0,-.55,4.2),(0,-.5,0)),'ce':((-1.05,-2.6,.55),(-.02,-.66,.03)),'g2':((-1.9,-3.0,1.7),(0,-.5,0)),'r1':((-.35,-3.3,.62),(0,-.62,-.01)),'r2':((1.75,-2.5,1.25),(.0,-.52,.0))}
r=sc.render;r.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=SP;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;r.resolution_x=r.resolution_y=W;r.threads_mode='FIXED';r.threads=4;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';r.image_settings.file_format='PNG';r.use_persistent_data=True;im=[]
for v in VI:
    p,t=VS[v];cam.location=p;cam.rotation_euler=(mathutils.Vector(t)-mathutils.Vector(p)).to_track_quat('-Z','Y').to_euler();r.filepath='/tmp/claude-0/s/805329790446/scratchpad/ver_t.png';t0=time.time();bpy.ops.render.render(write_still=True);print(v,round(time.time()-t0,1));im.append(cv2.imread(r.filepath))
n=len(im);c=min(n,3);im+= [im[0]*0]*((-n)%c);cv2.imwrite(O,np.vstack([np.hstack(im[k:k+c]) for k in range(0,len(im),c)]),[1,90])
