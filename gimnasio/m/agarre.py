import os,sys; os.environ['ANCHO']='90'; os.environ['SS']='1'; sys.path.insert(0,'/home/user/gimnasio/m')
import e4,math,numpy as np
from e4 import *
def mide(y,inc,z,pc,up,by,co,bz,esp,d=.022):
    E=Escena(); L=dict(F3,raiz=v3(0,y,z),incl=inc,espalda=esp,pecho=mix(0,-5,up),cab=(pc,0,0),manoI=v3(.27,by+d+co*.28,bz-.034),manoD=v3(-.27,by+d+co*.28,bz-.034),codoI=v3(.6,.7,-.4),codoD=v3(-.6,.7,-.4),boca='aprieta',giI=(80,0,0),giD=(80,0,0),punI='agarra',punD='agarra')
    for l,s in(('I',1),('D',-1)): L['pie'+l]=v3(s*.18,.075,.0); L['pi'+l]=(s*16,0); L['rod'+l]=v3(s*.55,.5,.8)
    w=actor(E,L,dict(R3)); m=w['manoI']; return m[:3,3],L['manoI'],m[:3,:3],w
if __name__=='__main__':
    p,t,R,w=mide(.62,46,-.20,-60,0,.225,0,.185,4); print('claves',[k for k in w.keys()][:40]); print('ejes mano',np.round(R,2).tolist())
    for y,inc,z,esp in((.62,46,-.20,4),(.56,56,-.24,6),(.52,60,-.26,8),(.50,64,-.28,8),(.54,66,-.28,8)):
        p,t,R,w=mide(y,inc,z,-60,0,.225,0,.185,esp); print((y,inc,z,esp),'mano',np.round(p,3),'objetivo',np.round(t,3),'falta',round(float(np.linalg.norm(p-t)),3))
