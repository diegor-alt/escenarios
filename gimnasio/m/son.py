# son.py: todos los efectos de sonido del vídeo, hechos desde cero (sin música).  uso: son.py salida.wav
import os,sys,math; os.environ.setdefault('ANCHO','270'); sys.path.insert(0,'/home/user/gimnasio/m')
import numpy as np; from scipy.signal import butter,sosfilt,fftconvolve; from scipy.ndimage import maximum_filter1d; import scipy.io.wavfile as wf
from rodar import ORD,cuadros,FPS
F=48000; R=np.random.default_rng(11); pi2=2*np.pi
OF={}; a=0
for m,s in ORD: OF[s]=a/FPS; a+=cuadros(m,s)
DUR=a/FPS; N=int(DUR*F)+F*3; sec=np.zeros((N,2)); sg=np.zeros((N,2)); sp=np.zeros((N,2)) # seco, envío a gimnasio (largo), envío a cuarto (corto)
tt=lambda d:np.arange(int(d*F))/F
nz=lambda d:R.normal(0,1,int(d*F))
def fil(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,min(hi,23000)],'band',fs=F,output='sos')
    elif lo: s=butter(o,lo,'high',fs=F,output='sos')
    else: s=butter(o,min(hi,23000),'low',fs=F,output='sos')
    return sosfilt(s,x,axis=0)
def norm(x,p=1.): return x*(p/(np.abs(x).max()+1e-9))
def env(d,a=.004,r=.05): t=tt(d); return np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def stft(x,gan,H=256): # multiplica el espectro por una ganancia que cambia en el tiempo: gan(u 0..1, frecuencias)
    L=len(x); w=np.hanning(4*H+1)[:-1]; X=np.pad(x,(4*H,8*H)); y=np.zeros(len(X)); fr=np.fft.rfftfreq(4*H,1/F)+1e-3
    for i in range(0,len(X)-4*H,H): u=min(1,max(0,(i-2*H)/L)); y[i:i+4*H]+=np.fft.irfft(np.fft.rfft(X[i:i+4*H]*w)*gan(u,fr))*w/1.5
    return y[4*H:4*H+L]
def barre(d,f0,f1,q=.45,fm=None): # aire que barre de una frecuencia a otra
    def g(u,fr): f=f0*(f1/f0)**u if fm is None else (f0*(fm/f0)**(u*2) if u<.5 else fm*(f1/fm)**(u*2-1)); return np.exp(-(np.log(fr/f)/q)**2)
    return stft(nz(d),g)
def pon(s,t,x,g=1.,p=0.,gy=.0,cu=.0,p2=None): # escena, tiempo, sonido, volumen, lado (-1..1), envío a sala grande y a cuarto
    i=int((OF[s]+t)*F); 
    if i<0: x=x[-i:]; i=0
    if x.ndim==1: pp=np.linspace(p,p2,len(x)) if p2 is not None else p; an=(pp+1)*np.pi/4; x=np.stack([x*np.cos(an),x*np.sin(an)],1)*1.3
    x=x[:max(0,N-i)]*g; sec[i:i+len(x)]+=x
    if gy: sg[i:i+len(x)]+=x*gy
    if cu: sp[i:i+len(x)]+=x*cu
# ---- piezas
def aire(d=.35,f0=350,f1=2600,fm=None,pk=.6): t=tt(d); u=t/d; e=np.where(u<pk,(u/pk)**2,(1-(u-pk)/(1-pk))**1.6); return norm(barre(d,f0,f1,.55,fm)*e)
def grave(f0=95,f1=40,d=.5,k=7,cl=1.): t=tt(d); f=f1+(f0-f1)*np.exp(-t*26); return np.tanh((np.sin(pi2*np.cumsum(f)/F)*np.exp(-t*k)+.35*cl*fil(nz(d),250,2600)*np.exp(-t*75))*1.5)*np.clip((d-t)/.03,0,1)
def chasquido(lo=900,hi=7000,k=60,d=.18): t=tt(d); return norm(fil(nz(d),lo,hi)*np.exp(-t*k)*np.clip(t/.0006,0,1))
def golpe(g=1.,d=.9): t=tt(d); x=grave(120,38,d,5.5)*1.0; x[:int(.18*F)]+=chasquido(500,6000,48)*.55; m=np.sin(pi2*np.cumsum(170+190*np.exp(-t*34))/F)*np.exp(-t*20)*.5; return np.tanh((x+m)*1.25)*g
def metal(fs,d=1.,k=3.2,at=.5,sem=0): # choque de metal
    r=np.random.default_rng(sem); t=tt(d); y=sum(r.uniform(.4,1)/(1+j*.18)*np.sin(pi2*f*r.uniform(.993,1.007)*t+r.uniform(0,6))*np.exp(-t*k*(1+j*.42*r.uniform(.7,1.3))) for j,f in enumerate(fs)); y=norm(y); y[:int(.12*F)]+=chasquido(1500,11000,90,.12)*at; return norm(y*np.clip((d-t)/.05,0,1))
