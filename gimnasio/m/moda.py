# moda.py: ropa Gymshark, la novia y los demás personajes de la historia
from e5 import *
from e2 import _lg
from cuerpo import nino,agranda
AZGS='#59c3e6'; ONIX='#4a4d52'; VERDE='#1f5040'
def tiburon(c,x,y,w,col): # el logo de la ropa: hocico, ojo y dientes. x,y = esquina de arriba; w = ancho
    p=skia.Path(); P=[(0,0),(1,0),(.346,.74),(0,.60),(.17,.654),(.18,.61),(.22,.648),(.245,.605),(.287,.643),(.312,.605),(.345,.632),(.71,.135)]; p.addPoly([skia.Point(x+a*w,y+b*w) for a,b in P],True); c.drawPath(p,pin(col)); p=skia.Path(); p.addPoly([skia.Point(x+a*w,y+b*w) for a,b in ((.10,.205),(.38,.254),(.26,.292),(.17,.265))],True); c.drawPath(p,pin(col))
def gs(col=CREMA):
    k='gs'+col
    if k not in _lg: _lg[k]=tx(256,256,lambda c:tiburon(c,22,50,212,col))
    return _lg[k]
def gsm(col=CREMA): # con el nombre
    k='gsm'+col
    if k not in _lg:
        def f(c): tiburon(c,168,20,176,col); fo=fuente('londrina',104); s='GYMSHARK'; c.save(); w=fo.measureText(s); c.translate(256,0); c.scale(1.16,1); c.drawString(s,-w/2,248,fo,pin(col)); c.restore()
        _lg[k]=tx(512,280,f)
    return _lg[k]
def marca(ro,col=CREMA,x=0.,y=.062,t=.046): return dict(ro,logo=gs(col),logon='gs'+col,logop=(x,y,t))
# ropa del protagonista
VIEJA=dict(sup='camiseta',csup='#8d9198',manga=.52,inf='#3a4152',zap='#6f747c')
VENG=marca(dict(sup='ajustada',csup=ONIX,manga=.50,inf='#17181c',zap='#e8e4da',ribete=AZGS,largo=.66),AZGS,0.,.075,.044) # la de la foto: gris ónix y azul
VENGX=dict(VENG,gorro='#17181b',cascos='#8f949b',logog=gs(AZGS),logogn='gsaz')
TIRA=marca(dict(sup='tirantes',csup='#23252c',inf='#1b1d24',zap='#e8e4da'),CREMA,0.,.035,.046); STRI=marca(dict(sup='stringer',csup='#1f2126',inf='#1b1d24',zap='#e8e4da'),CREMA,0.,-.02,.044); ROJA=marca(dict(sup='tirantes',csup='#c4302b',inf='#23262e',zap='#e8e4da'),CREMA,0.,.035,.046)
# ella: rubia, deportiva, conjunto verde
FE=dict(fem=1.,mus=.16,defi=.18,gordo=0.,cuello=.98,mand=0.); ELLA=dict(piel='ella',pelo='melena',cpelo='#d2a052',nombre='ella'); RE=marca(dict(sup='sujeta',csup=VERDE,mallas=VERDE,inf=None,bajo=.318,zap='#dfe0dc',suela='#f4f1e8',acento='#b9bdc0',cal='#f6f4ee',marca=.2),'#ffffff',.070,.075,.026)
PIELES['ella']=dict(luz='#f0ad82',medio='#d98a62',sombra='#9c5540',hondo='#4b1f18',brillo='#fdd6b2')
def ella(E,d,ropa=None,**k): q=dict(FE); q.update(d); a=dict(ELLA); a.update(k); return actor(E,q,dict(ropa or RE,iris='#4f8f7d'),**a)
def el(E,d,ropa,F,cinta=None,**k): q=dict(F); q.update(d); return actor(E,q,ropa,cinta=cinta,**k)
