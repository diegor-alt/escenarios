# portadas.py: las tres portadas (una imagen fija por vídeo)
from cosas import *
from h1 import *
import h2, reparto as R3
from h2 import FM, VENG
def k1(t,i): # el último, parte 1
    E=Escena(); suelo(E,solo=1); mats(E); n=3; L=dict(F1); L.update(raiz=v3(0,.98,0),cab=(-3,-6,3),boca='seria',cejas=(.25,.55),parp=.20,mira=(0,.05),mundo=1,manoD=v3(-.05,1.21,.58),manoI=v3(.13,1.18,.56),codoD=v3(-.62,.98,.32),codoI=v3(.68,.98,.32),punI='agarra',punD='agarra')
    el(E,L,VIEJA,F1,cinta=ROJO,sitio=(0,0,.05),rumbo=0); camiseta(E,T(.04,1.01,.61)@RX(-6),z=.80)
    c=camx(v3(.0,1.46,2.85),(.0,1.56,0),40); f=telonh('h_tie',c,.44,1.24,3.,.74); f=pinta(E,c,f,n,luz=(-.40,.75,.65),contra=(.9,.4,-.35),centro=(0,1.2,.3),radio=1.4,rimc='#7fd0ff')
    p=Papel(); c2=p.c; letras(c2,'EL ÚLTIMO',540,430,205,rot=-4,col='#ffcf4a'); letras(c2,'PARTE 1',540,1690,140,rot=-3); f=p.sobre(f); return final(f,i)
k1.dur=1.
def k2(t,i): # te elijo a ti, parte 2
    E=Escena(); suelo(E,solo=1); mats(E); n=3; L=dict(FM); L.update(raiz=v3(0,.98,0),cab=(-4,10,-5),boca='sonrisa',cejas=(.6,.1),parp=.14,mira=(.35,.0),brI=(18,16,0,40),brD=(12,14,0,34),punI='abierta',punD='puno')
    el(E,L,VENG,FM,cinta=ROJO,sitio=(-.25,0,0),rumbo=10); ella(E,dict(raiz=v3(0,.95,0),cab=(-3,-12,8),boca='sonrisa',cejas=(.6,-.1),parp=.16,mira=(-.35,.05),aire=(.10,.03),brI=(12,12,0,34),brD=(14,10,0,30),punI='abierta',punD='abierta'),sitio=(.27,0,.03),rumbo=-12)
    c=camx(v3(.0,1.50,2.85),(.0,1.70,0),40); f=contraluz(E,c,telonh('h_pas',c,.5245,1.10,1.6,1.02),n,luz=(-.35,.75,.60),contra=(.35,.55,-.85),sol=(.02,.36,-1.),gan=(.94,.97,1.),centro=(0,1.2,.1),radio=1.4,rimc='#ffb45a'); p=Papel(); c2=p.c
    letras(c2,'TE ELIJO',540,385,200,rot=-4,col='#ffcf4a'); letras(c2,'A TI',540,565,200,rot=-4,col='#ffcf4a'); letras(c2,'PARTE 2',540,1690,140,rot=-3); amores(c2,.9,0.,560,640,4,3) if False else None; f=p.sobre(f); return final(f,i,tono=(.94,1.,1.05))
k2.dur=1.
def k3(t,i): # algo estable
    E=Escena(); n=3; R3.leo(E,dict(raiz=v3(0,.98,0),cab=(-4,8,-5),boca='sonrisa',cejas=(.6,.1),parp=.14,mira=(.2,.05),brI=(20,16,0,42),brD=(12,12,0,34),punI='abierta',punD='puno'),R3.LEOB,sitio=(-.27,0,.10),rumbo=10); R3.sara(E,dict(raiz=v3(0,.95,0),cab=(-3,-10,8),boca='sonrisa',cejas=(.6,-.1),parp=.16,mira=(-.3,.05),brI=(12,12,0,34),brD=(14,10,0,30),punI='abierta',punD='abierta'),R3.SARAB,sitio=(.27,0,.12),rumbo=-12)
    c=camx(v3(.0,1.55,2.86),(.0,1.585,0),40); f=telonh('n_cas',c,R3.HZ['n_cas'],1.10,2.0,1.02); f1=pinta(E,c,f,n,luz=(.40,.80,.55),contra=(-.7,.6,-.7),centro=(0,1.2,.3),radio=1.4)
    import n2 as N2; f2=degr('#3a9a9a','#0f3036',pos=.80); x0,y0,an=543,1800,1068; f=N2.vinetas(f1,f2,1395,1290); f=sompol(f,[(x0+a*an,y0-b*an) for a,b in N2.SGLE],.45,34); f=sompol(f,[(x0+a*an,y0-b*an) for a,b in N2.SGLE],.70,10); f=R3.pega(f,'gle',x0,y0,an); p=Papel(); c2=p.c
    letras(c2,'ALGO',540,300,205,rot=-4,col='#ffcf4a'); letras(c2,'ESTABLE',540,485,205,rot=-4,col='#ffcf4a'); f=p.sobre(f); return final(f,i,tono=(.97,1.,1.03))
k3.dur=1.
