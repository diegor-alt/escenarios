# sonido ambiente de La Pasión v3, sintetizado y sin música: python sonido2.py salida.wav
# lluvia, viento, truenos, vino, grillos y lamparillas, cruz arrastrando, pisada en el barro, temblor de tierra, gota, piedra que rueda y pájaros del amanecer
import sys,os; J_='/tmp/claude-0/s/805329790446/scratchpad/jesus'; os.environ.setdefault('JD',J_+'/v3/f_'); out=sys.argv[1]; sys.argv=['x']
import numpy as np,soundfile as sf; from scipy.signal import butter,sosfilt; from final2 import *
P=plan(); SR=48000; n=int(len(P)/FPS*SR); r=np.random.default_rng(1); A=np.zeros((n,2)); AIRE=np.zeros((n,2)) # AIRE = lo que lleva eco de espacio
fl=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x,axis=0)
ini={}
for i,(v,f,q,u) in enumerate(P):
    ini.setdefault(v,i/FPS-f/FPS)
    if q: ini.setdefault(q[0],i/FPS-q[1]/FPS)
def nivel(d):
    e=np.zeros(len(P))
    for i,(v,f,q,u) in enumerate(P): e[i]=d.get(v,0)*(1-(u if q else 0))+(d.get(q[0],0)*u if q else 0)
    e=np.convolve(np.pad(e,12,'edge'),np.ones(9)/9,'same')[12:-12]; return np.interp(np.arange(n)/SR,np.arange(len(P))/FPS,e)[:,None]
def pon(s,t,g=1.,pan=0.,B=None):
    B=A if B is None else B; s=np.stack([s,s],1) if s.ndim==1 else s; s=s*np.array([1-max(0,pan),1+min(0,pan)]); i=int(t*SR)
    if i<0: s=s[-i:]; i=0
    k=min(len(s),n-i)
    if k>0: B[i:i+k]+=s[:k]*g
T=np.arange(n)/SR; Tc=T[:,None]
# --- lluvia (manto + gotas sueltas cercanas) y viento con rachas
w=r.normal(size=(n,2)); A+=(fl(w,900,9000)*.046+fl(w,180,900)*.05)*nivel(dict(gancho=1,corona=.75,subida=1.15,cruz=1.05,charco=.45))
Lg=nivel(dict(gancho=1.,corona=.8,subida=1.,cruz=.8,charco=.35))[:,0]
for _ in range(2600):
    t=r.random()*n/SR; i=min(n-1,int(t*SR)); g=Lg[i]
    if r.random()>g: continue
    m=int(.030*SR); q=np.arange(m)/SR; f0=1500+4200*r.random()**1.5; s=(np.sin(2*np.pi*(f0*q+f0*3*q*q))*np.exp(-q/.004)+r.normal(size=m)*np.exp(-q/.0016)*.5)*(.010+.030*r.random()**4); pon(s,t,g,pan=r.uniform(-.8,.8))
v=fl(r.normal(size=(n,2)),60,420); ra=1+.45*np.sin(T*.9)+.25*np.sin(T*2.3+1.1); A+=v*.10*ra[:,None]*nivel(dict(gancho=.6,corona=.6,subida=1.15,cruz=1.25,charco=.4,tumba=.10)); si=fl(r.normal(size=(n,2)),520,900); A+=si*.030*(np.clip(np.sin(T*.8+.6),0,1)**2)[:,None]*nivel(dict(subida=.7,cruz=1.)) # silbido del viento en lo alto
A+=fl(r.normal(size=(n,2)),80,300)*.026*nivel(dict(caliz=1,cena=1,tumba=.8))
# --- truenos
def trueno(k):
    m=int(4.6*SR); t=np.arange(m)/SR; x=r.normal(size=(m,2)); b=fl(x,24,150)*np.exp(-t/1.35)[:,None]*(1+.8*np.sin(t*7+r.random()*6)*np.exp(-t/1.8))[:,None]*2.4; c=fl(x,500,5200)*(np.exp(-t/.05)+.35*np.exp(-((t-.16)/.05)**2)+.2*np.exp(-((t-.35)/.07)**2))[:,None]*.40; return (b+c)*np.minimum(1,t/.004)[:,None]*k
for e,l in RAYOS.items():
    for t,k in l: s=trueno(min(1.3,k)); pon(s,ini[e]+t+.06,.55); pon(s,ini[e]+t+.06,.16,B=AIRE)
