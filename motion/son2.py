import sys; src=open('/home/user/motion/son.py').read().split("which=sys.argv[1]")[0]; exec(src)
import re; which=sys.argv[1]; FIN={'cristal':18.9,'dia':18.6,'zoom':16.6}[which]; n=int(FIN*F); fx=np.zeros((n+F*5,2)); E=lambda x,t,g=1,p=0:mete(fx,x,t,g,p); amb=np.zeros_like(fx); A=lambda x,t,g=1,p=0:mete(amb,x,t,g,p)
ss=lambda x:(lambda y:y*y*(3-2*y))(np.clip(x,0,1)); R=lambda a,b,t:np.clip((t-a)/(b-a),0,1)
_tom=tom
def tom(f=70,d=1.3): x=_tom(f,d); return x*np.clip((d-tt(d)[:len(x)])/(.4*d),0,1)
def gota(f=360): d=.34; t=tt(d); u=t/d; return np.sin(2*np.pi*np.cumsum(f*(1+2.1*u**.6))/F)*np.exp(-t*13)*np.clip(t/.003,0,1)+.25*np.sin(2*np.pi*np.cumsum(f*2.1*(1+1.6*u))/F)*np.exp(-t*24)
def copa(f,d): t=tt(d); v=1+.0022*np.sin(2*np.pi*5.2*t); return (np.sin(2*np.pi*np.cumsum(f*v)/F)+.32*np.sin(2*np.pi*np.cumsum(f*2.76*v)/F)+.10*np.sin(2*np.pi*np.cumsum(f*5.1*v)/F))*np.sin(np.pi*np.clip(t/d,0,1))**1.4*(1+.18*np.sin(2*np.pi*6.1*t))
def cua(f,d,w=.5): t=tt(d); return fil(np.where((np.cumsum(np.full(len(t),f))/F)%1<w,1.,-1.),hi=9000)*np.clip((d-t)/.01,0,1)*np.clip(t/.001,0,1)
def moneda(): return np.r_[cua(988,.075),cua(1319,.34)*np.exp(-tt(.34)*9)]*.5
def salto(): d=.20; t=tt(d); f=260+620*(t/d)**.8; return fil(np.sign(np.sin(2*np.pi*np.cumsum(f)/F)),hi=5200)*np.exp(-t*7)*.45
def papel(d=.26): t=tt(d); return fil(nz(d),1400,9000)*np.exp(-((t-.07)/.045)**2)+fil(nz(d),500,3200)*np.exp(-((t-.13)/.03)**2)*.8
def pajaro(k): 
    r=np.random.default_rng(k); y=[]
    for i in range(r.integers(3,7)):
        d=.05+.06*r.random(); t=tt(d); f=(2900+1700*r.random())*(1+(.22*r.random()-.05)*np.sin(np.pi*t/d*r.integers(1,4))); y+=[np.sin(2*np.pi*np.cumsum(f)/F)*np.sin(np.pi*t/d)**1.2*(.5+.5*r.random()),np.zeros(int((.025+.05*r.random())*F))]
    return np.concatenate(y)
def grillo(d,f=4300,k=0): 
    t=tt(d); r=np.random.default_rng(k); e=np.zeros(len(t)); u=r.random()*.4
    while u<d-.2:
        for j in range(3): e+=np.exp(-((t-u-j*.034)/.0085)**2)
        u+=.42+.10*r.random()
    return np.sin(2*np.pi*f*t+.3*np.sin(2*np.pi*31*t))*e
