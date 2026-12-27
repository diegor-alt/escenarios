# música y efectos propios, hechos desde cero. sonido.py <salida_musica.wav> <salida_solo_efectos.wav>
import numpy as np,sys; from scipy.signal import butter,sosfilt,fftconvolve; import scipy.io.wavfile as wf
F=48000; G=dict(titulo=0.,ciudad=4.93,valle=10.93,tormenta=17.53,nubes=22.93); Z=G['nubes']+8.4; FN=Z+7.1; FIN=FN+8.0; N=int(FIN*F); rg=np.random.default_rng(4); B=.6; T0=G['ciudad']
mus=np.zeros((N+F*6,2)); fx=np.zeros((N+F*6,2)); kk=[]
def tt(d): return np.arange(int(d*F))/F
def fil(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,min(hi,23000)],'band',fs=F,output='sos')
    elif lo: s=butter(o,lo,'high',fs=F,output='sos')
    else: s=butter(o,min(hi,23000),'low',fs=F,output='sos')
    return sosfilt(s,x,axis=0)
def barre(x,f0,f1,q=.5,mode='band',n=48): # filtro que se mueve
    L=len(x); y=np.zeros(L+4096); h=max(L//n,256); w=np.hanning(2*h); xx=np.pad(x,(h,2*h)); y=np.zeros(len(xx))
    for i in range(0,L+h,h):
        u=min(i/L,1); f=f0*(f1/f0)**u; s=xx[i:i+2*h]; 
        if len(s)<2*h: break
        sp=np.fft.rfft(s*w); fr=np.fft.rfftfreq(2*h,1/F)+1e-3; g=np.exp(-(np.log(fr/f)/q)**2) if mode=='band' else 1/(1+(fr/f)**4)
        y[i:i+2*h]+=np.fft.irfft(sp*g,2*h)
    return y[h:h+L]
def env(d,a=.005,r=.1): t=tt(d); return np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def mete(b,x,t,g=1.,p=0.):
    i=int(t*F); 
    if i<0: x=x[-i:]; i=0
    if x.ndim==1: a=(p+1)*np.pi/4; x=np.stack([x*np.cos(a),x*np.sin(a)],1)*1.414
    x=x[:max(0,len(b)-i)]; b[i:i+len(x)]+=x*g
nz=lambda d:rg.normal(0,1,int(d*F))
hz=lambda m:440*2**((m-69)/12)
def st(d): return np.stack([nz(d),nz(d)],1)
def rev(x,d=2.4,lo=250,hi=7000,seed=1):
    r=np.random.default_rng(seed); t=tt(d); ir=r.normal(0,1,(len(t),2))*np.exp(-t*6.9/d)[:,None]*np.clip(t/.012,0,1)[:,None]; ir=fil(fil(ir,lo=lo),hi=hi); ir/=np.sqrt((ir**2).sum(0)); return np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
def sier(f,d,det=.0): t=tt(d); p=(f*(1+det)*t+rg.random())%1; return 2*p-1
def super_(f,d,n=7,an=.012):
    y=np.zeros((int(d*F),2))
    for i in range(n): x=sier(f,d,an*(i/(n-1)*2-1)); p=(i%2)*1.4-.7 if i else 0; y+=np.stack([x*(1-p*.6),x*(1+p*.6)],1)
    return y/n**.5
def bombo(g=1): d=.42; t=tt(d); f=47+140*np.exp(-t*38); return (np.sin(2*np.pi*np.cumsum(f)/F)*np.exp(-t*7.5)+.25*fil(nz(d),lo=2500)*np.exp(-t*260))*g*np.clip((d-t)/.03,0,1)
def palma(): d=.35; t=tt(d); e=sum(np.exp(-np.abs(t-k)*320)*(t>=k) for k in(0,.011,.023))+np.exp(-t*17)*.7; return fil(nz(d),900,7500)*e*.5
def hat(o=0): d=.05+.18*o; t=tt(d); return fil(nz(d),lo=8500)*np.exp(-t*(90-68*o))*.4
def tom(f=70,d=1.3): t=tt(d); fr=f*(1+.7*np.exp(-t*20)); return np.tanh((np.sin(2*np.pi*np.cumsum(fr)/F)*np.exp(-t*4)+.3*fil(nz(d),200,2500)*np.exp(-t*22))*1.5)
def pluck(f,d=.5,br=1.): t=tt(d); y=np.zeros((len(t),2)); s=super_(f,d,5,.008); e=np.exp(-t*9)[:,None]; return (fil(s,hi=900+2600*br)*.7+fil(s,hi=500))*e
def camp(f,d=2.5): t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t*(1.6+i*1.5)) for i,(r,a) in enumerate([(1,1),(2.0,.5),(3.01,.28),(5.4,.12)]))
# ------------ MÚSICA
AC=[(45,[57,60,64,71]),(41,[57,60,65,69]),(48,[55,60,64,71]),(43,[55,59,62,69])]; ME=[76,74,72,71,72,74,76,79]
def colchon(m,d,co,g=1.):
    y=sum(super_(hz(n),d,7,.010) for n in m); e=np.clip(tt(d)/.25,0,1)*np.clip((d-tt(d))/.25,0,1); return fil(y,hi=co,o=2)*e[:,None]*g
