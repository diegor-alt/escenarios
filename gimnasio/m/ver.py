import os,sys; os.environ.setdefault('ANCHO','324'); os.environ.setdefault('SS','1.3')
import importlib; sys.path.insert(0,'/home/user/gimnasio/m'); from multiprocessing import Pool
mod,fn,n=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 12; a=float(sys.argv[4]) if len(sys.argv)>4 else 0.; b=float(sys.argv[5]) if len(sys.argv)>5 else None
M=importlib.import_module(mod); F=getattr(M,fn); D=b or F.dur
def u(t): return F(t,int(round(t*30)))
if __name__=='__main__':
    import numpy as np,cv2,time; t0=time.time(); ts=[a+(D-a)*(k+.5)/n for k in range(n)]
    with Pool(4) as p: I=p.map(u,ts,1)
    for x,t in zip(I,ts): cv2.putText(x,'%.2f'%t,(6,16),0,.5,(255,255,255),1,cv2.LINE_AA)
    c=int(os.environ.get('COLS','6')); 
    while len(I)%c: I.append(np.zeros_like(I[0]))
    cv2.imwrite('/tmp/claude-0/s/805329790446/scratchpad/rev/ver.png',np.vstack([np.hstack(I[k:k+c]) for k in range(0,len(I),c)])); print(round(time.time()-t0,1),'s')
