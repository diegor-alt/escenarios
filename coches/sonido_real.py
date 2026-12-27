# sonido del coche pulido con grabaciones: motor (muestras de 458), metal y herramientas CC0, neumáticos, turbo. Uso: sonido_real.py info.json salida.wav
import sys,json,glob,subprocess,os,numpy as np,soundfile as sf; from scipy.signal import resample_poly; from motor_son import *
D='/tmp/claude-0/s/805329790446/scratchpad/car/son2/dl/'; F={os.path.basename(f):f for f in glob.glob(D+'Robj1925_free-sfx-library/sounds/**/*',recursive=True)+glob.glob(D+'ext/*')}
CA={}
def lee(f,ch=2):
    if (f,ch) not in CA: CA[f,ch]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch).astype(float)
    return CA[f,ch]
seat=sorted(json.load(open(sys.argv[1]))['seat']); FPS=24; ST=np.array([0,72,340,418,510])/FPS; FIN=622/FPS; TOT=699/FPS; n=int(TOT*SR); r=np.random.default_rng(8); A=np.zeros((n,2)); T=np.arange(n)/SR
def pon(s,t,g=1.,B=None):
    B=A if B is None else B; i=int(t*SR)
    if i<0: s=s[-i:]; i=0
    k=min(len(s),n-i)
    if k>0: B[i:i+k]+=s[:k]*g
