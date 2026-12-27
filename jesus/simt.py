# python simt.py s0|s1|..|carga  -> tela en caché
from tunica import *; import sys
q=sys.argv[1]; bpy.ops.wm.read_factory_settings(use_empty=True); c=Cuerpo(FORMA)
if q[0]=='s':
    P=poses.sentado(int(q[1]))
    for s in 'LR': dedos(c,P,s,(14,20,14))
    T,F,pin=simula_tunica(c,[(P,(0,0,-.40))],40,26)
elif q=='r':
    P=poses.resucitado()
    for s in 'LR': gira_palma(c,P,s,(0,-1,.1)); dedos(c,P,s,(10,12,10))
    T,F,pin=simula_tunica(c,[(P,(0,0,0))],30,30)
else:
    N=61
    def raiz(u): # el pie derecho (de apoyo) queda clavado en el suelo
        if u==0: c.pose(poses.carga(0)); raiz.a=c.H['foot.R'].copy()
        c.pose(poses.carga(u)); d=raiz.a-c.H['foot.R']; return (d[0],d[1],d[2])
    S=[(poses.carga(i/(N-1)),raiz(i/(N-1))) for i in range(N)]; T,F,pin=simula_tunica(c,S,40,24); np.save('raiz.npy',np.array([r for _,r in S]))
np.savez(f'tela_{q}.npz',t=np.array(T,np.float32),f=np.array(F),pin=pin); print('OK',q)
