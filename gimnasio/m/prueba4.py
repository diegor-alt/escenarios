import sys,time; sys.path.insert(0,'/home/user/gimnasio/m')
from prueba1 import *
t=time.time(); D2=dict(gordo=0,mus=1.05,defi=1.); fl=dict(manoI=v3(.33,1.70,.06),manoD=v3(-.33,1.70,.06),codoI=v3(.75,1.45,.05),codoD=v3(-.75,1.45,.05),homI=(.9,0),homD=(.9,0),flex=(1,1),giI=(0,0,0),giD=(0,0,0)); rop=dict(sup=None,inf='#1b1d24')
cr=dict(brI=(24,-28,10,60),brD=(24,-28,10,60),flex=(1,1),homI=(.3,1),homD=(.3,1),espalda=10)
A=[uno(D2,rop,dict(boca='sonrisa',cejas=(.1,.6),parp=.34),0,pose=fl,cinta='#cf2f2b'),uno(D2,rop,dict(boca='sonrisa',cejas=(.1,.6),parp=.34),-150,pose=fl,cinta='#cf2f2b'),uno(dict(gordo=.3,mus=1.3,defi=.45),dict(sup='tirantes',csup='#c4302b',inf='#1b1d24'),dict(boca='aprieta',cejas=(0,1),parp=.2),-25,pose=cr,cinta='#cf2f2b'),uno(dict(gordo=1,mus=.1,defi=0),dict(sup=None,inf='#3a4152'),dict(boca='o',cejas=(1,-.8),parp=.05,ojos=1.3),-30,cinta=None)]
cv2.imwrite(R+'m1.png',np.hstack(A)); print(round(time.time()-t,1),'s')
