# motor V8 sintetizado por explosiones: cigüeñal, dos bancadas, tubo de escape resonante, petardeo. Sin muestras ni música
import numpy as np; from numba import njit; from scipy.signal import butter,sosfilt,fftconvolve
SR=48000
def fil(x,a=None,b=None,o=2):
    if a and b: s=butter(o,[a,b],'band',fs=SR,output='sos')
    elif a: s=butter(o,a,'high',fs=SR,output='sos')
    else: s=butter(o,b,'low',fs=SR,output='sos')
    return sosfilt(s,x,axis=0)
@njit(cache=True)
def tubo(x,D,fb,lp): # tubo con reflexión invertida y pérdida de agudos
    y=np.zeros_like(x); b=np.zeros(D); z=0.; i=0
    for k in range(len(x)):
        r=b[i]; z=z+lp*(r-z); y[k]=x[k]-fb*z; b[i]=y[k]; i=i+1 if i+1<D else 0
    return y
@njit(cache=True)
def pasobajo(x,fc,SR): # paso bajo de dos polos con corte variable
    y=np.zeros_like(x); a=0.; b=0.
    for k in range(len(x)):
        g=1-np.exp(-2*np.pi*fc[k]/SR); a+=g*(x[k]-a); b+=g*(a-b); y[k]=b
    return y
def curva(P,n): # [(t,valor)] suave
    from scipy.interpolate import PchipInterpolator; P=sorted(P); P=[q for i,q in enumerate(P) if i==len(P)-1 or P[i+1][0]-q[0]>1e-6]; t,v=np.array(P,float).T; x=np.arange(n)/SR; return np.where(x<t[0],v[0],np.where(x>t[-1],v[-1],PchipInterpolator(t,v)(np.clip(x,t[0],t[-1]))))
def motor(rpm,gas,sem=1): # rpm(t), acelerador(t) -> estéreo
    r=np.random.default_rng(sem); n=len(rpm); wob=1+.006*np.interp(np.arange(n)/SR,np.arange(0,n/SR+1,.07),r.normal(size=len(np.arange(0,n/SR+1,.07)))); ph=np.cumsum(rpm*wob/60)/SR; k0=np.arange(1,int(ph[-1]*4)+1); te=np.interp(k0/4,ph,np.arange(n)/SR) # una explosión cada 90° de cigüeñal
    AM=np.array([1.,.93,1.04,.90,.97,1.05,.89,1.]); L=np.array([1,0,1,0,1,0,1,0]); ex=np.zeros((n,2)); ru=r.normal(size=n)
    for k,t in zip(k0,te):
        i=int(t*SR); 
        if i>=n-2: break
        q=rpm[i]/60; w=min(.011,.16/q/2); m=min(int(w*4*SR),n-i); x=np.arange(m)/SR; g=gas[i]; a=AM[k%8]*(.30+.70*g)*(1+.07*r.normal()); t1=.0011*(1+900/max(rpm[i],700)); p=(x/t1)*np.exp(1-x/t1)-.42*(x/(t1*2.6))*np.exp(1-x/(t1*2.6)); s=a*(p+(.07+.13*g)*ru[i:i+m]*np.exp(-x/.0020)); ex[i:i+m,0 if L[k%8] else 1]+=s
    # petardeo al soltar gas
    dg=np.gradient(gas)*SR; so=np.flatnonzero((dg<-1.2)&(rpm>3200)); 
    if len(so):
        for i in r.choice(so,min(len(so),int(len(so)/SR*46)),replace=False): i=int(i+r.random()*.25*SR); m=min(int(.05*SR),n-i); x=np.arange(max(m,0))/SR; ex[i:i+m,r.integers(2)]+=(2.6+2.2*r.random())*(r.normal(size=m)*np.exp(-x/.004)+(x/.0016)*np.exp(1-x/.0016))*(.5+r.random())
    o=np.zeros_like(ex)
    for c,(d1,d2) in enumerate(((.00705,.0029),(.00752,.0031))): y=tubo(ex[:,c],int(d1*SR),.60,.42); y=y+.45*tubo(ex[:,1-c],int(d1*1.33*SR),.5,.30); y=y*.75+.5*tubo(y,int(d2*SR),.45,.5); o[:,c]=y
    fc=np.clip(700+rpm*.38+3600*gas,600,8200); o=np.stack([pasobajo(np.ascontiguousarray(o[:,c]),fc,SR) for c in(0,1)],1); o=np.tanh(o*(.55+.55*gas)[:,None])*.9; b=fil(o,28,150)*.95; me=.5*(o+o[:,::-1]); o=o*.72+me*.28+b
    ad=fil(r.normal(size=(n,2)),900,5200)*(.008+.030*gas*np.clip(rpm/7000,0,1))[:,None]*(1+.6*np.sin(2*np.pi*ph*4))[:,None]; sil=np.sin(2*np.pi*ph*11.5)*.012*np.clip(rpm/6000,0,1)**2; return fil(o+ad+sil[:,None],26)