DISCO=[311,447,618,871,1190,1523,2011,2660,3480,4550,6100]; BARRA=[742,1490,2630,3915,5480,7350]; LIGERO=[1240,2210,3380,4720,6450,8100]
def discos(g=1.,sem=0,k=3.4): x=metal(DISCO,1.1,k,.7,sem); y=metal([f*1.37 for f in DISCO[2:]],.8,5,.5,sem+1); n=int(.013*F); x[n:n+len(y)]+=y*.5; return norm(x)*g
def ting(f=2637,d=1.1,k=4.2): t=tt(d); return norm(sum(a*np.sin(pi2*f*r*t)*np.exp(-t*k*(1+j*.7)) for j,(r,a) in enumerate(((1,1),(1.504,.45),(2.76,.4),(4.07,.18),(5.4,.12))))*np.clip(t/.001,0,1))
def brillo(n=7,f0=1900,d=.34,sem=0): # chispitas
    r=np.random.default_rng(sem); y=np.zeros((int((d+1.)*F),2))
    for j in range(n): x=ting(f0*(1.19**j)*r.uniform(.98,1.02),.8,7)*(.9-.06*j); i=int((j/n*d)*F); p=r.uniform(-.7,.7); an=(p+1)*np.pi/4; y[i:i+len(x),0]+=x*np.cos(an); y[i:i+len(x),1]+=x*np.sin(an)
    return y/np.abs(y).max()
def boing(f0=230,f1=120,d=.62,vib=12,am=.34,k=5.2): t=tt(d); f=(f1+(f0-f1)*np.exp(-t*7))*(1+am*np.exp(-t*4.2)*np.sin(pi2*vib*t)); ph=pi2*np.cumsum(f)/F; return norm((np.sin(ph)+.42*np.sin(2*ph)+.20*np.sin(3*ph)+.08*np.sin(5*ph))*np.exp(-t*k)*env(d,.004,.05))
def poc(f0=330,f1=980,d=.075): t=tt(d); u=t/d; return norm(np.sin(pi2*np.cumsum(f0*(f1/f0)**u)/F)*np.exp(-t*26)*env(d,.002,.02))
def clic(f=1900,d=.05,k=120): t=tt(d); return norm(np.sin(pi2*f*t)*np.exp(-t*k)+.5*fil(nz(d),2000,9000)*np.exp(-t*k*1.5))
def bip(n=4,on=.036,off=.024,f=2050): 
    t=tt(on); x=sum(np.sin(pi2*f*k*t)/k for k in(1,3,5))*env(on,.002,.004); y=np.zeros(int(n*(on+off)*F)+10); [y.__setitem__(slice(int(j*(on+off)*F),int(j*(on+off)*F)+len(x)),x) for j in range(n)]; return norm(fil(y,1100,7500))
def madera(f=210,d=.22,k=26): t=tt(d); return norm(sum(a*np.sin(pi2*f*r*t)*np.exp(-t*k*(1+j*.5)) for j,(r,a) in enumerate(((1,1),(1.83,.6),(2.71,.35),(4.3,.2))))+.6*fil(nz(d),300,3200)*np.exp(-t*80))
def carton(g=1.,f=150,sem=0): r=np.random.default_rng(sem); d=.34; t=tt(d); return np.tanh(norm(sum(np.sin(pi2*f*q*t)*np.exp(-t*(20+9*j)) for j,q in enumerate((1,1.62,2.3)))*.8+fil(nz(d),180,1700)*np.exp(-t*42)*.55+fil(nz(d),2500,8000)*np.exp(-t*70)*.22)*1.6)*g
def loza(sem=0,g=1.): r=np.random.default_rng(sem); f=r.uniform(1500,2100); return metal([f,f*1.71,f*2.63,f*3.9,f*5.1],.28,22,.35,sem)*g
def palmada(g=1.): # palma contra palma
    d=.4; t=tt(d); e=np.exp(-t*30)+sum(.6*np.exp(-np.abs(t-k)*700) for k in(.004,.010)); x=fil(nz(d),550,6500)*e; b=np.sin(pi2*np.cumsum(260+240*np.exp(-t*60))/F)*np.exp(-t*34); return np.tanh((norm(x)+.55*b)*1.4)*g
