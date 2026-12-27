# sonido ambiente sintetizado (sin música): lluvia, truenos, vino, gota y piedra. python sonido.py salida.wav
import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]; out=sys.argv[1]
import numpy as np,soundfile as sf; from scipy.signal import butter,sosfilt; from final import *
P=plan(); SR=48000; n=int(len(P)/FPS*SR); r=np.random.default_rng(1); A=np.zeros((n,2))
fl=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x,axis=0)
ini={}
for i,(v,f,q,u) in enumerate(P):
    ini.setdefault(v,i/FPS-f/FPS)
    if q: ini.setdefault(q[0],i/FPS-q[1]/FPS)
def nivel(d): # nivel por escena con rampas suaves
    e=np.zeros(len(P))
    for i,(v,f,q,u) in enumerate(P): e[i]=d.get(v,0)*(1-(u if q else 0))+(d.get(q[0],0)*u if q else 0)
    e=np.convolve(np.pad(e,12,'edge'),np.ones(9)/9,'same')[12:-12]; return np.interp(np.arange(n)/SR,np.arange(len(P))/FPS,e)[:,None]
w=r.normal(size=(n,2)); A+=(fl(w,900,9000)*.050+fl(w,180,900)*.05)*nivel(dict(gancho=1,corona=.75,subida=1.2,cruz=1.1,charco=.45)); 
v=fl(r.normal(size=(n,2)),60,420); lf=1+.5*np.sin(np.arange(n)/SR*.9)[:,None]; A+=v*.10*lf*nivel(dict(gancho=.6,corona=.6,subida=1.2,cruz=1.2,charco=.4,tumba=.12)); A+=fl(r.normal(size=(n,2)),80,300)*.02*nivel(dict(caliz=1,cena=1,tumba=.8))
def pon(s,t,g=1.):
    i=int(t*SR)
    if i<0: s=s[-i:]; i=0
    k=min(len(s),n-i)
    if k>0: A[i:i+k]+=s[:k]*g
def trueno(k):
    m=int(4.6*SR); t=np.arange(m)/SR; x=r.normal(size=(m,2)); b=fl(x,24,150)*np.exp(-t/1.35)[:,None]*(1+.8*np.sin(t*7+r.random()*6)*np.exp(-t/1.8))[:,None]*2.4; c=fl(x,500,5200)*(np.exp(-t/.05)+.35*np.exp(-((t-.16)/.05)**2)+.2*np.exp(-((t-.35)/.07)**2))[:,None]*.40; return (b+c)*np.minimum(1,t/.004)[:,None]*k
for e,l in RAYOS.items():
    for t,k in l: pon(trueno(min(1.3,k)),ini[e]+t+.06,.55)
# vino al caer
t0=ini['caliz']; m=int(3.3*SR); t=np.arange(m)/SR; s=np.zeros(m)
for _ in range(420): a=r.random()*3.1; f0=420+900*r.random()**2+90*a; d=.012+.03*r.random(); i=int(a*SR); q=np.arange(int(d*5*SR))/SR; z=np.sin(2*np.pi*(f0*q+f0*2.5*q*q))*np.exp(-q/d)*r.random(); k=min(len(z),m-i); s[i:i+k]+=z[:k]
s=s*.05+fl(r.normal(size=m),700,3800)*.018; s*=np.clip(t/.25,0,1)*np.clip((3.3-t)/.5,0,1); pon(np.stack([s,np.roll(s,190)],1),t0,1.)
def gota_(g,f0=900): q=np.arange(int(.9*SR))/SR; s=np.sin(2*np.pi*(f0*q+1500*q*q*np.exp(-q*8)))*np.exp(-q/.05)*.5+np.sin(2*np.pi*f0*.52*q)*np.exp(-q/.22)*.18; return np.stack([s,np.roll(s,300)],1)*g
pon(gota_(.32),ini['charco']+.95); pon(gota_(.12,1300),ini['corona']+3.55)
# la piedra rueda
m=int(3.3*SR); t=np.arange(m)/SR; x=r.normal(size=(m,2)); en=np.sin(np.pi*np.clip(t/3.1,0,1))**.7; s=(fl(x,28,130)*1.7+fl(x,220,1400)*.16*(np.clip(fl(r.normal(size=m),3,14)*14,0,1.4))[:,None])*en[:,None]; pon(s,ini['tumba']+.5,.42)
A*=np.clip((n-np.arange(n))/SR/.8,0,1)[:,None]; A=np.tanh(A*1.5)/1.15; A/=max(1,np.abs(A).max()/.9); sf.write(out,A,SR); print('SONIDO',n/SR,round(float(np.sqrt((A**2).mean())),3),{k:round(x,2) for k,x in ini.items()})
