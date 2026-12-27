# banda de sonido (efectos, sin música) del coche pulido: python sonido_coche.py <info piezas.json> salida.wav
import sys,json,numpy as np,soundfile as sf; from motor_son import *
I=json.load(open(sys.argv[1])); seat=sorted(I['seat']); FPS=24; ST=np.array([0,72,340,418,510])/FPS; FIN=622/FPS; TOT=699/FPS; n=int(TOT*SR); r=np.random.default_rng(4); A=np.zeros((n,2)); T=np.arange(n)/SR
def pon(s,t,g=1.,B=None):
    B=A if B is None else B; i=int(t*SR); 
    if i<0: s=s[-i:]; i=0
    k=min(len(s),n-i)
    if k>0: B[i:i+k]+=s[:k]*g
env=lambda P:curva(P,n)[:,None]
# aire de la sala y grave de fondo
A+=fil(r.normal(size=(n,2)),70,240)*env([(0,0),(.4,.05),(3,.06),(12.5,.07),(13.7,.10),(14.2,.03),(25.5,.03),(26,.0),(TOT,0)]); A+=fil(r.normal(size=(n,2)),2500,9000)*env([(0,.0),(.5,.006),(12.9,.010),(13.7,.03),(13.9,.004),(TOT,0)])
sub=np.sin(2*np.pi*np.cumsum(curva([(0,33),(3,36),(9,40),(13.6,58),(13.8,30),(TOT,30)],n))/SR); A+=sub[:,None]*(1+.35*np.sin(T*2.2))[:,None]*env([(0,0),(.6,.06),(3,.035),(8,.04),(12.4,.08),(13.72,.20),(13.85,0),(TOT,0)])
# prólogo: chispa
pon(soplo(.62,300,5200,r,2.4),-.04,.16); pon(golpe(r,44,1.3),.56,.36)
# cada pieza encaja
C=np.zeros((n,2)); gr=[a for i,a in enumerate(seat) if i==0 or a-seat[i-1]>.15]
for i,a in enumerate(seat[:-1]): b=a in gr or i%9==0; pon(clic(r,1.,.55 if b else 0.),ST[1]+a,(.42 if b else .19)*(.7+.5*r.random()),C)
for a,b,g in((2.4,.45,.10),(4.6,.45,.10),(6.05,.45,.10),(7.45,.45,.10)): pon(soplo(b,400,3000,r),ST[1]+a-.22,g)
pon(clic(r,1.,1.),ST[1]+seat[-1]-.005,.75,C); A+=sala(C,1.1,.42,6500)
# motor
t0=ST[1]+10.75; e,s,c=ST[2],ST[3],ST[4]
RP=[(t0-.05,0),(t0+.03,500),(t0+.16,1500),(t0+.36,4300),(t0+.50,3600),(e+.18,2100),(e+.34,1700),(e+.40,2600),(e+.72,6900),(e+.88,7000),(e+1.25,3600),(e+1.75,1500),(e+1.98,1450),(e+2.05,2700),(e+2.42,7400),(e+2.62,7500),(e+3.05,3600),(s+.30,1500),(s+.95,1300),(s+1.30,3400),(s+1.55,5400),(s+2.15,7900),(s+2.55,8100),(s+2.66,5500),(s+3.60,7900),(s+3.80,8000),(c+.02,6100),(c+1.55,7950),(c+1.64,6000),(c+3.35,7800),(c+3.44,6250),(FIN-.02,7300),(FIN+.5,5200),(TOT,3000)]
GA=[(t0-.05,0),(t0+.02,.9),(t0+.40,1),(t0+.50,.08),(e+.33,.08),(e+.38,1),(e+.86,1),(e+.95,.02),(e+1.96,.06),(e+2.02,1),(e+2.60,1),(e+2.70,.02),(s+.90,.06),(s+1.15,.8),(s+1.5,1),(s+2.54,1),(s+2.58,.1),(s+2.68,1),(s+3.8,1),(c+1.53,1),(c+1.57,.1),(c+1.66,1),(c+3.33,1),(c+3.37,.1),(c+3.46,1),(FIN,.9),(TOT,.3)]
rpm=np.maximum(curva(RP,n),0); gas=np.clip(curva(GA,n),0,1); on=T>t0-.02; m=np.zeros((n,2)); q=motor(np.maximum(rpm[on],180),gas[on]); m[on]=q
niv=env([(t0-.03,0),(t0+.02,1),(e+.3,.85),(e+.42,1.),(e+3.1,.85),(s+.2,.75),(s+1.5,1.),(s+2.1,.80),(s+2.9,.46),(s+3.72,.22),(c-.02,.22),(c+.05,.62),(c+4.0,.66),(FIN-.05,.55),(FIN+.35,.0),(TOT,0)]); m*=niv
tu=sala(m,1.9,.55,3600); lej=np.clip(env([(s+1.6,0),(s+3.7,1),(c,1),(c+.04,0),(TOT,0)]),0,1); tu=tu*(1-lej)+sala(fil(m,None,1500),2.4,.8,2200)*lej*1.3; ca=sala(m,.7,.16,5000); w=(T>c)[:,None]; w=fil(w.astype(float),None,40,1); A+=(tu*(1-w)+ca*w)*.86
# arranque, ondas, neumáticos, viento y transiciones
pon(golpe(r,40,1.3),t0,.34); pon(golpe(r,50,.7),e+.36,.18); pon(golpe(r,46,.8),e+2.0,.20); pon(golpe(r,42,1.0),s+1.55,.26)
for a,g in((e-.10,.20),(s-.10,.20)): pon(soplo(.62,500,4200,r),a-.18,g)
mm=int(1.0*SR); t=np.arange(mm)/SR; ch=(np.sin(2*np.pi*np.cumsum(930+90*np.sin(t*31)+160*r.normal(size=mm).cumsum()/np.sqrt(np.arange(1,mm+1))*.05)/SR)*.5+fil(r.normal(size=mm),700,2600)*.8)*np.clip(t/.05,0,1)*np.clip((1.-t)/.55,0,1); pon(np.stack([ch,np.roll(ch,130)],1),s+1.28,.050)
vi=fil(r.normal(size=(n,2)),160,1500)*(1+.25*np.sin(T*5.1))[:,None]*env([(c-.02,0),(c+.03,.16),(c+3.6,.20),(FIN-.2,.30),(FIN+.10,0),(TOT,0)]); A+=vi
for a in np.arange(c+.15,FIN-.2,.33): pon(soplo(.16,900,350,r,1.),a,.055)
pon(soplo(1.5,200,7000,r,2.6),FIN-1.42,.26); pon(golpe(r,38,1.8),FIN+.02,.44); x=soplo(1.8,6000,700,r,.45); pon(x,FIN+.03,.09)
# voz delante: el resto baja mientras habla
vz,sr=sf.read(sys.path[0]+'/voz-opus.wav',always_2d=True)
if sr!=SR: from scipy.signal import resample_poly; vz=resample_poly(vz,SR,sr,axis=0)
if vz.shape[1]==1: vz=np.repeat(vz,2,1)
V=np.zeros((n,2)); pon(vz,.35,1.,V); ev=fil(np.abs(V).max(1),None,5,1); ev=np.clip(ev/max(ev.max(),1e-6)*2.2,0,1)[:,None]; A*=1-.62*ev
A=np.tanh(A*1.35)*.80; A/=max(1,np.abs(A).max()/.86); O=A+V*.95; O=np.tanh(O*1.05)/np.tanh(1.05); O*=min(1,.89/np.abs(O).max()); O*=np.clip((TOT-T)/.5,0,1)[:,None]; sf.write(sys.argv[2],O.astype(np.float32),SR,subtype='PCM_16'); sf.write(sys.argv[2][:-4]+'_sinvoz.wav',(A*min(1,.89/np.abs(A).max())*np.clip((TOT-T)/.5,0,1)[:,None]).astype(np.float32),SR,subtype='PCM_16'); print('SONIDO',round(TOT,2),'pico',np.abs(O).max())