def rasga(d=.42): # tela que se rompe
    t=tt(d); n=len(t); y=np.zeros(n); u=0.
    while u<d-.012: i=int(u*F); L=int(R.uniform(.0015,.006)*F); y[i:i+L]+=R.normal(0,1,L)[:max(0,n-i)]*np.exp(-np.arange(min(L,n-i))/(.0012*F))*R.uniform(.5,1.); u+=R.uniform(.0015,.0075)*(1.4-.8*u/d)
    y=fil(y,700,9500)+.35*fil(nz(d),1500,7000)*np.exp(-((t/d-.5)/.35)**2); return norm(y*np.clip(t/.006,0,1)*np.clip((d-t)/.07,0,1))
def tela(d=.22,g=1.): t=tt(d); u=t/d; return norm(fil(nz(d),700,5200)*np.sin(np.pi*u)**1.5*(1+.6*np.sin(pi2*37*t)))*g
def crujido(d=.8,f=95,sem=0): # metal que se dobla
    r=np.random.default_rng(sem); y=np.zeros(int(d*F)); u=0.
    while u<d-.05: L=int(.045*F); q=np.arange(L)/F; x=sum(np.sin(pi2*f*k*(1+.25*u/d)*q+r.uniform(0,6))*np.exp(-q*(70+20*j)) for j,k in enumerate((2.2,5.1,8.3,13.7))); i=int(u*F); y[i:i+L]+=x[:len(y)-i]*r.uniform(.4,1); u+=r.uniform(.012,.034)
    return norm(fil(y,200,5000)*env(d,.05,.1))
def traca(d,rit=26,g0=.3,g1=1.,sem=0,fs=LIGERO): # barra que tiembla
    r=np.random.default_rng(sem); y=np.zeros(int((d+.3)*F)); u=0.
    while u<d: x=metal([f*r.uniform(.97,1.03) for f in fs],.16,24,.4,int(r.integers(1e6)))*r.uniform(.4,1)*(g0+(g1-g0)*u/d); i=int(u*F); y[i:i+len(x)]+=x[:len(y)-i]; u+=r.uniform(.6,1.4)/rit
    return norm(y)
def paso(sem=0,peso=1.,roce=.5): r=np.random.default_rng(sem); d=.17; t=tt(d); f=r.uniform(82,104); n=lambda lo,hi,k:norm(fil(r.normal(0,1,len(t)),lo,hi))*np.exp(-t*k); return np.tanh((np.sin(pi2*np.cumsum(f*(1+1.1*np.exp(-t*60)))/F)*np.exp(-t*34)*1.1*peso+n(260,1700,85)*.75+n(1800,6500,46)*.30*roce*np.clip(t/.012,0,1))*1.1)
VOC=dict(a=(760,1250,2600),e=(480,1850,2600),i=(310,2250,3000),o=(480,860,2500),u=(330,760,2350),m=(260,1000,2200),n=(280,1500,2500),g=(420,1050,2300))
def voz(d,f0,vs,am=None,bre=.06,esc=1.,ja=.012,q=.16,br=1.,sem=0,bajo=None): # voz por fuente y filtro: f0(u) en Hz, vs=[(u,vocal),…], am(u)
    r=np.random.default_rng(sem); t=tt(d); u=t/d; f=f0(u); vj=np.interp(t,np.linspace(0,d,int(d*28)+2),r.normal(0,1,int(d*28)+2)); f=f*(1+ja*vj); ph=np.cumsum(f)/F; s=1-2*(ph%1); s=np.tanh(s*1.2)+bre*r.normal(0,1,len(t)); us=[a for a,_ in vs]; T=np.array([VOC[v] for _,v in vs])*esc
    def g(uu,fr):
        fo=[np.interp(uu,us,T[:,k]) for k in range(3)]; y=sum(A*np.exp(-(np.log(fr/fo_)/(q*w))**2) for fo_,A,w in zip(fo,(1.,.62*br,.30*br),(1.,.72,.6))); y=y+.02*np.exp(-(fr/3500)**2); return y*(1 if bajo is None else 1/(1+(fr/bajo)**4))
    y=stft(s,g); e=am(u) if am is not None else 1.; return norm(y*e*env(d,.012,.05))