# --- «Todo está cumplido»: la tierra tiembla (sube antes del rayo y se apaga)
m=int(4.*SR); t=np.arange(m)/SR; x=r.normal(size=(m,2)); en=np.clip(t/1.0,0,1)**2*np.exp(-np.clip(t-1.1,0,9)/.9); pon((fl(x,22,70)*3.4+fl(x,70,190)*.55*(1+.6*np.sin(t*41)[:,None]))*en[:,None],ini['cruz']+4.25,.34)
# --- vino al caer
t0=ini['caliz']; m=int(3.3*SR); t=np.arange(m)/SR; s=np.zeros(m)
for _ in range(420): a=r.random()*3.1; f0=420+900*r.random()**2+90*a; d=.012+.03*r.random(); i=int(a*SR); q=np.arange(int(d*5*SR))/SR; z=np.sin(2*np.pi*(f0*q+f0*2.5*q*q))*np.exp(-q/d)*r.random(); k=min(len(z),m-i); s[i:i+k]+=z[:k]
s=s*.05+fl(r.normal(size=m),700,3800)*.018; s*=np.clip(t/.25,0,1)*np.clip((3.3-t)/.5,0,1); pon(np.stack([s,np.roll(s,190)],1),t0,1.); pon(s,t0,.35,B=AIRE)
# --- la noche de la cena: grillos lejanos por la ventana y las lamparillas de aceite
N1=nivel(dict(caliz=.55,cena=1.))[:,0]
for f0,ri,pa,g in((4310,1.55,-.55,.021),(4720,1.27,.6,.016),(3980,.93,.15,.012)):
    fa=(T*ri+r.random())%1; pu=np.where(fa<.34,np.abs(np.sin(np.pi*np.clip(fa/.34,0,1)*3))**1.5,0); s=np.sin(2*np.pi*f0*T+1.5*np.sin(T*3))*pu*(1+.3*np.sin(T*.7+f0)); s=np.stack([s*(1-max(0,pa)),s*(1+min(0,pa))],1)*g*N1[:,None]; A+=s*.8; AIRE+=s*.7
fu=fl(r.normal(size=(n,2)),260,1500)*(np.clip(np.interp(T,np.arange(0,n/SR+1,.07),r.random(int((n/SR+1)/.07)+2)[:len(np.arange(0,n/SR+1,.07))]),0,1)**3)[:,None]; A+=fu*.010*nivel(dict(caliz=1.,cena=1.)) # llamas que aletean
# --- la cruz arrastra: la cola roza la piedra según la velocidad del paso, con crujidos de la madera; y la pisada en el barro
D=116/FPS; t=np.arange(int(D*SR))/SR; m=len(t); ve=np.sin(np.pi*np.clip(t/D,0,1)); x=r.normal(size=(m,2)); gr=np.interp(t,np.arange(0,D+.02,.011),r.random(len(np.arange(0,D+.02,.011))))**2.2 # se agarra y suelta
s=(fl(x,140,620)*.55+fl(x,900,3600)*.20)*((.25+1.2*gr)*ve**.8)[:,None]; pon(s,ini['subida'],.40); pon(s,ini['subida'],.12,B=AIRE)
def cruje(f0,d): q=np.arange(int(d*SR))/SR; fa=np.cumsum(38+90*np.sin(np.pi*q/d)*(1+.25*np.sin(q*31)))/SR; tr=(np.diff(np.floor(fa),prepend=0)>0)*1.; s=np.zeros(len(q)); h=np.arange(int(.03*SR))/SR; ir=sum(a*np.sin(2*np.pi*f0*k*h)*np.exp(-h/(.006/k**.5)) for k,a in((1,1),(1.83,.6),(2.71,.4),(4.1,.2))); return np.convolve(tr*(.6+.4*r.random(len(q))),ir)[:len(q)]*np.sin(np.pi*q/d)**.6
for a,f0,d,g in((.75,420,.55,.085),(1.95,360,.80,.105),(3.05,470,.45,.080)): c=cruje(f0,d); pon(c,ini['subida']+a,g,pan=.25); pon(c,ini['subida']+a,g*.5,B=AIRE)
def pisa(g): q=np.arange(int(.5*SR))/SR; x=r.normal(size=len(q)); return (np.sin(2*np.pi*(62*q-22*q*q))*np.exp(-q/.07)*.9+fl(x,200,1400)*np.exp(-q/.05)*.5+fl(x,1200,5200)*(np.exp(-((q-.05)/.03)**2)+.5*np.exp(-((q-.17)/.05)**2))*.20)*np.minimum(1,q/.003)*g
pon(pisa(.42),ini['subida']+3.70); pon(pisa(.15),ini['subida']+.10)
# --- la gota
def gota_(g,f0=900): q=np.arange(int(.9*SR))/SR; s=np.sin(2*np.pi*(f0*q+1500*q*q*np.exp(-q*8)))*np.exp(-q/.05)*.5+np.sin(2*np.pi*f0*.52*q)*np.exp(-q/.22)*.18; return np.stack([s,np.roll(s,300)],1)*g
pon(gota_(.34),ini['charco']+.95); pon(gota_(.30),ini['charco']+.95,B=AIRE); pon(gota_(.12,1300),ini['corona']+3.55); pon(gota_(.10,1300),ini['corona']+3.55,B=AIRE)
# --- la piedra rueda: de .30 a 3.10 s, tan fuerte como corre, y se asienta con un golpe sordo
m=int(3.6*SR); t=np.arange(m)/SR; u=np.clip((t-.30)/2.8,0,1); ve=4*u*(1-u); x=r.normal(size=(m,2)); gr=np.interp(t,np.arange(0,3.7,.016),r.random(len(np.arange(0,3.7,.016))))**2
s=(fl(x,28,130)*1.8+fl(x,130,420)*.42*(.4+gr)[:,None]+fl(x,420,2600)*.17*(gr**1.5*1.6)[:,None])*(ve**.75)[:,None]; pon(s,ini['tumba'],.44); pon(s,ini['tumba'],.20,B=AIRE)
q=np.arange(int(.9*SR))/SR; g=(np.sin(2*np.pi*(46*q-9*q*q))*np.exp(-q/.16)+fl(r.normal(size=len(q)),60,300)*np.exp(-q/.09)*.7)*np.minimum(1,q/.004); pon(g,ini['tumba']+3.02,.30); pon(g,ini['tumba']+3.02,.16,B=AIRE)
# --- amanece: pájaros en el huerto, cada vez más
def trino(tipo):
    q0=[]; f=2600+1500*r.random()
    for k in range(r.integers(2,6)):
        d=.05+.07*r.random(); q=np.arange(int(d*SR))/SR; a=f*(1+.25*r.uniform(-1,1)); b=a*(1+(.35 if tipo else -.28)*r.random()); fr=a+(b-a)*(q/d)+(130*np.sin(2*np.pi*34*q) if tipo==2 else 0); s=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*q/d)**1.4; s+=.18*np.sin(4*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*q/d)**2; q0+=[s*(.6+.4*r.random()),np.zeros(int((.03+.06*r.random())*SR))]
    return np.concatenate(q0)
