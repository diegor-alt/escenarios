# cuello.py: en qué escenas y momentos la cabeza va muy echada hacia atrás (donde asomaba el cuello)
import sys; sys.path.insert(0,'/home/user/gimnasio/m')
import os; os.environ['ANCHO']='90'; os.environ['SS']='1'
import cuerpo,estudio,escena0
from rodar import ORD
import importlib,numpy as np
orig=cuerpo.persona; REG=[]
def espia(*a,**k):
    r=orig(*a,**k); return r
# se mide dentro de persona leyendo q['cab'] a través de un gancho en RX
import math
G=cuerpo.__dict__; m0=G['math']
class M:
    def __getattr__(s,n): return getattr(m0,n)
    def radians(s,x):
        REG.append(float(x)); return m0.radians(x)
G['math']=M()
for mod,s in ORD:
    F=getattr(importlib.import_module(mod),s); d=F.dur; o=[]
    for t in np.arange(.05,d,.2):
        REG.clear()
        try: F(float(t),int(round(t*30)))
        except Exception as e: o.append((round(float(t),2),'ERR '+str(e)[:40])); continue
        mi=min([x for x in REG if x<=0] or [0]); 
        if mi<-9: o.append((round(float(t),2),round(mi)))
    print(s,o,flush=True)
