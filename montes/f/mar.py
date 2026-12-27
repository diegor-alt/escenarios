# Ondas de agua reales con Blender (modificador Ocean): guarda la inclinación de la superficie en cada fotograma
import bpy,numpy as np,sys
FPS,N,PRE,L=30,450,96,24.; bpy.ops.wm.read_factory_settings(use_empty=True); me=bpy.data.meshes.new('a'); ob=bpy.data.objects.new('a',me); bpy.context.scene.collection.objects.link(ob); m=ob.modifiers.new('o','OCEAN')
m.geometry_mode='GENERATE'; m.resolution=16; m.viewport_resolution=16; m.spatial_size=int(L); m.size=1; m.wind_velocity=3.; m.wave_scale=.02; m.wave_scale_min=.12; m.choppiness=0; m.wave_alignment=.35; m.wave_direction=np.radians(245); m.damping=.4; m.depth=30; m.random_seed=7
S=np.empty((PRE+N,2,256,256),np.float32); h=L/256
for k in range(PRE+N):
    m.time=20+(k-PRE)/FPS*.85; d=bpy.context.evaluated_depsgraph_get(); d.update(); e=ob.evaluated_get(d); M=e.to_mesh(); c=np.empty(len(M.vertices)*3,np.float32); M.vertices.foreach_get('co',c); c=c.reshape(257,257,3); e.to_mesh_clear()
    if k==0: print('x varía en eje',int(np.abs(np.diff(c[:,:,0],axis=1)).mean()>np.abs(np.diff(c[:,:,0],axis=0)).mean()),'periódico',np.abs(c[0,:,2]-c[-1,:,2]).max()/c[:,:,2].std())
    z=c[:-1,:-1,2]; S[k,0]=(np.roll(z,-1,1)-np.roll(z,1,1))/(2*h); S[k,1]=(np.roll(z,-1,0)-np.roll(z,1,0))/(2*h)
S/=S.std(); np.save('/home/user/montes/f/mar.npy',S.astype(np.float16)); print('mar listo',S.shape,'salto rms entre fotogramas',np.diff(S[:60],axis=0).std().round(3))
