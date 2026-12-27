# oclusión (cuánta luz llega a cada punto) horneada con Blender sobre la escultura completa
import bpy,numpy as np,time
S='/tmp/claude-0/s/805329790446/scratchpad/';t0=time.time();d=np.load(S+'horno.npz');P=d['P'][::2,::2];nu,nv=P.shape[:2];bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
P=np.concatenate([P,P[:,:1]],1);nv+=1;V=P.reshape(-1,3);a=(np.arange(nu-1)[:,None]*nv+np.arange(nv-1)[None]);F=np.stack([a,a+1,a+nv+1,a+nv],-1).reshape(-1,4)
me=bpy.data.meshes.new('c');me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype('f4').ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype('i4'));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(F),4,'i4'));me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
uv=me.uv_layers.new(name='u');vi=F.ravel();U=np.stack([(vi%nv)/(nv-1),(vi//nv)/(nu-1)],-1);uv.data.foreach_set('uv',U.astype('f4').ravel());me.update()
o=bpy.data.objects.new('c',me);sc.collection.objects.link(o);m=bpy.data.materials.new('m');m.use_nodes=True;im=bpy.data.images.new('ao',1024,1024,float_buffer=True);n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n;me.materials.append(m)
for q in d['ojos']: bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=q[6]*.985,location=q[:3])
w=bpy.data.worlds.new('w');sc.world=w;w.light_settings.distance=.30;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;sc.render.engine='CYCLES';sc.cycles.samples=40;sc.render.threads_mode='FIXED';sc.render.threads=4
bpy.ops.object.bake(type='AO',margin=2,use_clear=True);a=np.array(im.pixels[:],'f4').reshape(1024,1024,4)[...,0];np.save(S+'ao.npy',a);print('AO',a.min(),a.mean(),a.max(),round(time.time()-t0,1))