env=lambda P:curva(P,n)[:,None]
def m(nom,tono=1.,pan=0.,dur=None,pico=True,umb=.35): # muestra alineada a su golpe
    x=lee(F[nom]); a=np.abs(x).max(1); i=np.flatnonzero(a>a.max()*umb)[0] if pico else np.flatnonzero(a>a.max()*.05)[0]; i=max(0,i-int(.003*SR)); x=x[i:]; 
    if dur: x=x[:int(dur*SR)]
    if tono!=1: q=np.arange(0,len(x)-1,tono); x=np.stack([np.interp(q,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    x=x/np.abs(x).max(); k=min(len(x),int(.02*SR)); x=x.copy(); x[-k:]*=np.linspace(1,0,k)[:,None]; x[:48]*=np.linspace(0,1,48)[:,None]; return x*np.array([1-max(0,pan),1+min(0,pan)])
# sala y prólogo: el coche revienta en 118 piezas
A+=fil(r.normal(size=(n,2)),70,240)*env([(0,0),(.4,.035),(13.5,.045),(14.2,.02),(26,0),(TOT,0)])
P=np.zeros((n,2)); pon(m('whoosh-medium-hard.wav',.8,pico=False),.22,.5,P); pon(m('explosion-big-1.wav',1.,pico=False),.52,.9,P); pon(m('explosive-impact-whoosh.wav'),.55,.6,P); pon(m('metal_slam_01.ogg',.8),.56,.8,P); pon(m('metal-hammer-hit-1.wav',.8),.57,.45,P)
for i in range(26): a=.60+1.9*r.random()**1.7; pon(m(r.choice(['metal_falling_02.ogg','bfh1_metal_falling_02.ogg','bfh1_metal_falling_03.ogg','bfh1_metal_falling_04.ogg','bfh1_metal_hit_01.ogg','metal_hit_02.ogg','hammer_02.ogg','misc_12.ogg']),r.uniform(.75,1.3),r.uniform(-.8,.8)),a,.34*np.exp(-(a-.6)/1.0),P)
A+=sala(P,1.8,.45,5500)
# cada pieza, con su grabación según lo que es
MOT=['hammer_01.ogg','hammer_04.ogg','metal_hit_01.ogg','metal_hit_04.ogg','tools_05.ogg','tools_08.ogg','tools_10.ogg','bfh1_metal_hit_03.ogg','bfh1_metal_hit_06.ogg','misc_14.ogg']; PES=['impactMetal_heavy_000.ogg','impactMetal_heavy_001.ogg','impactMetal_heavy_003.ogg','impactPlate_heavy_000.ogg','impactPlate_heavy_002.ogg']
RUE=['impactPlate_heavy_001.ogg','impactPlate_heavy_003.ogg','impactPlate_medium_003.ogg','sfx100v2_metal_hit_01.ogg','bfh1_metal_hit_02.ogg','bfh1_metal_hit_05.ogg']; CLI=['Ratchet Muted 1.wav','tools_12.ogg','hammer_03.ogg','metal_hit_05.ogg','misc_17.ogg','sfx100v2_metal_06.ogg','Click Button 3.wav']
CHA=['Good Thunk.wav','metal_01.ogg','metal_04.ogg','metal_05.ogg','impactPlate_medium_001.ogg','impactPlate_medium_002.ogg','misc_15.ogg']; CAR=['metal_sheet_01.ogg','metal_sheet_02.ogg','metal_sheet_04.ogg','metal_sheet_05.ogg','bfh1_metal_hit_04.ogg','bfh1_metal_hit_06.ogg','metal_hit_01.ogg','impactMetal_medium_003.ogg']; GRA=['metal_07.ogg','metal_08.ogg','metal_09.ogg','metal_slam_01.ogg','impactPlate_heavy_004.ogg']
C=np.zeros((n,2)); W=np.zeros((n,2)); o=ST[1]; ult=-1; pr=np.array(seat); al=lambda L:L[r.integers(len(L))]
for i,a in enumerate(seat[:-1]):
    h=min(a-seat[i-1] if i else 1,.4); g=np.clip(.42+1.6*h,.42,1.); pa=r.uniform(-.55,.55); to=r.uniform(.9,1.12); t=o+a
    if a<4.6: pon(m(al(MOT),to,pa),t,.62*g,C); pon(m(al(PES),to*.9,pa*.4),t,.50*g,C)
    elif a<6.06: pon(m(al(RUE),to,pa*.6),t,.62*g,C); pon(m(al(CLI),to,pa),t+.006,.44*g,C)
    elif a<7.45: pon(m(al(CHA),to,pa*.6),t,.60*g,C); pon(m(al(CLI),to*.95,pa),t+.004,.40*g,C)
    else: pon(m(al(CAR),to,pa),t,.52*g,C); (pon(m(al(GRA),to,pa*.4),t,.50,C) if i%5==0 or h>.1 else None)
    if a-ult>.16: pon(m(al(['whoosh-fast-hard.wav','whoosh-fast-medium.wav','quick-air-whoosh.wav']),r.uniform(.7,1.05),-pa,pico=False),t-.17,.30,W); ult=a # la pieza llega volando
# carracas entre piezas del motor y pistola de impacto en la rueda y en el chasis
for a,no,d,g in((2.78,'Ratchet Harsh 1.wav',.42,.34),(3.70,'Ratchet Harsh 2.wav',.30,.30),(4.48,'Ratchet Harsh 3.wav',.50,.34)): pon(m(no,1.05,.25,d,False),o+a,g,C)
def pistola(d,g):
    s=np.zeros((int((d+.3)*SR),2)); mm=int(d*SR); q=np.arange(mm)/SR
    for k,a in enumerate(np.arange(0,d,1/27.)): x=m(('hammer_02.ogg','hammer_03.ogg')[k%2],r.uniform(.95,1.05),dur=.10); i=int(a*SR); s[i:i+len(x)]+=x*.55*(.8+.3*r.random())
    s[:mm]+=(fil(r.normal(size=(mm,2)),1200,7000)*.10+np.sign(np.sin(2*np.pi*np.cumsum(180+420*np.minimum(1,q/.12))/SR))[:,None]*.035)*np.clip((d-q)/.05,0,1)[:,None]; pon(m('compressed-air-whoosh.wav',1.5,dur=.2),0,0); return s*g
for a,d in((4.86,.34),(6.24,.26),(6.50,.20)): pon(pistola(d,.62),o+a,1.,C)
f=o+seat[-1]; pon(m('metal_slam_01.ogg',.85),f,.85,C); pon(m('Good Thunk.wav',.9),f,.8,C); pon(m('metal_close_01.ogg',1.),f,.45,C); pon(m('Flashlight Clicky 1.wav',1.,dur=.3),f+.05,.4,C)
C=fil(C,45); C=np.tanh(C*2.1)*.92; A+=sala(C,1.0,.26,8000)*.95+sala(W,1.0,.3,6000)
# ---- motor: capas grabadas que se funden por vueltas y acelerador
t0=o+10.75; e,s,c=ST[2],ST[3],ST[4]
RP=[(t0-.05,300),(t0+.03,900),(t0+.16,2400),(t0+.36,5600),(t0+.50,5000),(e+.18,2900),(e+.34,2300),(e+.40,3200),(e+.72,7900),(e+.88,8300),(e+1.25,5000),(e+1.75,2500),(e+1.98,2300),(e+2.05,3400),(e+2.42,8300),(e+2.62,8700),(e+3.05,5000),(s+.30,2500),(s+.95,2200),(s+1.30,4300),(s+1.55,6000),(s+2.15,8300),(s+2.55,8700),(s+2.66,6200),(s+3.60,8300),(s+3.80,8500),(c+.02,6500),(c+1.55,8600),(c+1.64,6600),(c+3.35,8600),(c+3.44,6900),(FIN-.02,8500),(FIN+.5,6000),(TOT,4000)]
GA=[(t0-.05,0),(t0+.02,.9),(t0+.40,1),(t0+.50,.08),(e+.33,.08),(e+.38,1),(e+.86,1),(e+.95,.02),(e+1.96,.06),(e+2.02,1),(e+2.60,1),(e+2.70,.02),(s+.90,.06),(s+1.15,.8),(s+1.5,1),(s+2.54,1),(s+2.58,.1),(s+2.68,1),(s+3.8,1),(c+1.53,1),(c+1.57,.1),(c+1.66,1),(c+3.33,1),(c+3.37,.1),(c+3.46,1),(FIN,.9),(TOT,.3)]
rpm=np.maximum(curva(RP,n),300); gas=np.clip(curva(GA,n),0,1); G=D+'markeasting_engine-audio/public/audio/'; g4=lambda p:glob.glob(G+'458/'+p+' {*')[0]
def capa(f,r0): # bucle sin costura leído a la velocidad de las vueltas
    x=lee(f); x=x/x.std(); k=int(.25*SR); w=np.sin(np.linspace(0,np.pi/2,k))[:,None]; y=x[k:].copy(); y[-k:]=y[-k:]*w[::-1]+x[:k]*w; L=len(y); q=(np.cumsum(rpm/r0)+L*.3)%L; i=q.astype(int); fr=(q-i)[:,None]; j=lambda d:y[(i+d)%L]; a,b,cc,d=j(-1),j(0),j(1),j(2); return b+.5*fr*(cc-a+fr*(2*a-5*b+4*cc-d+fr*(3*(b-cc)+d-a)))
def mezcla(L): # reparto a potencia constante entre capas vecinas
    ce=np.log([q for _,q in L]); lr=np.clip(np.log(rpm),ce[0],ce[-1]); o=np.zeros((n,2))
    for k,(f,q) in enumerate(L): h=np.interp(lr,ce,np.eye(len(L))[k]); o+=capa(f,q)*np.sin(h*np.pi/2)[:,None]
    return o
on=mezcla([(G+'BAC_Mono_onlow.wav',1710),(g4('mid_res_2'),5820),(g4('power_2'),7670)]); off=mezcla([(G+'BAC_Mono_offlow.wav',1665),(g4('off_midhigh'),7020),(g4('off_higher'),7950)]); gs=fil(gas,None,18,1)[:,None]; gs=np.clip(gs,0,1); M=on*np.sin(gs*np.pi/2)+off*np.cos(gs*np.pi/2)*.62; M=M*.23*(.55+.45*np.clip(rpm/7500,0,1))[:,None]; M+=fil(M,45,170)*.55; lim=1-.55*((rpm>8450)&(gas>.8)&(np.sin(2*np.pi*19*T)>.2)); M*=fil(lim,None,90,1)[:,None]
# al soltar gas: petardeo del escape y descarga del turbo
SU=[t0+.45,e+.90,e+2.64,s+2.56,c+1.55,c+3.35]; U=np.zeros((n,2))
for k,a in enumerate(SU):
    lar=k in(1,2)
    for _ in range(11 if lar else 3): pt=a+.05+(.75 if lar else .12)*r.random(); mm=int(.09*SR); q=np.arange(mm)/SR; x=(r.normal(size=mm)*np.exp(-q/.006)+2.2*np.sin(2*np.pi*(120*q-300*q*q))*np.exp(-q/.018))*np.minimum(1,q/.0006); pon(np.stack([x,np.roll(x,20)],1),pt,(.13+.17*r.random())*(1 if lar else .7),M)
    d=.62 if lar else .30; mm=int(d*SR); q=np.arange(mm)/SR; x=r.normal(size=(mm,2)); al2=np.clip(q/(d*.8),0,1)[:,None]; b=fil(x,3200,9500)*(1-al2)+fil(x,1100,4200)*(.35+.65*al2); fl=.62+.38*np.sin(2*np.pi*np.cumsum(30-12*q/d)/SR) if lar else 1; b=b*(np.minimum(1,q/.006)*np.exp(-q/(d*.42))*fl)[:,None]; pon(b,a,.30 if lar else .20,U); pon(m('compressed-air-whoosh.wav',1.3,pico=False),a-.02,.26 if lar else .14,U)
# silbido del turbo: carga con el gas, se vacía de golpe
bo=np.zeros(n); v=0.; ob=gas*np.clip((rpm-2600)/4200,0,1)
for i in range(0,n,48): v+=(ob[i]-v)*(1-np.exp(-.001/(.16 if ob[i]>v else .07))); bo[i:i+48]=v
bo=fil(bo,None,30,1); fr=2600+6200*bo; ph=2*np.pi*np.cumsum(fr*(1+.004*np.sin(2*np.pi*7*T)))/SR; si=(np.sin(ph)+.35*np.sin(ph*1.5+1))*bo**1.6; ru=fil(r.normal(size=(n,2)),2500,9000)*(bo**2)[:,None]; U+=si[:,None]*.040+ru*.05
niv=env([(t0-.03,0),(t0+.02,1),(e+.3,.8),(e+.42,1.),(e+3.1,.85),(s+.2,.75),(s+1.5,1.),(s+2.1,.85),(s+2.9,.55),(s+3.72,.28),(c-.02,.28),(c+.05,.80),(c+4.0,.85),(FIN-.05,.75),(FIN+.35,0),(TOT,0)]); M=(M+U*.9)*niv
lej=np.clip(env([(s+1.6,0),(s+3.7,1),(c,1),(c+.04,0),(TOT,0)]),0,1); A+=(sala(M,1.5,.34,4800)*(1-lej)+sala(fil(M,None,1900),2.4,.75,2400)*lej*1.3)*1.0
# arranque (motor de arranque), neumáticos, viento y salida
mm=int(.34*SR); q=np.arange(mm)/SR; x=fil(np.sign(np.sin(2*np.pi*np.cumsum(260+60*np.sin(2*np.pi*11*q))/SR))*.5+r.normal(size=mm)*.5,300,2600)*(.55+.45*np.sin(2*np.pi*11*q))*np.clip((.34-q)/.04,0,1)*np.minimum(1,q/.01); pon(np.stack([x,x],1),t0-.26,.20); pon(golpe(r,42,1.0),t0,.26); pon(golpe(r,48,.6),e+.40,.18); pon(golpe(r,48,.6),e+2.04,.18); pon(golpe(r,42,.9),s+1.4,.2)
Q=np.zeros((n,2)); pon(m('Skid2.wav',1.,.1,pico=False),s+1.20,.42,Q); pon(m('Skid7.wav',1.12,-.2,pico=False),s+1.34,.30,Q); A+=sala(Q,1.5,.4,5000)
for a,g in((o+2.40-.22,.34),(o+4.60-.22,.30),(o+6.05-.22,.30),(o+7.45-.20,.34),(e-.20,.55),(s-.14,.40),(c-.16,.50)): pon(m('whoosh-medium-hard.wav',.85,pico=False),a,g)
A+=fil(r.normal(size=(n,2)),160,1500)*(1+.25*np.sin(T*5.1))[:,None]*env([(c-.02,0),(c+.03,.09),(c+3.6,.12),(FIN-.2,.2),(FIN+.1,0),(TOT,0)]); pon(soplo(1.5,200,7000,r,2.6),FIN-1.42,.22); pon(golpe(r,38,1.8),FIN+.02,.42)
vz,sr=sf.read('/home/user/coches/voz-opus.wav',always_2d=True); vz=resample_poly(vz,SR,sr,axis=0) if sr!=SR else vz; vz=np.repeat(vz,2,1) if vz.shape[1]==1 else vz; V=np.zeros((n,2)); pon(vz,.35,1.,V); ev=fil(np.abs(V).max(1),None,5,1); ev=np.clip(ev/ev.max()*2.2,0,1)[:,None]
np.savez(sys.argv[2][:-4]+'.npz',C=C[:,0].astype(np.float32),M=M[:,0].astype(np.float32),rpm=rpm[::480])
X=A*(1-.55*ev)*1.25; X=np.tanh(X)*.86+V*.92; X=np.tanh(X*1.05)/np.tanh(1.05); X*=min(1,.89/np.abs(X).max())*1.; X*=np.clip((TOT-T)/.5,0,1)[:,None]; sf.write(sys.argv[2],X.astype(np.float32),SR,subtype='PCM_16')
for a,b,z in((0,3,'explosión'),(5.4,13.6,'piezas'),(e,s,'escape'),(s,c,'salida'),(c,FIN,'carretera'),(FIN+.5,TOT-.5,'final')): w=X[int(a*SR):int(b*SR)]; print(z,'rms dB',round(20*np.log10(w.std()+1e-9),1),'pico',round(np.abs(w).max(),2))