def cuerda(): d=.03; t=tt(d); return fil(nz(d),1800,6500)*np.exp(-t*260)+np.sin(2*np.pi*1450*t)*np.exp(-t*190)*.5
def lapiz(d): t=tt(d); return fil(nz(d),2200,7800)*(.35+.65*np.abs(np.sin(2*np.pi*8.5*t+.6)))*env(d,.02,.05)
if which=='cristal':
    T=[0,4.35,8.5,12.45]; te=[.18,.12,.12,.12]; N=[13,24,16,21]; K=[4,3,3,3]; TF=16.25; no=[659,587,740,554]
    for i in range(4):
        t0=T[i]; a=t0+.92+te[i]; f=(T+[TF])[i+1]-1.22; w0,w1=t0+(.24 if i else .02),t0+.80+te[i]
        if i: E(silbo(.55,2600,260,.35),t0-.03,.55); E(pop(210),t0+.30,.28)
        for k in range(N[i]): E(tecla(),w0+(w1-w0)*(k+.6)/N[i]+rg.normal(0,.006),.40+.22*rg.random(),.12)
        E(clic(),a-.05,.75); E(gota(300),a+.02,.55); E(gota(520),a+.13,.16,.4)
        dt=(f-a)/K[i]
        for k in range(K[i]): E(silbo(.55,420,2300+300*k,.5),a+k*dt+.02,.30,(-1)**k*.55)
        E(copa(no[i],f-a+.35),a+.05,.052); E(copa(no[i]*1.5,f-a+.2),a+.2,.026,.5)
        E(silbo(.80,220,7200,.42),f-.14,.95); E(tom(52,1.1),f+.10,.42); E(camp(no[i]*2,1.8),f+.16,.13); E(camp(no[i]*3,1.6),f+.22,.07,.4)
        if i==1:
            for k in range(7): E(pop(300+70*k if k!=1 else 700),f+.26+k*.05,.10,k/6-.5)
        if i==2:
            for u in(.30,1.16): 
                if f+u<T[3]-.1: E(salto(),f+u,.20)
            for u in(.52,.70,.95): E(moneda(),f+u,.17,.3)
        if i==3:
            for k in range(3): E(lapiz(.17),f+.30+k*.17,.16,k*.3-.3)
    E(silbo(.6,2200,180,.4),TF-.02,.7); E(golpe(),TF+.38,.62); E(chisp(1.3),TF+.35,.8); E(silbo(.9,300,3600,.55),TF+.28,.42)
    for k in range(6): E(pop(330+55*k),TF+.58+k*.045,.10,k/5-.5)
    E(camp(740,2.4),TF+.62,.13); E(camp(1109,2.2),TF+.76,.08,.4)
    for k in range(3): E(pop(480+80*k),TF+1.02+k*.1,.08)
