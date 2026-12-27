import sys; sys.path.insert(0,'/home/user/gimnasio/m'); import os; os.environ.setdefault('ANCHO','540'); os.environ.setdefault('SS','1.25')
from moda import *
k=sys.argv[1]; n=0
def toma(f,ojo,mira,fov,bg=('#4c8482','#17343a')): E=Escena(); suelo(E); f(E); c=camx(ojo,mira,fov); return final(pinta(E,c,degr(*bg),n),0)
if k=='ella':
    b=dict(raiz=v3(0,.98,0),boca='sonrisita',cejas=(.3,0),parp=.22,brI=(10,6,0,22),brD=(10,6,0,22),punI='abierta',punD='abierta')
    I=[toma(lambda E:ella(E,b),(0,1.25,2.9),(0,1.18,0),30),toma(lambda E:ella(E,dict(b,boca='sonrisa',cab=(0,-14,4)),rumbo=30),(0,1.62,1.35),(0,1.56,0),32),toma(lambda E:ella(E,dict(b,boca='abierta',cejas=(.9,-.2),parp=.1),pelo='coleta',rumbo=-42),(0,1.55,1.7),(0,1.5,0),34)]
elif k=='el':
    b=dict(raiz=v3(0,.98,0),boca='sonrisita',cejas=(.3,.4),parp=.3,manoI=v3(.17,1.0,.12),manoD=v3(-.17,1.0,.12),codoI=v3(.8,1.1,-.1),codoD=v3(-.8,1.1,-.1),punI='abierta',punD='abierta')
    I=[toma(lambda E:el(E,b,VENGX,F4),(0,1.2,4.0),(0,1.0,0),30,('#33444c','#101a20')),toma(lambda E:el(E,dict(b,cab=(8,-12,0)),VENGX,F4),(0,1.62,1.5),(0,1.52,0),34,('#33444c','#101a20')),toma(lambda E:el(E,b,VENG,F4,cinta=ROJO,rumbo=-30),(0,1.4,2.2),(0,1.32,0),34,('#33444c','#101a20'))]
cv2.imwrite('/tmp/claude-0/s/805329790446/scratchpad/gy/pm_%s.jpg'%k,np.hstack(I),[1,90])
