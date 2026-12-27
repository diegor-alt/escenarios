import os,sys; os.environ['ANCHO']='90'; os.environ['SS']='1'; sys.path.insert(0,'/home/user/gimnasio/m')
import e4,math,numpy as np
from e4 import *
GI=np.array(RX(176)); 
def mide(y,inc,z,up,esp):
    by=.225+.645*up; co=.30*(1-.45*up); bz=mix(.185,.212,up)+.075*math.sin(math.pi*up); E=Escena(); mi=v3(.27,by+co*.264+.062,bz+.030); md=mi*v3(-1,1,1)
    L=dict(F3,raiz=v3(0,y,z),incl=inc,espalda=esp,pecho=mix(0,-5,up),cab=(mix(-70,-6,up),0,0),manoI=mi,manoD=md,codoI=v3(.6,.7,-.4),codoD=v3(-.6,.7,-.4),boca='aprieta',giI=GI,giD=GI,punI='agarra',punD='agarra')
    for l,s in(('I',1),('D',-1)): L['pie'+l]=v3(s*.18,.075,.0); L['pi'+l]=(s*16,0); L['rod'+l]=v3(s*.55,.5,.8)
    w=actor(E,L,dict(R3)); m=w['manoI']; pos=lambda k:(w[k][:3,3] if np.ndim(w[k])==2 else np.asarray(w[k])[:3]); return m[:3,3],mi,pos('hombroI'),pos('codoI'),pos('munecaI')
if __name__=='__main__':
    T=[]
    for up in np.linspace(0,1,9):
        inc=mix(56,0,up); z=mix(-.25,0,up); esp=mix(6,-5,up); lo,hi=.45,1.02
        for _ in range(18): # la altura más alta con la que la mano llega
            y=(lo+hi)/2; p,t,h,c,mu=mide(y,inc,z,up,esp); 
            if np.linalg.norm(p-t)<.004: lo=y
            else: hi=y
        y=min(lo-.004,.975); p,t,h,c,mu=mide(y,inc,z,up,esp); T.append(y); print('up %.3f y %.3f falta %.3f hombro-mano %.3f brazo %.3f'%(up,y,np.linalg.norm(p-t),np.linalg.norm(h-t),np.linalg.norm(h-c)+np.linalg.norm(c-mu)))
    print([round(float(v),3) for v in T])