def guau(sil,f,d,alegre=0,sem=0,bajo=2300,sube=0.): # voces de trompeta con sordina: "wah wah wah"
    r=np.random.default_rng(sem); n=sil; k=r.uniform(-.10,.10,n); c=np.linspace(0,1,n); pit=f*(1+k+(.16*np.sin(np.pi*c)*(1 if alegre else .6))+(sube*c**4)-(.10*c if not sube else 0)); vs=[]; 
    for j in range(n): a=j/n; vs+=[(a,'u'),(a+.45/n,'a' if r.random()<.6 else 'o'),(a+.90/n,'u')]
    def am(u): z=(u*n)%1; return .25+.75*np.sin(np.pi*np.clip(z*1.06,0,1))**.7
    return voz(d,lambda u:np.interp(u,(np.arange(n)+.4)/n,pit)*(1+.02*np.sin(pi2*6*u*d)),vs,am,.03,1.05 if alegre else .95,.010,.20,1. if alegre else .75,sem,bajo)
def coro(d,vs,f=(105,250),n=12,sub=None,am=None,sem=0,bre=.12): # varias voces a la vez
    r=np.random.default_rng(sem); L=int((d+.25)*F); y=np.zeros((L,2)); sub=sub or (lambda u:1+.12*np.sin(np.pi*np.clip(u*1.1,0,1)))
    for j in range(n):
        fb=r.uniform(*f); x=voz(d*r.uniform(.86,1.05),(lambda u,fb=fb,a=r.uniform(.7,1.3):fb*(1+(sub(u)-1)*a)),vs,am or (lambda u:np.clip(u/.10,0,1)*np.clip((1-u)/.45,0,1)),bre,r.uniform(.92,1.16)*(1.08 if fb>190 else 1.),.018,.18,1.1,sem*100+j); i=int(r.uniform(0,.11)*F); p=r.uniform(-.8,.8); an=(p+1)*np.pi/4; x=x[:L-i]*r.uniform(.6,1.); y[i:i+len(x),0]+=x*np.cos(an); y[i:i+len(x),1]+=x*np.sin(an)
    return y/np.abs(y).max()
def esfuerzo(d,f=118,sube=.35,sem=0,v='n',br=.8): r=np.random.default_rng(sem); return voz(d,lambda u:f*(1+sube*u+.035*np.sin(pi2*17*u*d)),[(0,v),(.5,'g'),(1,'e')],lambda u:(.35+.65*u)*(.80+.20*np.sin(pi2*21*u*d)),.16,.92,.03,.2,br,sem)
def soplo(d=.28,f=1500): t=tt(d); u=t/d; return norm(fil(nz(d),f*.45,f*2.1)*np.sin(np.pi*u)**1.2) # resoplido
def crunch(d=.22,sem=0,dens=1.): # mordisco crujiente
    r=np.random.default_rng(sem); y=np.zeros(int(d*F)); u=.002
    while u<d-.02: L=int(r.uniform(.002,.010)*F); i=int(u*F); f=r.uniform(900,4800); q=np.arange(L)/F; x=(np.sin(pi2*f*q)*.4+r.normal(0,1,L))*np.exp(-q*r.uniform(300,700))*r.uniform(.3,1)*(1-.6*u/d); y[i:i+L]+=x[:len(y)-i]; u+=r.uniform(.002,.014)/dens
    return norm(fil(y,350,8500)*env(d,.001,.04))
def eructo(d=.62,sem=3):
    r=np.random.default_rng(sem); t=tt(d); u=t/d; f=(74+26*np.sin(np.pi*u*.9)-16*u)*(1+.13*np.interp(t,np.linspace(0,d,int(d*46)),r.normal(0,1,int(d*46)))); ph=np.cumsum(f)/F; s=((ph%1)<.32).astype(float)-.32; s=s+.10*r.normal(0,1,len(t)); vs=((0,'o'),(.35,'a'),(.8,'o'),(1,'u')); T=np.array([VOC[v] for _,v in vs])*.86
    y=stft(s,lambda uu,fr:sum(A*np.exp(-(np.log(fr/np.interp(uu,[a for a,_ in vs],T[:,k]))/w)**2) for k,(A,w) in enumerate(((1,.30),(.55,.18),(.22,.16))))+.12*np.exp(-(fr/260)**2)); e=np.clip(u/.05,0,1)*np.clip((1-u)/.35,0,1)*(.8+.2*np.sin(pi2*13*t+2)); return norm(np.tanh(norm(y*e)*1.8))
