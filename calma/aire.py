# ambiente natural propio, en bucle. aire.py salida.wav T viento hojas grillos agua buho nieve bambu fuego semilla
import sys,numpy as np; import scipy.io.wavfile as wf; from scipy.signal import butter,sosfiltfilt
F=48000; sal=sys.argv[1]; T=float(sys.argv[2]); o=dict(a.split('=') for a in sys.argv[3:]); g=lambda k:float(o.get(k,0)); r=np.random.default_rng(int(g('sem'))+1); N=int(T*F); t=np.arange(N)/F
def nz(lo,hi,pend=1.): # ruido periódico: el bucle no se nota
    f=np.fft.rfftfreq(N,1/F); A=np.zeros(len(f)); m=f>0; A[m]=1/(f[m]/300)**pend; A*=1/(1+(lo/np.maximum(f,1))**6)/(1+(f/hi)**6); x=np.fft.irfft(A*np.exp(2j*np.pi*r.random(len(f))),N); return x/x.std()
def onda(n0,n1,k=5,e=1.): y=sum(np.sin(2*np.pi*r.integers(n0,n1+1)*t/T+r.random()*6.28) for _ in range(k))/k**.5; y=(y-y.min())/(y.max()-y.min()); return y**e
def st(f): return np.stack([f(),f()],1)
raf=onda(1,4,4,1.3); y=np.zeros((N,2))
y+=g('viento')*(st(lambda:nz(60,420,1.1))*(.35+.65*raf)[:,None]+.35*st(lambda:nz(250,1100,.8))*(raf**2)[:,None])
y+=g('hojas')*st(lambda:nz(1400,8500,.35)*(.25+.75*onda(6,30,8,1.5)))*(.18+.82*raf**1.4)[:,None]*.55
def pega(x,i,p,a):
    j=(i+np.arange(len(x)))%N; y[j,0]+=x*a*np.sqrt((1-p)/2); y[j,1]+=x*a*np.sqrt((1+p)/2)
if g('grillos'):
    for c in range(7):
        f=r.uniform(3900,5100); per=T/round(T/r.uniform(.55,1.15)); np_=r.integers(3,5); p=r.uniform(-.9,.9); a=g('grillos')*r.uniform(.05,.28); d=int(.017*F); e=np.hanning(d); s=np.sin(2*np.pi*f*np.arange(d)/F)*e; ph=r.random()*per
        for k in range(round(T/per)):
            for q in range(np_): pega(s,int((ph+k*per+q*.031)*F),p,a*(.8+.4*r.random()))
if g('agua'):
    for k in range(int(T/2.6)): pass
    w=onda(3,7,4,1.6); y+=g('agua')*(st(lambda:nz(180,1300,.9))*(.25+.75*w)[:,None]*.8+st(lambda:nz(900,5000,.6)*onda(9,40,8,2.5))*(.15+.85*w**1.5)[:,None]*.5)
if g('mar'):
    m=round(T/7.5); u=(t*m/T)%1; e=np.where(u<.35,(u/.35)**2,np.exp(-(u-.35)*4.2)); y+=g('mar')*(st(lambda:nz(70,900,.9))*(.2+.8*e)[:,None]+st(lambda:nz(900,7000,.5))*(e**1.6)[:,None]*.6)
if g('buho'):
    for k,(t0,p) in enumerate(((T*.22,-.6),(T*.69,.7))):
        for q,(dt,du,f) in enumerate(((0,.28,390),(.55,.16,380),(.80,.16,380),(1.10,.62,372))): n=int(du*F); z=np.arange(n)/F; s=np.sin(2*np.pi*np.cumsum(f*(1+.03*np.sin(np.pi*z/du)))/F)*np.sin(np.pi*z/du)**.8; pega(s,int((t0+dt)*F),p,g('buho')*(.16 if k else .10))
if g('fuego'):
    for k in range(int(T*9)): n=int(r.uniform(.002,.012)*F); s=r.normal(0,1,n)*np.exp(-np.arange(n)/n*5); pega(s,r.integers(0,N),r.uniform(-.4,.4),g('fuego')*r.random()**3*1.2)
    y+=g('fuego')*.25*st(lambda:nz(80,500,1.)*(.6+.4*onda(8,30,6)))
if g('lluvia'): # manto suave y gotas sueltas contra el cristal
    y+=g('lluvia')*(st(lambda:nz(350,3200,.75))*.55+st(lambda:nz(2500,9000,.4)*(.75+.25*onda(10,40,8)))*.20)
    for k in range(int(T*26)):
        f=r.uniform(700,2600); n=int(r.uniform(.006,.022)*F); z=np.arange(n)/F; s=(np.sin(2*np.pi*f*z)*.6+r.normal(0,.5,n))*np.exp(-z/z[-1]*6); pega(s,r.integers(0,N),r.uniform(-.8,.8),g('lluvia')*r.random()**2.5*1.6)
if g('bambu'):
    for k in range(int(T*.5)): 
        f=r.uniform(260,620); n=int(.22*F); z=np.arange(n)/F; s=(np.sin(2*np.pi*f*z)+.5*np.sin(2*np.pi*f*2.7*z))*np.exp(-z*38)+r.normal(0,1,n)*np.exp(-z*300)*.3; pega(s,r.integers(0,N),r.uniform(-.8,.8),g('bambu')*r.uniform(.05,.3))
# reverberación al aire libre, circular
n=int(1.8*F); ir=np.zeros((N,2)); ir[:n]=r.normal(0,1,(n,2))*np.exp(-np.arange(n)/F*4.2)[:,None]; ir/=np.sqrt((ir**2).sum(0)); y=y+.22*np.fft.irfft(np.fft.rfft(y,axis=0)*np.fft.rfft(ir,axis=0),N,axis=0)
y/=np.sqrt((y**2).mean())/float(o.get('vol',.075)); wf.write(sal,F,(np.tanh(y)*32000).astype(np.int16))
