import sys,time; sys.path.insert(0,'/home/user/gimnasio/m')
from cuerpo import *
R='/tmp/claude-0/s/805329790446/scratchpad/rev/'
def uno(forma,ropa,cara,giro=0,pose=None,W=620,H=1240,ojo=(0,1.25,5.2),mira=(0,1.02,0),fov=24,n=0,**k):
    E=Escena(); persona(E,pose=pose,forma=forma,ropa=ropa,cara=cara,rumbo=giro,**k); cam=camara(ojo,mira,fov,W,H); f=np.zeros((H,W,3),np.uint8); f[:]=(74,62,34); return dibuja(E,cam,fondo=f,n=n)
if __name__=='__main__':
    t=time.time(); F=[(dict(gordo=1.,mus=.12,defi=0),dict(sup='camiseta',csup='#8d9198',manga=.52,inf='#3a4152',zap='#6f747c'),dict(boca='triste',cejas=(.6,-.8),mira=(0,-.5),parp=.3)),(dict(gordo=.18,mus=.45,defi=.12),dict(sup='camiseta',csup='#8d9198',manga=.5,inf='#22252e'),dict(boca='seria',cejas=(0,.3))),(dict(gordo=.34,mus=1.15,defi=.3),dict(sup='tirantes',csup='#c4302b',inf='#1b1d24'),dict(boca='aprieta',cejas=(-.2,1))),(dict(gordo=0,mus=1.,defi=1.),dict(sup='tirantes',csup='#23252c',inf='#1b1d24'),dict(boca='sonrisa',cejas=(.3,.5)))]
    A=[uno(f,r,c,g,cinta=None if i==0 else '#cf2f2b') for g in(0,-38) for i,(f,r,c) in enumerate(F)]; cv2.imwrite(R+'m1.png',np.vstack([np.hstack(A[:4]),np.hstack(A[4:])])); print(round(time.time()-t,1),'s')
