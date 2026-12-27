import sys,time,cv2,numpy as np; from motor import *; import escenas
n,W,ts=sys.argv[1],int(sys.argv[2]),[float(x) for x in sys.argv[3].split(',')]; f,sh,d=escenas.ESC[n]; m=M(sh,W,W*16//9)
if hasattr(escenas,'prep'): escenas.prep(m,n)
r=[]
for t in ts: a=time.time(); x=m.pinta(f(t))[...,:3]; y=x; x=y*1.0; x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14); r.append((np.clip(x,0,1)**(1/2.2)*255)[...,::-1]); print(t,round(time.time()-a,2),flush=True)
k=int(sys.argv[4]) if len(sys.argv)>4 else len(r); cv2.imwrite(f'prueba/{n}.jpg',np.vstack([np.hstack(r[i:i+k]) for i in range(0,len(r),k)]),[1,92])