if which=='dia':
    T=[0,3.05,6.,8.95,11.9]; S=[2.75,5.7,8.65,11.6,14.75]; TF=14.75; Q=[15,20,20,26,18]
    for k in range(13): A(fil(pajaro(k),lo=1800),.12+k*.42+.2*rg.random(),.10*(1 if k<6 else .5),rg.random()*1.6-.8)
    e=lambda a,b,c,d,x:ss(R(a,b,x))*(1-ss(R(c,d,x))); t=np.arange(n)/F
    br=fil(st(FIN),150,900)[:n]; A(br*((.35+.65*e(2.5,5,8,11,t))*(.8+.2*np.sin(t*1.3)))[:,None],0,.020)
    for k,(f,p) in enumerate(((4250,-.7),(4620,.6),(3900,.1))): g=grillo(FIN,f,k)[:n]; A(g*e(9.6,12.4,FIN-.8,FIN,t),0,.040,p)
    for i in range(5):
        t0=T[i]; 
        if i: d0,d1,m=t0-.30,t0+.60,24
        else: d0,d1,m=.0,.52,8
        for k in range(m): u=k/m; x=d0+(d1-d0)*(.5+.5*np.sign(2*u-1)*abs(2*u-1)**1.7); E(cuerda(),x,.13+.05*np.sin(np.pi*u),(-1)**k*.25)
        E(clic(),d1+.01,.34); a=t0+(.10 if i else -.25)
        if i: E(silbo(.55,300,2600,.45),a-.02,.50); E(tom(95,.35),a+.30,.12); E(silbo(.8,180,900,.5),t0-.28,.32)
        w0=a+(.10 if i else .05); w1=a+(.46 if i else .42)
        for k in range(Q[i]): E(tecla(),max(0,w0+(w1-w0)*(k+.6)/Q[i]),.30+.18*rg.random(),.1)
        b=t0+(.58 if i else .50)
        if i==0:
            for k in range(3): E(pop(360+70*k),b+.10+k*.12,.30,k*.2-.2)
            E(camp(1175,1.2),b+.62,.09)
        if i==1:
            for k in range(4): E(papel(),b+k*.20,.60,k*.25-.4); E(pop(230+20*k),b+.16+k*.20,.16)
        if i==2:
            d=S[i]-b-.05; q=tt(d); E(silbo(.4,500,1800),b-.05,.3); s=fil(nz(d),2600,11000)*.30; x=np.zeros(len(q)); j=rg.integers(0,len(q),int(d*130)); x[j]=rg.normal(0,1,len(j))*rg.random(len(j)); E((s*.35+fil(x,1500,9000)*3.2)*np.clip((q-.25)/.5,0,1)*np.clip((d-q)/.3,0,1),b,.34)
            for k in range(3): E(gota(190+30*k),b+.52+k*.13,.42,k*.4-.4)
        if i==3:
            for k in range(8): E(pop(300+38*k),b-.06+k*.045,.15,k/7-.5)
            for k in range(3): E(silbo(.3,500,2200),b+.62+k*.08,.22,k*.4-.4)
            for k,z in((.74,.20),(.88,.12),(.98,.22)): E(lapiz(z),b+k,.22,.4)
        if i==4:
            d=3.0; q=tt(d); E(fil(st(d),120,1100)*(np.sin(np.pi*q/d)**2*(.6+.4*np.sin(2*np.pi*q/1.5)))[:,None],b-.3,.17)
            for k in range(11): E(pop(540-14*k),b+.02+k*.115,.055)
        E(silbo(.46,900,4200,.62),S[i]-.03,.42)
    c=TF+.55; E(silbo(1.1,160,1500,.7),TF,.36)
    for k in range(12): E(camp([1175,1480,1760,2217,2349,2960][k%6],1.5),c+.30+k*.055,.040,k/11*1.6-.8)
    E(chisp(1.1),c+.6,.5); E(golpe(),TF+1.36,.34); E(camp(587,2.4),TF+1.42,.10)
    for k in range(6): E(pop(330+50*k),TF+1.38+k*.05,.09,k/5-.5)