def sala(x,T=1.5,mez=.25,bri=3800,sem=3,pre=.012): # reverberación
    r=np.random.default_rng(sem); m=int(T*1.25*SR); t=np.arange(m)/SR; h=r.normal(size=(m,2))*(10**(-3*t/T))[:,None]; h=fil(h,120,bri); h*=np.clip(t/.004,0,1)[:,None]; h/=np.sqrt((h**2).sum(0)); w=np.stack([fftconvolve(x[:,c],h[:,c])[:len(x)] for c in(0,1)],1); d=int(pre*SR); w=np.vstack([np.zeros((d,2)),w[:-d]]); return x*(1-mez*.5)+w*mez
def clic(r,g=1.,grande=0.): # pieza de metal que encaja
    m=int((.10+.35*grande)*SR); t=np.arange(m)/SR; s=np.zeros(m); f0=(1500+2600*r.random())*(1-.72*grande)
    for q in(1,1.52,2.31,2.94,4.1): s+=np.sin(2*np.pi*f0*q*(1+.012*r.normal())*t+r.random()*6)*np.exp(-t/((.0075+.024*grande)*(1.4-.2*q)*(.6+.8*r.random())))*(.55/q)*(.5+.5*r.random())
    s+=fil(r.normal(size=m),1800,9000)*np.exp(-t/.0024)*1.7+fil(r.normal(size=m),500,2600)*np.exp(-t/.009)*(.5+.9*grande); s+=np.sin(2*np.pi*(95+70*r.random())*t)*np.exp(-t/.030)*(.25+1.3*grande); d=int((.018+.014*r.random())*SR); e=np.zeros(m); e[d:]=s[:-d]*.38; s=(s+e)*g; p=r.random()*1.5+.25; p=p/2; return np.stack([s*np.sqrt(1-p),s*np.sqrt(p)],1)
def soplo(d,f0,f1,r,forma=1.6): # barrido de aire
    m=int(d*SR); t=np.arange(m)/m; x=r.normal(size=(m,2)); B=[(f0*(f1/f0)**u) for u in np.linspace(0,1,9)]; o=np.zeros((m,2))
    for i,f in enumerate(B): o+=fil(x,f*.6,min(f*1.6,20000))*np.exp(-((t-i/8)/.09)**2)[:,None]
    return o*(np.sin(np.pi*t**forma)**1.4)[:,None]
def golpe(r,f=46,T=1.1,g=1.): # impacto grave
    m=int(T*2.2*SR); t=np.arange(m)/SR; s=np.sin(2*np.pi*(f*t+f*1.6*.05*(1-np.exp(-t/.05))))*np.exp(-t/(T*.42))+fil(r.normal(size=m),40,260)*np.exp(-t/.11)*2.2+fil(r.normal(size=m),900,6000)*np.exp(-t/.018)*.35; s*=np.minimum(1,t/.002)*g; return np.stack([s,s],1)
