import bpy,numpy as np,time
bpy.ops.wm.read_factory_settings(use_empty=True); me=bpy.data.meshes.new('a'); ob=bpy.data.objects.new('a',me); bpy.context.scene.collection.objects.link(ob); m=ob.modifiers.new('o','OCEAN')
m.geometry_mode='GENERATE'; m.resolution=16; m.viewport_resolution=16; m.spatial_size=24; m.size=1; m.wind_velocity=2.2; m.wave_scale=.02; m.wave_scale_min=.05; m.choppiness=0; m.wave_alignment=.3; m.random_seed=3; t=time.time()
for k in range(4):
    m.time=k/30; d=bpy.context.evaluated_depsgraph_get(); d.update(); e=ob.evaluated_get(d); M=e.to_mesh(); n=len(M.vertices); c=np.empty(n*3,np.float32); M.vertices.foreach_get('co',c); c=c.reshape(-1,3); s=int(n**.5); z=c[:,2].reshape(s,s); e.to_mesh_clear(); print(bpy.app.version_string,s,'lado',round(np.ptp(c[:,0]),2),'m altura rms',z.std().round(5),'pend',np.gradient(z,np.ptp(c[:,0])/(s-1))[0].std().round(5),round(time.time()-t,2),'s',flush=True)