if which=='zoom':
    Z=[34,26,20,15,8,3.3,5.2,15]; LA=np.r_[0,np.cumsum(np.log(Z))]; KT=[(0,LA[0],.42),(2.55,LA[1],.5),(4.75,LA[2],.46),(6.75,LA[3],.5),(8.55,LA[4],.42),(10.2,LA[5],.4),(11.55,LA[6]-.05,.1),(13.75,LA[6]+.12,.12),(15.15,LA[7],1.5),(16.6,LA[8],.42)]
    t=np.arange(n)/F; v=np.zeros(n)
    for (a,A0,u),(b,B0,w) in zip(KT,KT[1:]): m=(t>=a)&(t<=b); h=b-a; x=(t[m]-a)/h; v[m]=((6*x*x-6*x)*A0+(3*x*x-4*x+1)*h*u+(-6*x*x+6*x)*B0+(3*x*x-2*x)*h*w)/h
    print('velocidad',round(v.max(),2)); vn=np.clip(v/2.6,0,1.5)
    # viento de la caída: tres bandas que siguen la velocidad real de la cámara
    for lo,hi,p,g in((90,420,1.2,.60),(420,1700,2.0,.42),(1700,6500,3.2,.24)): fx[:n]+=fil(st(FIN),lo,hi)[:n]*(vn**p)[:,None]*g*.42
    # tono que baja sin fin (Shepard): cierra en bucle
    T8=FIN/2; o=np.zeros((n,2))
    for k in range(8):
        for c,de in((0,.998),(1,1.002)):
            q=(k-t/T8)%8; f=33*2**q*de; o[:,c]+=np.sin(2*np.pi*np.cumsum(f)/F+k)*np.exp(-((q-2.6)/1.35)**2)
    fx[:n]+=o*.040*(1-.75*R(10.6,11.4,t)*(1-R(13.6,14.4,t)))[:,None]
    e=lambda a,b,c,d:ss(R(a,b,t))*(1-ss(R(c,d,t)))
    A(fil(st(FIN),28,85)[:n]*(e(0,.1,3.6,4.8)+e(15.2,16.2,99,100))[:,None],0,.50)
    A(fil(nz(FIN),60,210)[:n]*e(2.0,2.7,3.0,3.7),0,.30)
    A(fil(st(FIN),500,3800)[:n]*e(5.3,5.9,6.2,6.9)[:,None],0,.055)
    A(fil(st(FIN),70,480)[:n]*(e(6.3,7.2,9.2,9.9)*(1+.3*np.sin(t*2.1)))[:,None],0,.085)
    for k,(f,p) in enumerate(((4250,-.7),(4620,.7),(3850,.2))): A(grillo(FIN,f,k+5)[:n]*e(7.9,8.5,9.4,9.9),0,.050,p)
    d=1.9; q=tt(d); A(fil(nz(d),180,1500)*np.exp(-((q-.95)/.36)**2)+.4*fil(sier(74,d),hi=420)*np.exp(-((q-.95)/.34)**2),7.75,.16,-.2)
    for k in range(9): x=9.85+k*.5; A(cuerda(),x,.16 if k%2 else .11,.35)
    E(tom(80,.6),9.93,.16); E(silbo(.5,2600,500,.3),9.72,.22)
    a=11.45+.42; E(clic(),a-.03,.85); E(silbo(.42,500,3000,.5),a+.02,.40); E(pop(420),a+.22,.34); E(chisp(.6),a+.22,.55); E(silbo(.7,700,2600,.5),a+.24,.18)
    E(tom(120,.5),a+.90,.26); E(pop(260),a+.92,.36); E(tom(98,.7),a+1.03,.30); E(pop(220),a+1.05,.36); E(camp(659,1.8),a+1.05,.09)
    E(barre(nz(2.0),160,5200,.6)*(tt(2.0)/2.0)**2.4*np.clip((2.0-tt(2.0))/.12,0,1),13.45,.85); E(golpe(),15.30,.95); E(chisp(1.2),14.7,.8); E(camp(329.6,2.6),15.45,.10)
    for k,x in enumerate((2.55,4.75,6.75,8.55)): E(tom(60-4*k,.9),x-.32,.13)
ff=fx+amb; 
if which=='zoom':
    y=ff+.22*rev(ff,2.0,seed=3); x=y[:n].copy(); c=y[n:]; x[:len(c)]+=c[:n]; fd=np.ones((n,1))
else: x=(ff+.20*rev(ff,1.5,seed=3))[:n]; fd=np.clip((FIN-np.arange(n)/F)/.4,0,1)[:,None]
x=fil(np.r_[x[-F:],x],lo=30)[F:]*fd
from scipy.ndimage import maximum_filter1d,uniform_filter1d
r=np.sqrt(uniform_filter1d((x**2).mean(1),int(.4*F))); x*=.085/np.sqrt((r[r>np.percentile(r,30)]**2).mean()); pk0=np.abs(x).max()
p=maximum_filter1d(np.abs(x).max(1),int(.012*F)); g=np.minimum(1,.80/np.maximum(p,1e-9)); g=uniform_filter1d(g,int(.012*F)); x=x*g[:,None]; x=np.clip(x,-.9,.9)
wf.write(f'/home/user/motion/{which}-fx.wav',F,(x*32767).astype(np.int16)); print(which,'pico antes',pk0.round(2),'reduccion max dB',(20*np.log10(g.min())).round(1),'tiempo limitando %',(100*(g<.9).mean()).round(2))
