import os; os.environ['ANCHO']='540'
from estudio import *

t0=__import__('time').time(); R='/tmp/claude-0/s/805329790446/scratchpad/rev/'
E=Escena(); suelo(E); actor(E,dict(**F1,boca='triste',cejas=(.8,-.8),mira=(.2,-.4),brI=(14,16,0,30),brD=(14,16,0,30),punI='abierta',punD='abierta'),R1)
c=camx((-.2,1.35,3.6),(0,1.15,0),34); f=pinta(E,c,telon('b1',.5,.42,1.1,3),0)
p=Papel(); bocata(p.c,'Deberías ir\nal gym…',300,330,76,(120,190),n=0); onom(p.c,'¡RIIING!',700,1500,190); letras(p.c,'HACE UN AÑO',540,140,120); destello(p.c,800,600,90); gota(p.c,850,800,30,20); chispas(p.c,250,1300,60,200,u=.3); estrella(p.c,830,1050,120)
f=p.sobre(f); cv2.imwrite(R+'t1.png',final(f,0)); print(round(__import__('time').time()-t0,2))