# título: colchón grave y latido
mete(mus,colchon([33,45,52,57],5.2,520),0,.10); mete(mus,colchon([57,64,71],3.4,1500)*np.clip(tt(3.4)/3.2,0,1)[:,None]**2,1.75,.085)
for t in(.45,1.75,2.9): mete(mus,tom(44,2.),t,.30)
sub=lambda f,d:np.sin(2*np.pi*np.cumsum(f)/F)
def subida(d): t=tt(d); u=t/d; x=barre(nz(d),300,7000,.6)*u**2.2; y=super_(220,d)*0; s=np.zeros(len(t)); f=110*2**(u*2); s=sum(np.sign(np.sin(2*np.pi*np.cumsum(f*k)/F))*.12 for k in(1,1.007,.993)); return x*.8+fil(s,hi=3500)*u**2
mete(mus,subida(1.9),T0-1.9,.30)
def golpe(g=1.): d=2.6; t=tt(d); f=36+70*np.exp(-t*9); return (np.sin(2*np.pi*np.cumsum(f)/F)*np.exp(-t*1.9)*1.1+fil(nz(d),hi=1800)*np.exp(-t*5)*.35)*g
def plato(d=3.): t=tt(d); return fil(st(d),lo=3800)*np.exp(-t*1.7)[:,None]*.25
nb=44
for b in range(nb+12):
    t=T0+b*B; c=(b//4)%4; ba,ac=AC[c]; 
    if t<G['tormenta']-.01: sec='A' if t<G['valle']-.01 else 'B'
    elif t<G['nubes']-.01: sec='T'
    elif b<nb: sec='N'
    else: sec='D'
    if b%4==0 or t in(G['tormenta'],): 
        d=4*B
        if sec in'AB': mete(mus,colchon(ac,d+.1,2300 if sec=='A' else 1700),t,.050)
        if sec=='T': mete(mus,colchon([ba-12,ba,ba+7]+ac[:2],d+.1,900),t,.12)
        if sec=='N': u=(b-30)/14; mete(mus,colchon([ba]+ac+[ac[0]+12],d+.2,900+2600*max(u,0)),t,.075)
        if sec=='D': mete(mus,colchon(ac+[ac[1]+12,ac[2]+12],d+.1,6500),t,.060)
    if sec in'AD' or (sec=='B' and b>=11): 
        mete(mus,bombo(),t,.62); kk.append(t)
        if (b%2)==1: mete(mus,palma(),t,.42)
        for k in range(4): mete(mus,hat(k==2),t+k*B/4,(.16,.09,.24,.09)[k],.25*(-1)**k)
        for k in(1,2,3): f=hz(ba-12+(12 if k==3 else 0)); x=fil(sier(f,B/4)+sier(f,B/4,.006),hi=420+500*(sec=='D'))*env(B/4,.004,.05); mete(mus,x+.9*np.sin(2*np.pi*f*tt(B/4))*env(B/4,.004,.04),t+k*B/4,.26)
    if sec in'ABD' or (sec=='N' and b>=34):
        for k in range(4):
            n=ac[[0,2,1,3][(k+b)%4]]+12*(1+(b+k)%2*(sec!='B')); mete(mus,pluck(hz(n),.5,1. if sec in'AD' else .45),t+k*B/4,(.105 if sec!='N' else .05*(b-32)/10+.02),0)
    if sec=='T':
        if (b%2)==0 or b%4==3: mete(mus,tom(52,1.6),t,.62); mete(mus,tom(78,1.),t+B*.75,.28,.4)
        x=fil(super_(hz(ba-12),B*.9),hi=700)*np.clip(tt(B*.9)/.03,0,1)[:,None]*np.exp(-tt(B*.9)*2.5)[:,None]; mete(mus,np.tanh(x*2.2),t,.18)
    if sec=='D':
        x=sum(super_(hz(n+12),.42,7,.014) for n in ac); mete(mus,fil(x,hi=7500)*np.exp(-tt(.42)*8)[:,None],t,.075); m=ME[(b-nb)%8]; mete(mus,fil(super_(hz(m),B*.9,5,.01),hi=5200)*env(B*.9,.006,.15)[:,None],t,.085)
        mete(mus,fil(super_(hz(m+(3 if b%2 else -2)),B*.4,5,.01),hi=4200)*env(B*.4,.006,.1)[:,None],t+B*.5,.055)
for i,n in enumerate([69,76,72,81,79,76,72,74]): mete(mus,camp(hz(n),3),G['nubes']+.9+i*B,.050,.5*(-1)**i)
for t in(T0,G['valle'],G['tormenta'],Z): mete(mus,golpe(),t,.55); mete(mus,plato(),t,.8)
mete(mus,golpe(),G['nubes']+5.4,.5); mete(mus,subida(2.4),Z-2.4,.34); mete(mus,subida(1.2),G['valle']-1.2,.16); mete(mus,subida(1.2),G['tormenta']-1.2,.16)
for k in range(16): mete(mus,palma(),Z-2.4+k*.15,.06+.20*(k/16)**2)
t=FN+.1; mete(mus,golpe(),t,.6); mete(mus,plato(4.),t,.7); mete(mus,colchon([33,45,52,57,60,64],5.2,1500)*np.linspace(1,.35,int(5.2*F))[:,None],t,.095)
for i,n in enumerate([76,72,69,71,64,69]): mete(mus,camp(hz(n),3.4),t+.6+i*B*1.5,.075,.4*(-1)**i)
sc=np.ones(len(mus)); t_=tt(.34); du=1-.62*np.exp(-t_*9)*np.clip((.34-t_)/.06,0,1)
for t in kk: i=int(t*F); sc[i:i+len(du)]=np.minimum(sc[i:i+len(du)],du)
bo=np.zeros_like(mus); 
mus=mus*(sc[:,None]*.8+.2)+0*bo; mus=mus+.20*rev(fil(mus,lo=280),2.6)
# ------------ EFECTOS
def tecla(): d=.09; t=tt(d); f=rg.uniform(1700,2600); return (fil(nz(d),1200,9000)*np.exp(-t*210)*.8+np.sin(2*np.pi*f*t)*np.exp(-t*160)*.35+np.sin(2*np.pi*rg.uniform(150,200)*t)*np.exp(-t*70)*.6+np.roll(fil(nz(d),2500,9000)*np.exp(-t*260)*.3,int(.045*F)))
def pasa(d,f0=250,f1=2500,pk=.6): t=tt(d); u=t/d; e=np.where(u<pk,(u/pk)**2.2,((1-u)/(1-pk))**1.6); a=barre(nz(d),f0,f1,.7)*e; b=barre(nz(d),f0*1.1,f1,.7)*e; return np.stack([a*(1.2-u*.7),b*(.5+u*.7)],1)*2.
def portal(): d=1.25; t=tt(d); u=t/d; e=np.clip(u/.45,0,1)**2*np.clip((1-u)/.5,0,1)**1.3; s=fil(st(d),90,1400)*(1+.6*np.sin(2*np.pi*17*t+3*np.sin(t*31)))[:,None]; cr=fil(st(d)*(rg.random((len(t),1))>.9985)*22,lo=1500); z=np.sin(2*np.pi*np.cumsum(60+240*u**2)/F)*.5; return ((s*1.1+cr*.5+z[:,None])*e[:,None])*.8+pasa(d,200,4200,.5)*.6
def trueno(d=4.): t=tt(d); x=fil(st(d),hi=170)*np.exp(-t*1.1)[:,None]*(1+.8*np.interp(t,np.linspace(0,d,26),rg.random(26)))[:,None]*3.4; c=fil(st(d),lo=900)*(np.exp(-t*26)+.35*np.exp(-np.abs(t-.09)*50))[:,None]*1.1; return np.tanh(x+c)
def rugido(d=2.3,f=58):
    t=tt(d); u=t/d; w=np.cumsum(nz(d)); w=fil(nz(d),hi=28)*9; fr=f*(1+.75*np.sin(np.pi*np.clip(u*1.15,0,1))**1.3)*(1+.05*w); p=np.cumsum(fr)/F; s=sum(((p*k+.13*k)%1*2-1)*a for k,a in((1,1),(1.5,.6),(2.02,.5),(.5,.8))); s=s*(1+.6*np.sin(2*np.pi*np.cumsum(27+9*w)/F)); s=s+fil(nz(d),120,3500)*.9*(1+.5*w); y=barre(s,330,560,.42)*1.6+barre(s,900,1500,.28)*.9+barre(s,2300,2700,.25)*.4+fil(s,hi=150)*.6; e=np.clip(u/.12,0,1)**1.5*np.clip((1-u)/.55,0,1)**1.4; return np.tanh(y*e*1.1)
def splash(d=2.2): t=tt(d); a=fil(st(d),300,6500)*(np.clip(t/.03,0,1)*np.exp(-t*2.4))[:,None]; g=np.zeros(len(t)); 
def chap(d=2.4):
    t=tt(d); a=fil(st(d),250,6000)*(np.clip(t/.04,0,1)*np.exp(-t*2.6))[:,None]*.8+fil(st(d),hi=260)*np.exp(-t*4)[:,None]*1.6
    for i in range(46): k=rg.uniform(.15,1.9); q=.06; z=tt(q); f=rg.uniform(500,1700); mete(a,np.sin(2*np.pi*(f*z+f*3*z*z))*np.exp(-z*60),k,.18*np.exp(-k),rg.uniform(-.8,.8))
    return a
def lazo(d,a=.3,r=.4): return (np.clip(tt(d)/a,0,1)*np.clip((d-tt(d))/r,0,1))[:,None]
def viento(d,f0=300,f1=900): return np.stack([barre(nz(d),f0,f1,.55),barre(nz(d),f0*1.2,f1*.9,.55)],1)
# título
mete(fx,fil(st(5.4),hi=240)*lazo(5.4),0,.10); mete(fx,fil(st(5.4),300,1500)*lazo(5.4)*(.6+.4*np.sin(2*np.pi*.45*tt(5.4)))[:,None],0,.030)
xs=np.linspace(.45,1.35,7)[1:]; ys=np.linspace(1.75,2.9,9)[1:]
for t in list(xs)+list(ys): mete(fx,tecla(),t-.03,.42*rg.uniform(.8,1.1),rg.uniform(-.3,.3))
mete(fx,pasa(2.0,120,3800,.88),T0-1.75,.60)
# ciudad
d=6.4; mete(fx,(fil(st(d),60,420)*.9+fil(st(d),700,2400)*.16)*lazo(d,.2,.5),T0,.20); hu=sum(np.sin(2*np.pi*f*tt(d)+i) for i,f in enumerate((100,200,300,401)))/4; mete(fx,hu[:,None]*np.ones((1,2))*lazo(d),T0,.020)
for t,p in((.7,-.7),(1.7,.8),(2.6,-.8),(3.3,.6),(4.1,-.5),(5.0,.4)): mete(fx,pasa(.95,900,260,.45)*np.array([1-p*.6,1+p*.6]),T0+t,.28)
for t,f in((1.2,420),(3.0,350)): q=.32; mete(fx,fil(np.sign(np.sin(2*np.pi*f*tt(q)))+np.sign(np.sin(2*np.pi*f*1.26*tt(q))),300,2200)*env(q,.02,.1),T0+t,.022,.5)
for g in(G['valle'],G['tormenta']): mete(fx,portal(),g-.35,.62)
# valle: agua, pájaros, viento de nieve, lava
d=6.9; g=G['valle']; mete(fx,fil(st(d),500,5200)*lazo(d)*(.8+.2*np.sin(2*np.pi*1.3*tt(d)))[:,None],g+.2,.085)
for i in range(9): q=.12; z=tt(q); f=rg.uniform(2600,4200); mete(fx,np.sin(2*np.pi*(f*z+rg.uniform(-6000,7000)*z*z))*np.sin(np.pi*z/q)**2,g+.5+i*.17+rg.random()*.1,.05,rg.uniform(-.9,.9))
for t,a,b in((1.6,300,1500),(3.4,500,2600)): mete(fx,pasa(1.1,a,b,.5),g+t,.34)
mete(fx,viento(1.9,900,1500)*lazo(1.9),g+3.7,.35); d=1.9; mete(fx,(fil(st(d),hi=130)*2.4+fil(st(d)*(rg.random((int(d*F),1))>.9992)*24,300,3000)*.9)*lazo(d,.35,.3),g+5.15,.40); mete(fx,golpe(),g+5.4,.35)
# tormenta
d=5.9; g=G['tormenta']; mete(fx,fil(st(d),lo=1800)*lazo(d,.3,.7),g+.2,.055); mete(fx,viento(d,350,700)*lazo(d,.3,.7),g+.2,.42); mete(fx,fil(st(d),40,380)*lazo(d,.3,.7)*(.6+.4*np.sin(2*np.pi*.6*tt(d)))[:,None],g+.2,.36)
for t,a in((.35,.75),(1.55,.95),(2.9,.6),(4.35,.8)): mete(fx,trueno(),g+t+.03,a*.62)
mete(fx,chap(),g+1.3,.32); mete(fx,chap(),g+2.4,.36); d=1.2; mete(fx,(np.sin(2*np.pi*np.cumsum(70+30*tt(d))/F)*env(d,.05,.8)),g+1.9,.30); mete(fx,pasa(1.7,200,3500,.7),g+3.7,.50)
# nubes
g=G['nubes']; d=8.6; mete(fx,viento(d,420,520)*lazo(d,1.,.6),g,.14); mete(fx,pasa(1.2,300,1600,.5),g+.45,.30)
for i in range(20): mete(fx,tecla(),g+1.15+i*1.05/20.99,.22*rg.uniform(.8,1.1),rg.uniform(-.3,.3))
mete(fx,pasa(1.,2200,300,.7),g+2.05,.32); mete(fx,fil(st(2.6),hi=110)*lazo(2.6,1.8,.5)*np.linspace(0,1,int(2.6*F))[:,None]**2,g+2.2,.9); mete(fx,pasa(1.8,150,1400,.6),g+3.3,.42); mete(fx,rugido(2.5),g+5.35,.62)
for i in range(12): mete(fx,tecla(),Z-.95+i*.05,.24)
# estilos: un golpe distinto para cada material
def mat(i):
    d=.6; t=tt(d); w=pasa(.34,700,5200,.45)*.35; y=np.zeros((len(t),2)); mete(y,w,0)
    def s(x,g=1.,p=0,a=0): mete(y,x,a,g,p)
    if i==0: [s(np.sin(2*np.pi*f*t)*np.exp(-t*7),.13,p,a) for f,p,a in((2093,-.5,0),(3136,.5,.05),(4186,0,.10),(5274,.6,.16))]
    if i==1: s(barre(nz(.4),2600,700,.5)*env(.4,.03,.2),.8); s(np.sin(2*np.pi*(90*t))*np.exp(-t*12),.5)
    if i==2: s(fil(nz(d),100,900)*np.exp(-t*4),.8); s(fil(nz(d)*(rg.random(len(t))>.998)*14,lo=900)*np.exp(-t*3),.6)
    if i==3: [s(np.sin(2*np.pi*f*t)*np.exp(-t*(9+k*2)),.13,.4*(-1)**k,k*.018) for k,f in enumerate((2637,3951,5587,6890,8200))]
    if i==4: [s(np.sin(2*np.pi*(f*tt(.07)))*np.exp(-tt(.07)*50),.55,.5*(-1)**k,k*.055) for k,f in enumerate((220,277,330,415,494,554))]
    if i==5: s(fil(np.sign(np.sin(2*np.pi*np.cumsum(1500*np.exp(-t*9)+90)/F)),hi=5000)*np.exp(-t*7),.24)
    if i==6: [s(fil(nz(.12),2500,7000)*np.sin(np.pi*tt(.12)/.12),.45,.4*(-1)**k,k*.13) for k in range(4)]
    if i==7: s(fil(nz(d),lo=1800)*(.4+.6*np.interp(t,np.linspace(0,d,40),rg.random(40)**3))*np.exp(-t*5),.6)
    if i==8: [s(camp(f,1.2)[:len(t)],.16,.3*(-1)**k,k*.03) for k,f in enumerate((523,784,1047,1319))]
    if i==9: [s(np.sign(np.sin(2*np.pi*f*tt(.055)))*env(.055,.002,.01),.17,0,k*.055) for k,f in enumerate((523,659,784,1047,1319,1568,2093))]
    if i==10: [s(np.sin(2*np.pi*f*t)*np.exp(-t*8),.07,rg.uniform(-.9,.9),k*.035) for k,f in enumerate(rg.uniform(1800,6500,13))]
    if i==11: [s(tecla(),.55,rg.uniform(-.7,.7),k*.032) for k in range(16)]
    return y
for i in range(12): mete(fx,mat(i),Z+i*B,.62)
# final
g=FN; d=8.; mete(fx,fil(st(d),hi=240)*lazo(d,.6,.6),g,.10); mete(fx,fil(st(d),300,1500)*lazo(d,.6,.6),g,.028); mete(fx,chap(),g+.2,.62); mete(fx,rugido(2.4,52),g+1.5,.50); mete(fx,pasa(1.7,200,900,.5),g+2.4,.28); mete(fx,chap(),g+4.5,.72); mete(fx,golpe(),g+4.5,.40); mete(fx,chap(),g+6.32,.42); mete(fx,pasa(1.3,300,1500,.75),g+5.2,.26)
for t in np.linspace(4.9,6.1,14): mete(fx,tecla(),g+t,.30,rg.uniform(-.3,.3))
for k in range(16,18):
    t=k/2.2
    if 7<t<7.7: mete(fx,tecla(),g+t,.10)
fx=fx+.16*rev(fil(fx,lo=200),1.9,seed=3)
def fin(x,p):
    x=x[:N].copy(); x[-int(.35*F):]*=np.linspace(1,0,int(.35*F))[:,None]; x=fil(x,lo=28); from_=np.abs(x).max(1); n_=int(.004*F); pk=np.maximum.reduceat(from_,np.arange(0,len(x),n_)); obj=np.percentile(pk,88); pk=np.maximum(pk,np.maximum(np.r_[pk[1:],0],np.r_[pk[2:],0,0])); g_=np.minimum(1,obj/np.maximum(pk,1e-6)); r_=1.
    for i in range(len(g_)): r_=min(g_[i],r_+(1-r_)*.03); g_[i]=r_
    x=x*np.interp(np.arange(len(x)),np.arange(len(g_))*n_+n_/2,g_)[:,None]/obj; x=np.tanh(x*1.15)/np.tanh(1.15)*.86; wf.write(p,F,(x*32767).astype(np.int16)); r=[20*np.log10(np.sqrt((x[int(a*F):int(b*F)]**2).mean())+1e-9).round(1) for a,b in zip([0,T0,G['valle'],G['tormenta'],G['nubes'],Z,FN],[T0,G['valle'],G['tormenta'],G['nubes'],Z,FN,FIN])]; print(p,r)
print('rms mus/fx',[(round(20*np.log10(np.sqrt((q[int(a*F):int(b*F)]**2).mean())+1e-9),1)) for q in(mus,fx) for a,b in((0,T0),(T0,G['valle']),(G['valle'],G['tormenta']),(G['tormenta'],G['nubes']),(G['nubes'],Z),(Z,FN),(FN,FIN))]); fin(mus*.85+fx*.9,sys.argv[1]); fin(fx,sys.argv[2])
