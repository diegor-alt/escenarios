import sys,time; sys.path.insert(0,'/home/user/gimnasio/m')
from prueba1 import *
t=time.time(); F=[(dict(gordo=1.,mus=.12,defi=0),dict(sup='camiseta',csup='#8d9198',manga=.52,inf='#3a4152',zap='#6f747c'),dict(boca='triste',cejas=(.6,-.8),mira=(0,-.5),parp=.38)),(dict(gordo=.34,mus=1.25,defi=.3),dict(sup='tirantes',csup='#c4302b',inf='#1b1d24'),dict(boca='aprieta',cejas=(-.2,1))),(dict(gordo=0,mus=1.,defi=1.),dict(sup='tirantes',csup='#23252c',inf='#1b1d24'),dict(boca='sonrisa',cejas=(.1,.6),parp=.34)),(dict(gordo=0,mus=1.05,defi=1.),dict(sup=None,inf='#1b1d24'),dict(boca='sonrisita',cejas=(.1,.6),parp=.4))]
PO=[None,None,None,dict(brI=(70,20,-90,110),brD=(70,20,-90,110),flex=(1,1))]
A=[uno(f,r,c,g,pose=PO[i],cinta=None if i==0 else '#cf2f2b') for g in(0,-38) for i,(f,r,c) in enumerate(F)]; cv2.imwrite(R+'m1.png',np.vstack([np.hstack(A[:4]),np.hstack(A[4:])]))
B=[uno(f,r,c,g,W=620,H=620,ojo=(0,1.62,2.6),mira=(0,1.60,0),fov=13,pose=PO[i],cinta=None if i==0 else '#cf2f2b') for g in(0,-40,-85) for i,(f,r,c) in enumerate(F)]; cv2.imwrite(R+'m2.png',np.vstack([np.hstack(B[k*4:k*4+4]) for k in range(3)])); print(round(time.time()-t,1),'s')
