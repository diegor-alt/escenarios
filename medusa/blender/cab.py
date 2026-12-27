# Lee la Atenea escaneada, aísla la cabeza y guarda vértices/uv para analizarla
import bpy,numpy as np
from mathutils import Matrix
D='/home/user/keijiro/threedscans/Assets/ThreeDScans/Athena/Athena'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=D+'.fbx'); o=[o for o in bpy.context.scene.objects if o.type=='MESH'][0]; me=o.data; me.transform(o.matrix_world); me.update()
V=np.array([v.co[:] for v in me.vertices]); lo,hi=V.min(0),V.max(0); V=(V-[0,0,lo[2]])/(hi[2]-lo[2]); me.calc_loop_triangles(); T=np.array([t.vertices[:] for t in me.loop_triangles]); L=np.array([t.loops[:] for t in me.loop_triangles]); uv=np.array([u.uv[:] for u in me.uv_layers[0].data]); np.savez('atenea.npz',V=V,T=T,UV=uv[L])
for a,b in((.72,.76),(.76,.80),(.80,.82),(.82,.84),(.84,.86),(.86,.88),(.88,.90),(.90,.92),(.92,.94),(.94,.96),(.96,1.01)): m=(V[:,2]>=a)&(V[:,2]<b); q=V[m]; print(a,m.sum(),'x',q[:,0].min().round(3),q[:,0].max().round(3),'y',q[:,1].min().round(3),q[:,1].max().round(3))
