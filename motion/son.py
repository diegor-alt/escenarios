import sys; src=open('/home/user/opus/sonido.py').read().split('# ------------ MÚSICA')[0]; exec(src)
def subida(d): 
    t=tt(d); u=t/d; f=110*2**(u*2); s=sum(np.sign(np.sin(2*np.pi*np.cumsum(f*k)/F))*.12 for k in(1,1.007,.993)); return barre(nz(d),300,7000,.6)*u**2.2*.8+fil(s,hi=3500)*u**2
def golpe(): d=2.4; t=tt(d); f=38+80*np.exp(-t*10); return np.sin(2*np.pi*np.cumsum(f)/F)*np.exp(-t*2.1)*1.1+fil(nz(d),hi=1800)*np.exp(-t*6)*.35
def plato(d=2.6): t=tt(d); return fil(st(d),lo=3800)*np.exp(-t*2)[:,None]*.22
def silbo(d=.5,a=400,b=5000,pk=.6): t=tt(d); u=t/d; e=np.where(u<pk,(u/pk)**2,((1-u)/(1-pk))**1.5); return barre(nz(d),a,b,.55,n=30)*e
def tecla(): d=.05; t=tt(d); return (fil(nz(d),1500,7000)*np.exp(-t*170)*.8+np.sin(2*np.pi*(300+80*rg.random())*t)*np.exp(-t*120)*.5)
def clic(): d=.12; t=tt(d); return np.r_[fil(nz(.02),lo=2500)*.9*np.exp(-tt(.02)*200),fil(nz(d),900,5000)*np.exp(-t*150)*.7]
def pop(f=420): d=.16; t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+1.1*t/d))/F)*np.exp(-t*26)*np.clip(t/.002,0,1)
def chisp(d,g=1): n=int(d*F); x=np.zeros(n); k=rg.integers(0,n,int(d*90)); x[k]=rg.normal(0,1,len(k)); return fil(x,lo=2200)*3*g+fil(nz(d),500,3000)*.05*g
def colchon(m,d,co): y=sum(super_(hz(n),d,7,.010) for n in m); t=tt(d); return fil(y,hi=co)*(np.clip(t/.12,0,1)*np.clip((d-t)/.12,0,1))[:,None]
which=sys.argv[1]; M=lambda x,t,g=1,p=0:mete(mus,x,t,g,p); E=lambda x,t,g=1,p=0:mete(fx,x,t,g,p)
Bt={'rojo':.5,'ambar':.5,'ritmo':.46875}[which]; FIN={'rojo':16.,'ambar':16.,'ritmo':18.75}[which]
def base(t0,t1,prog,co=1400,kick=True,clap=True,hh=True,arp=None,bass=True,swing=0,g=1):
    nb=int(round((t1-t0)/Bt))
    for b in range(nb):
        t=t0+b*Bt; ba,ac=prog[(b//4)%len(prog)]
        if b%4==0: M(colchon(ac,min(4,nb-b)*Bt,co),t,.050*g)
        if kick: M(bombo(),t,.62*g); kk.append(t)
        if clap and b%2: M(palma(),t,.34*g)
        if hh:
            for k in(0,.25,.5,.75): M(hat(k==.5),t+(k+(swing if k in(.25,.75) else 0))*Bt,.30 if k==.5 else .13,.3)
        if bass:
            for k in(.25,.5,.75) if kick else (0,): 
                d=Bt*(.22 if kick else .9); s=fil(sier(hz(ba-12),d)*.5+sier(hz(ba-12),d,.006)*.4,hi=420)*env(d,.004,.03); M(s+np.sin(2*np.pi*hz(ba-12)*tt(d))*env(d,.004,.03)*.7,t+k*Bt,.30*g)
        if arp:
            for i,k in enumerate(arp): M(pluck(hz(ac[(b*len(arp)+i*2)%len(ac)]+12),.4,min(1,b/nb+.3)),t+k*Bt,.105*g,.5 if i%2 else -.5)
if which=='rojo':
    P=[(45,[57,60,64,67]),(41,[57,60,65,67]),(43,[55,59,62,67]),(40,[55,59,64,66])]
    M(golpe(),.15,.6); base(0.,2.,P,700,kick=False,clap=False,hh=False); M(subida(1.),1.,.3); M(golpe(),2.,.8); M(plato(),2.,.8)
    base(2.,8.,P,1200,arp=(0,.5,.75)); M(subida(.9),7.1,.3); M(golpe(),8.,.8); base(8.,12.,P[2:]+P[:2],900,clap=False,arp=(0,.25,.5,.75)); M(subida(2.),10.,.34); M(golpe(),12.,.9); M(plato(),12.,1); base(12.,15.,P,2600,arp=(0,.25,.5,.75),g=1.1); M(golpe(),15.,.7); M(colchon(P[0][1],1.,1500),15.,.06)
    E(silbo(.7,200,3000),.0,.8); E(chisp(1.4),.1,.5)
    for i in range(6): E(pop(300+60*i),.6+i*.085,.10)
    for i in range(7): E(silbo(.9,700,2600+300*i,.4),2.+i*.055,.28,(-1)**i*.7); E(pop(700+90*i),3.2+i*.09,.16,(-1)**i*.3)
    E(chisp(2.),2.,.9); E(silbo(.9,150,900,.5),2.45,.6)
    for i in range(5): E(pop(420+70*i),3.87+i*.07,.17,i*.2-.4)
    E(silbo(.6,300,2400),4.9,.4); E(clic(),5.34,.5); E(pop(330),5.38,.25); E(clic(),6.42,.65); E(camp(1320,.9),6.55,.13); E(silbo(.6,2400,300),7.0,.35); E(clic(),7.86,.8); E(silbo(.75,300,6000,.4),7.95,.8)
    for a in(8.75,9.,9.5,9.75,10.25,10.5,11.): E(silbo(.28,1200,5200,.5),a,.34); E(chisp(.4),a,.8)
    E(silbo(.7,500,5000,.7),11.45,.7)
    for a in(12.25,12.75,13.25,13.75,14.25): E(silbo(.24,600,4200,.6),a-.12,.45); E(pop(260),a+.04,.3)
    E(camp(880,2.),14.3,.16)
elif which=='ambar':
    P=[(38,[57,60,65,69]),(43,[55,59,62,65]),(36,[55,59,64,67]),(45,[57,60,64,67])]
    M(golpe(),0,.55); base(0.,3.5,P,1100,clap=False,hh=False,arp=(0,.5),swing=.06); M(subida(.9),2.6,.24); M(golpe(),3.5,.8)
    base(3.5,7.,P[1:]+P[:1],900,clap=False,arp=(0,.75),swing=.06); M(subida(1.),6.,.3); M(golpe(),7.,.9); M(plato(),7.,.8); base(7.,10.,P,2200,arp=(0,.25,.5,.75),swing=.06)
    base(10.,12.,P[2:],900,kick=False,hh=True,clap=False,arp=(0,.5),swing=.06); M(subida(1.6),10.45,.32); M(golpe(),12.,.95); M(plato(),12.,1); base(12.,14.,P,2800,arp=(0,.25,.5,.75),swing=.06,g=1.08); M(golpe(),14.,.7); M(colchon(P[2][1],1.9,1300),14.,.07)
    E(silbo(1.1,150,1400),0,.6); E(pop(360),.38,.4); E(silbo(.5,500,3600),.9,.35)
    for i in range(5): E(pop(380+60*i),2.18+i*.06,.2,i*.25-.5)
    E(clic(),3.47,.9); E(silbo(.7,250,4500,.45),3.5,.7)
    for i in range(28): E(tecla(),4.05+i*.066,.42+.2*rg.random(),.15)
    E(silbo(.8,2200,300),5.4,.4); E(clic(),6.93,.9); E(silbo(.6,300,5000),6.98,.6)
    for i in range(36): E(tecla(),7.06+i*.048,.20,(-1)**i*.5)
    E(silbo(1.2,180,2600,.45),8.4,.95); E(tom(60,.9),9.05,.35); E(silbo(.7,1800,300),10.05,.45)
    for i in range(16): E(tecla(),10.6+i*.055,.42+.2*rg.random(),.15)
    E(clic(),12.03,.9); E(silbo(1.,200,6500,.45),12.15,1.); E(camp(660,1.8),12.6,.16); E(camp(990,1.8),12.72,.12); E(silbo(.6,400,3200),13.5,.7); E(pop(300),13.8,.4)
    for i in range(15): E(pop(520+32*i),14.0+i*.037,.10,i/10-.7)
    E(camp(784,2.),14.75,.14)
else:
    b=Bt; P=[(41,[57,60,65,69]),(43,[59,62,67,71]),(45,[60,64,69,72]),(48,[60,64,67,72])]
    M(subida(4*b),0,.5); M(tom(44,1.6),0,.5); M(golpe(),4*b,1.); M(plato(),4*b,1)
    base(4*b,7*b,P,1500,arp=(0,.5)); 
    for k in range(7,11): M(golpe(),k*b,.8); M(palma(),k*b,.5); M(colchon(P[k-7][1],b*.8,3500),k*b,.10); kk.append(k*b); [M(hat(),(k+j/4)*b,.25) for j in range(4)]
    base(11*b,14*b,P[2:],700,kick=False,clap=False,arp=(0,.5)); M(subida(1.5*b),12.5*b,.25); M(golpe(),14*b,.9); M(plato(),14*b,.8); base(14*b,24*b,P,2200,arp=(0,.25,.5,.75),g=1.05); M(subida(3*b),21*b,.35); M(golpe(),24*b,1.); M(plato(),24*b,1)
    base(25*b,31*b,P[2:]+P[:2],900,kick=False,hh=True,clap=False,arp=(0,.25,.5,.75)); M(subida(2*b),29*b,.35); M(golpe(),31*b,1.); base(31*b,34*b,P[1:],2400,arp=(0,.5)); M(golpe(),34*b,1.); M(plato(),34*b,1); base(34*b,38*b,P,2400,arp=(0,.25,.5,.75)); M(golpe(),38*b,.6); M(colchon([60,64,67,72],2*b,1500),38*b,.07)
    E(silbo(4*b,150,5000,.93),0,1.1); E(chisp(1.8),0,.5); E(silbo(.5,400,3500),4.85*b,.4)
    for i in range(8): E(tecla(),7*b+i*.06*b,.7)
    for k in(8,9,10): E(silbo(.22,700,4500,.7),k*b-.13,.6); E(pop(240),k*b+.03,.4)
    E(silbo(.4,300,2000),11*b-.1,.5)
    for i in range(21): E(tecla(),(11.5+i*.095)*b,.42+.2*rg.random())
    E(clic(),13.8*b,.9)
    for k,p in((14,0),(14.75,-.5),(15.5,.5)): E(silbo(.45,300,3600,.5),k*b,.55,p); E(pop(300),(k+.35)*b,.35,p)
    for i in range(24): E(tecla(),(15.1+i*.1)*b,.16,-.4)
    E(silbo(.7,250,2600),17.5*b,.5); E(silbo(.7,2600,250),18.4*b,.5); E(silbo(.5,400,6000,.8),19.2*b,.9)
    for k in range(20,24): E(silbo(.4,500,3000,.4),k*b,.35,(-1)**k*.6)
    E(silbo(.5,3000,500),25*b,.4); E(chisp(1.2),27*b,1.); E(chisp(1.1),29*b,1.); E(silbo(1.3*b,600,3200,.6),29.7*b,.4)
    E(clic(),31*b,1.); z=tt(2.6*b); E((np.sign(np.sin(2*np.pi*100*z))*.05+np.sin(2*np.pi*200*z)*.05)*env(2.6*b,.01,.3)*(1+.4*rg.normal(0,1,len(z))*0),31*b,.5); E(camp(1046,1.4),31.05*b,.14); E(silbo(.6,300,7000,.8),32.9*b,1.); E(silbo(.5,500,3500),34.8*b,.35)
    for i in range(5): E(pop(420+60*i),(36+i*.2)*b,.16)
    E(camp(1046,2.),37*b,.16)
n=int(FIN*F); du=np.ones(len(mus)); 
for k in kk: i=int(k*F); m=min(int(.26*F),len(du)-i); du[i:i+m]=np.minimum(du[i:i+m],.42+.58*(np.arange(m)/m)**1.3)
hp=fil(mus,lo=150); lo=mus-hp; mm=lo+hp*(.35+.65*du)[:,None]; mm=mm+.13*rev(fil(mus,lo=300),1.6); ff=fx+.20*rev(fx,1.3,seed=3)
fd=np.clip((FIN-np.arange(n)/F)/.5,0,1)[:,None]
def fin(x,f): x=fil(x[:n],lo=28)*fd; x/=np.percentile(np.abs(x),99.7)/.62; wf.write(f,F,(np.tanh(x)*.9*32767).astype(np.int16))
r=lambda x:np.sqrt((x[:n]**2).mean()); fin(mm/r(mm)+ff/r(ff)*.62,f'{which}-mus.wav'); fin(ff,f'{which}-fx.wav'); print(which,'ok',round(r(mm),3),round(r(ff),3))
