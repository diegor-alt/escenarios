import sys,importlib.util,numpy as np,cv2
sys.argv=['quieto.py','4','x','0']; sp=importlib.util.spec_from_file_location('m','/home/user/montes/f/quieto.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
w=np.pad(m.perf,((m.r0,m.H-m.r1),(0,0)))/3.7/m.E; I=m.B0*.45; I[...,2]+=140*w; cv2.imwrite('/home/user/montes/v.jpg',I[300:960].clip(0,255).astype(np.uint8),[1,90])
X=[];Y=[]
for k in range(0,450,15): _,a,b=m.cuadro(k,True); X.append(a[::3,::3]); Y.append(b[::3,::3])
X=np.stack(X); print('estirón máx x %.2f y %.2f'%(np.abs(np.diff(X,axis=2)).max()/3,np.abs(np.diff(X,axis=1)).max()/3),'p99.9 %.2f'%(np.percentile(np.abs(np.diff(X,axis=2)),99.9)/3),'rms en puntas a escala móvil %.2f máx %.1f'%(np.sqrt((X.std(0)[w[m.r0:m.r1:3,::3][:X.shape[1]]>.6]**2).mean())/m.E,np.abs(X).max()/m.E))
