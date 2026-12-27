# parche.py: viste las escenas del primer vídeo con la ropa Gymshark
import e1,e2,e3,e4,e5
from moda import *
def _al(c,x,y,r,col=CREMA,letra=True,cl_=None): tiburon(c,x-r*.86,y-r*.72,r*1.72,col); (lambda f,s:c.drawString(s,x-f.measureText(s)/2,y+r*1.12,f,pin(col)))(fuente('londrina',r*.44),'GYMSHARK') if letra else None
e1.TIT=False
for m in (e1,e2,e3,e4,e5):
    m.logo=lambda col=CREMA:gs(col); m.aleta=_al; m.R1=dict(VIEJA); m.R3=dict(m.R3,csup='#c4302b') if hasattr(m,'R3') else None; m.R4=dict(STRI)
# el suelo pintado del propio fondo (con la sombra de la gente encima) en vez de un suelo liso, con el horizonte cuadrado con la cámara
import estudio as _es, escena0 as _e0
HB=dict(b1=.55,b2=.52,b4=.62,b5=.66,b6=.60,b7=.55,b8=.58)
_uc=[None]
def _cam(*a,**k): _uc[0]=_es.camx(*a,**k); return _uc[0]
def _telon(n,cx=.5,cy=.5,z=1.,des=3.,osc=1.,tinte=None,rot=0.):
    if n=='b1': return _es.telon(n,cx,.565,max(z,1.17),des*.8,osc,tinte,rot) # gimnasio: que se vea su suelo bajo los pies
    return _es.telonh(n,_uc[0],HB[n],z,des*.8,osc*(1.16 if n=='b4' else 1.),tinte,cx=cx) if n in HB and _uc[0] is not None else _es.telon(n,cx,cy,z,des,osc,tinte,rot)
def _suelo(E,y=0.,m='suelo',solo=0,s=30.): return _e0.suelo(E,y,m,1,s)
for m in (e1,e2,e3,e4,e5): m.camx=_cam; m.telon=_telon; m.suelo=_suelo
_L1=e3.logo
e3.CA9[0]=(dict(VENG),)+e3.CA9[0][1:]
e3.CA9[4]=(dict(STRI,csup='#e8e4da',inf='#1b1d24'),)+e3.CA9[4][1:]
from e1 import *
from e2 import s05,s06,s07
from e3 import s08,s09
from e4 import s10,s11
from e5 import s12,s13,s14,s15,s16,s17