fin=n/SR; a=ini['charco']+1.7
while a<fin-.5:
    pr=np.clip((a-ini['charco']-1.5)/3.2,0,1); g=.010+.034*pr*r.random(); pa=r.uniform(-.85,.85); s=trino(int(r.integers(0,3))); pon(s,a,g*.75,pan=pa); pon(s,a,g*.9,pan=pa*.5,B=AIRE); a+=.50-.32*pr+.45*r.random()*(1.25-pr)
A+=fl(r.normal(size=(n,2)),300,1700)*.010*(1+.5*np.sin(T*1.3))[:,None]*nivel(dict(charco=.3,tumba=1.)) # brisa en el huerto
# --- la luz lo llena todo: aire que crece y se corta en el blanco
m=int(2.6*SR); t=np.arange(m)/SR; x=r.normal(size=(m,2)); en=(np.clip(t/2.2,0,1)**2.6)*np.clip((2.6-t)/.4,0,1); pon((fl(x,60,260)*.8+fl(x,260,1500)*.24+fl(x,1500,7000)*.10*(t/2.6)[:,None])*en[:,None],fin-2.7,.22)
# --- eco de espacio: cola corta y oscura (piedra y monte), por convolución
m=int(1.9*SR); t=np.arange(m)/SR; ir=r.normal(size=(m,2)); ir=(fl(ir,180,3600)*np.exp(-t/.38)[:,None]+fl(ir,120,900)*np.exp(-t/.75)[:,None]*.5)*np.minimum(1,t/.012)[:,None]; ir/=np.sqrt((ir**2).sum(0)); L=1<<int(np.ceil(np.log2(n+m)))
A+=np.stack([np.fft.irfft(np.fft.rfft(AIRE[:,c],L)*np.fft.rfft(ir[:,c],L),L)[:n] for c in(0,1)],1)*.9
A*=np.clip((n-np.arange(n))/SR/.5,0,1)[:,None]*np.clip(np.arange(n)/SR/.01,0,1)[:,None]; A=np.tanh(A*1.45)/1.12; A/=max(1,np.abs(A).max()/.89); sf.write(out,A,SR,subtype='PCM_24'); print('SONIDO',n/SR,round(float(np.sqrt((A**2).mean())),3),'pico',round(float(np.abs(A).max()),2),{k:round(x,2) for k,x in ini.items()})