def tripas(d=.75,sem=0): # estómago que ruge
    r=np.random.default_rng(sem); n=int(d*F); y=np.zeros(n); t=tt(d); u=0.
    f=78+34*np.sin(pi2*1.6*t+1)+12*np.sin(pi2*5.3*t); s=1-2*((np.cumsum(f)/F)%1); y+=fil(s,60,520)*(.45+.55*np.sin(pi2*11*t+3*np.sin(pi2*2.3*t))**2)*.8
    while u<d-.09: L=int(r.uniform(.035,.085)*F); q=np.arange(L)/F; f0=r.uniform(110,330); x=np.sin(pi2*np.cumsum(f0*(1+r.uniform(-.4,.9)*q*F/L))/F)*np.sin(np.pi*np.arange(L)/L)**2*r.uniform(.3,1); i=int(u*F); y[i:i+L]+=x[:n-i]*.8; u+=r.uniform(.02,.06)
    return norm(np.tanh(norm(y)*1.7)*env(d,.04,.12))
def latido(g=1.): d=.5; y=np.zeros(int(d*F)); a=grave(78,46,.22,17,.15); b=grave(70,42,.24,18,.1)*.7; y[:len(a)]+=a; i=int(.17*F); y[i:i+len(b)]+=b; return fil(y,hi=420)*g
def desliza(f0,f1,d=.5,vib=5,am=.012): t=tt(d); u=t/d; f=f0*(f1/f0)**u*(1+am*np.sin(pi2*vib*t)); return norm((np.sin(pi2*np.cumsum(f)/F)+.10*np.sin(pi2*2*np.cumsum(f)/F)+.05*fil(nz(d),f0*.8,f0*2.4))*env(d,.03,.10))
def cristal(d=1.6,sem=0): # espejo que se vuelve agua
    r=np.random.default_rng(sem); t=tt(d); y=np.zeros((len(t),2))
    for j in range(30): f=r.uniform(1500,8200); e=np.exp(-t*r.uniform(1.6,3.6))*(1-np.exp(-t*r.uniform(8,40)))*(.6+.4*np.sin(pi2*r.uniform(2,9)*t+r.uniform(0,6))); x=np.sin(pi2*f*(1+.004*np.sin(pi2*r.uniform(3,7)*t))*t)*e/(1+f/3500); p=r.uniform(-.9,.9); an=(p+1)*np.pi/4; y[:,0]+=x*np.cos(an); y[:,1]+=x*np.sin(an)
    return y/np.abs(y).max()
def gota(f=1050): d=.12; t=tt(d); return norm(np.sin(pi2*np.cumsum(f*(1+1.2*(t/d)**2))/F)*np.exp(-t*38)*env(d,.001,.02))
# ---- ambientes (muy bajitos)
def amb(s,x,g,a=0.,b=None):
    from rodar import f; m=dict((k,v) for v,k in ORD)[s]; d=f(m,s).dur if b is None else b-a; n=int(d*F); x=np.resize(x,(n,2)) if x.ndim==2 else np.stack([np.resize(x,n)]*2,1); e=np.clip(np.arange(n)/F/.05,0,1)*np.clip((n-np.arange(n))/F/.05,0,1); pon(s,a,x*e[:,None],g)
st=lambda d:np.stack([nz(d),nz(d)],1)
def a_gym(d): t=tt(d); return norm(fil(st(d),60,420)*.7+fil(st(d),900,3200)*.06)
def a_parque(d):
    t=tt(d); y=norm(fil(st(d),900,5200)*(.5+.3*np.sin(pi2*.31*t+1)[:,None]))*.6
    for _ in range(int(d*1.6)): u=R.uniform(0,d-.3); f=R.uniform(2900,4300); n=int(R.integers(2,5)); x=np.concatenate([np.sin(pi2*np.cumsum(f*(1+.18*np.sin(np.pi*tt(.055)/.055*R.uniform(.7,1.6))))/F)*np.sin(np.pi*tt(.055)/.055)**2 if k%2==0 else np.zeros(int(.03*F)) for k in range(2*n)]); i=int(u*F); p=R.uniform(-.9,.9); x=x[:len(y)-i]*.5*R.uniform(.3,1); y[i:i+len(x),0]+=x*(1-p)/2; y[i:i+len(x),1]+=x*(1+p)/2
    return norm(y)
def a_mar(d): t=tt(d); return norm(fil(st(d),180,2600)*(.45+.55*np.sin(pi2*.27*t+.4)**2)[:,None]+fil(st(d),2600,7000)*(.10*np.sin(pi2*.27*t+.9)**4)[:,None])
def a_calle(d): t=tt(d); return norm(fil(st(d),45,260)*1.+fil(st(d),350,1500)*(.10+.05*np.sin(pi2*.8*t))[:,None])
def a_casa(d): t=tt(d); return norm(fil(st(d),70,300)*.5+(np.sin(pi2*100*t)*.10+np.sin(pi2*50*t)*.12)[:,None])
