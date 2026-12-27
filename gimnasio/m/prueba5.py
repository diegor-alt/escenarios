from escena0 import *
import time; t=time.time(); R='/tmp/claude-0/s/805329790446/scratchpad/rev/'
E=Escena(); suelo(E); D2=dict(gordo=0,mus=1.05,defi=1.)
W=persona(E,pose=dict(manoI=v3(.40,1.36,.30),manoD=v3(-.40,1.36,.30),codoI=v3(.5,.7,.1),codoD=v3(-.5,.7,.1),flex=(1,1),giI=(0,-10,0),giD=(0,-10,0),cab=(4,14,0)),forma=D2,ropa=dict(sup='tirantes',csup='#23252c',inf='#1b1d24'),cara=dict(boca='aprieta',cejas=(0,.9),parp=.3),cinta='#cf2f2b')
barra(E,(0,1.40,.335),(('rojo',.225),('azul',.225),('amar',.16)))
cam=camara((-1.15,.55,2.5),(0,1.22,.05),50); y0=proy(cam,(0,0,-8))[1]
bg=np.zeros((1920,1080,3),np.uint8); g=np.linspace(0,1,1920)[:,None,None]; bg[:]=(np.float32((58,48,22))*(1-g)+np.float32((30,24,14))*g).astype(np.uint8)
im=dibuja(E,cam,luz=(-.5,.85,.45),contra=(.9,.25,-.5),fondo=bg,n=0); cv2.imwrite(R+'e1.png',acaba(im)); print(round(time.time()-t,1),'s',y0)
