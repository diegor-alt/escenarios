import sys,time,numpy as np,escenas as E
from motor import M
n=sys.argv[1]; f,sh,d=E.ESC[n]; m=M(sh,1080,1920); E.prep(m,n); m.pinta(f(0.)); 
for t in map(float,sys.argv[2:]): a=time.time(); m.pinta(f(t)); print(n,t,round(time.time()-a,2),flush=True)
