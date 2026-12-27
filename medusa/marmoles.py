# Mármoles que casan por los bordes (campos periódicos), con vetas rotas y nubes
import cv2,numpy as np
N=1024; k=np.fft.fftfreq(N)*N; KX,KY=np.meshgrid(k,k); K=np.hypot(KX,KY); K[0,0]=1
def r(s,b=2.,k0=1,k1=400,an=0,ex=1.): # ruido periódico con espectro 1/k^b y dirección
    g=np.random.default_rng(s); c,q=np.cos(an),np.sin(an); Q=np.hypot((KX*c+KY*q),(-KX*q+KY*c)*ex); Q[0,0]=1; F=np.fft.fft2(g.normal(size=(N,N)))*Q**-b*np.exp(-(Q/k1)**2)*(1-np.exp(-(Q/k0)**2)); z=np.fft.ifft2(F).real; return ((z-z.mean())/z.std()).astype(np.float32)
U,V=np.meshgrid(np.arange(N,dtype=np.float32),np.arange(N,dtype=np.float32)); w=lambda z,a,b: cv2.remap(z,(U+a)%N,(V+b)%N,1,borderMode=cv2.BORDER_WRAP); ss=lambda x:(lambda v:v*v*(3-2*v))(np.clip(x,0,1))
def veta(s,g,an,ex,k0,k1,wa,rot=.0): # cresta fina de un ruido deformado, con grosor variable y cortes
    n=w(r(s,1.7,k0,k1,an,ex),wa*r(s+1,2.2,1,30),wa*r(s+2,2.2,1,30)); gy,gx=np.gradient(n); d=np.abs(n)/np.maximum(np.hypot(gx,gy),.006); e=g*(.35+.9*ss(.5+.5*r(s+3,1.8,2,40))); m=ss(.5+(r(s+4,1.8,1,24)-rot)*1.1); return np.exp(-(d/e)**1.5)*m
C=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)[::-1]
mz=lambda a,b,t:a+(b-a)*np.clip(t,0,1)[...,None]
def guarda(n,I): I=I+r(99,.4,30,500)[...,None]*1.3; cv2.imwrite(f'img/m_{n}.jpg',I.clip(0,255).round().astype(np.uint8),[1,91]); return cv2.resize(I.clip(0,255).astype(np.uint8),(420,420),interpolation=3)
o=np.ones((N,N,3),np.float32); R=[]
nb=r(5,1.6,1,120)
I=mz(o*C('#111113'),C('#242428'),.5+.35*nb); v=veta(11,3.4,.9,2.2,1,26,46,.25); I=mz(I,C('#e9e5dc'),v*.95); I=mz(I,C('#bdb9b2'),veta(21,1.5,.7,1.8,3,60,60,.5)*.75); I=mz(I,C('#8d8a86'),veta(31,1.1,-.5,1.4,5,110,40,.75)*.6); I=mz(I,C('#6d6b69'),G if False else cv2.GaussianBlur(v,(0,0),7)*.35); R.append(guarda('marquina',I))
I=mz(o*C('#efece5'),C('#d3d2cf'),.42+.40*w(r(41,1.9,1,60,.8,2.4),40*nb,0)); v=veta(43,7.,.8,2.6,1,22,60,.2); I=mz(I,C('#a9abad'),cv2.GaussianBlur(v,(0,0),3)*.55); I=mz(I,C('#8f9294'),veta(47,1.8,.75,2.2,2,50,60,.35)*.55); I=mz(I,C('#c9b9a0'),veta(53,2.2,.4,1.6,3,60,50,.9)*.35); R.append(guarda('macael',I))
I=mz(o*C('#8f3325'),C('#6d2118'),.5+.45*r(61,1.5,2,160)); I=mz(I,C('#b4583f'),ss(.2+.5*r(62,1.7,3,90))*.55); I=mz(I,C('#f0dfcf'),veta(63,3.0,.5,1.5,2,44,70,.25)*.92); I=mz(I,C('#e2c3ad'),veta(67,1.4,-.7,1.3,5,110,50,.35)*.8); I=mz(I,C('#451410'),veta(71,1.5,1.4,1.2,4,90,60,.4)*.7); R.append(guarda('alicante',I))
I=mz(o*C('#183b2d'),C('#0c211a'),.5+.45*r(81,1.5,2,150)); q=r(83,1.55,4,80); I=mz(I,C('#3f7257'),ss(.1+.45*q)*.6); I=mz(I,C('#b9d4bf'),veta(85,1.8,.3,1.2,5,90,60,-.1)*.75); I=mz(I,C('#7fae93'),veta(89,1.3,1.5,1.2,9,170,40,-.2)*.65); I=mz(I,C('#e6efe4'),veta(93,3.2,.9,1.8,1,30,80,.8)*.85); I=mz(I,C('#06110d'),veta(97,1.8,-.4,1.1,7,120,50,.1)*.6); R.append(guarda('serpentina',I))
I=mz(o*C('#e4d3b8'),C('#d6c09f'),.5+.4*r(101,1.7,1,90)); I=mz(I,C('#f1e6d2'),ss(.1+.45*r(103,1.6,4,140))*.6); I=mz(I,C('#a97f50'),veta(105,1.3,.4,1.6,3,80,70,.4)*.65); I=mz(I,C('#f7efe0'),veta(109,2.0,1.1,1.5,3,60,60,.5)*.7); R.append(guarda('marfil',I))
cv2.imwrite('../blender/marm.jpg',np.hstack(R),[1,90])
