import sys; sys.path.insert(0,'/home/user/gimnasio/m'); import os; os.environ.setdefault('ANCHO','480'); os.environ.setdefault('SS','1.25')
from cosas import *
def toma(f,ojo,mira,fov,bg=('#4c8482','#17343a')): E=Escena(); suelo(E); f(E); c=camx(ojo,mira,fov); return final(pinta(E,c,degr(*bg),0),0)
b=dict(raiz=v3(0,.98,0),boca='sonrisita',cejas=(.3,0),parp=.22,brI=(10,6,0,22),brD=(10,6,0,22),punI='abierta',punD='abierta')
def fila(E): [crio(E,j,dict(b,boca='sonrisa'),(-.78+.50*j,0,-.35),0) for j in range(4)]; el_nino(E,b,extra=lambda w:gorrof(E,w['cab']))
def cosasv(E): mats(E); camiseta(E,T(-.35,1.55,0)); tarta(E,.35,1.0,.2); flores(E,T(-.25,.85,.3)); flores(E,T(.05,.85,.3),1.); martillo(E,T(.35,.7,.3)@RZ(-60)); globo(E,.45,1.75,0,'#d8352c'); nota(E,T(-.45,.55,.3),'DÍA 366'); tablilla(E,T(0,.45,.4),lambda c:c.drawRect(skia.Rect.MakeWH(100,100),pin('#cf2f2b')))
G=[lambda:toma(fila,(0,.95,3.7),(0,.72,0),36),lambda:toma(lambda E:abuela(E,b,rumbo=20),(0,1.2,3.6),(0,.95,0),34),lambda:toma(lambda E:viejo(E,b,rumbo=-20),(0,1.2,3.6),(0,.95,0),34),lambda:toma(lambda E:medica(E,b,rumbo=20),(0,1.2,3.6),(0,.95,0),34),lambda:toma(lambda E:crush(E,b,rumbo=-20),(0,1.2,3.6),(0,.95,0),34),lambda:toma(lambda E:dependiente(E,b,rumbo=20),(0,1.2,3.6),(0,.95,0),34),lambda:toma(cosasv,(0,1.15,2.6),(0,1.05,0),36)]
k=[int(x) for x in sys.argv[1:]] or range(len(G))
for j in k: cv2.imwrite('/tmp/claude-0/s/805329790446/scratchpad/gy/pn%d.jpg'%j,G[j](),[1,90])
