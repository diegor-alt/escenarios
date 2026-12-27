# partitura3.py: el sonido de «Algo estable» (lo ejecuta partitura2.py con HIST=3).  Sin música: solo cosas que pasan
motor=lambda d,f0,f1,rug=.35,sem=0: norm((lambda t: (np.tanh(2.2*np.sin(pi2*np.cumsum(np.interp(t/d,[0,1],[f0,f1])*(1+.02*np.sin(pi2*7*t)))/F))+.6*np.sin(pi2*np.cumsum(np.interp(t/d,[0,1],[f0,f1])*1.5)/F)+.5*np.sin(pi2*np.cumsum(np.interp(t/d,[0,1],[f0,f1])*2.02)/F))*(1-rug+rug*fil(nz(d),None,40)/.12)+.18*fil(nz(d),200,1800))(tt(d))*env(d,.04,.12))
lluvia_=lambda d: fil(nz(d),700,7500)*.75+fil(nz(d),180,900)*.35
def chispazo(d=.12,sem=0): r=np.random.default_rng(sem); y=fil(nz(d),1800,9000)*(r.random(int(d*F))[:len(tt(d))]>.55); return norm(y*env(d,.001,d*.5))
def suma_(a,b,t): # b encima de a, t segundos más tarde
    n=max(len(a),int(t*F)+len(b)); y=np.zeros(n); y[:len(a)]+=a; y[int(t*F):int(t*F)+len(b)]+=b; return norm(y)
mono_=lambda x: x.mean(1) if np.ndim(x)==2 else x
def llaves(sem=0): return suma_(mono_(metal((3150,4720,6210,7400),.45,9,.3,sem)),.7*mono_(metal((3600,5200,6900),.35,11,.3,sem+1)),.07)
def moneda_(sem=0): f=np.random.default_rng(sem).uniform(3900,4700); return suma_(mono_(metal((f,f*1.48,f*2.1),.5,8,.35,sem)),.4*mono_(metal((f*1.1,f*1.6),.35,12,.3,sem+7)),.06)
cin=lambda d=.22,sem=0: norm(rasga(d)*.8)  # la cinta de embalar
gaviota=lambda f=1500,d=.42,sem=0: voz(d,lambda u:f*(1+.18*np.sin(np.pi*np.clip(u*1.6,0,1))-.25*u),[(0,'i'),(1,'a')],lambda u:np.sin(np.pi*np.clip(u*1.02,0,1))**.7*(.6+.4*np.sin(pi2*9*u)),.10,1.4,.01,.14,1.,sem,6000)
clicluz=lambda s,t,g=.5,p=0.: (pon(s,t,clic(1500,.05,110),g,p,cu=.35),pon(s,t+.035,clic(2500,.04,130),g*.6,p,cu=.35))
@nu
def e01(s):
    amb(s,a_casa(6),.012); [pon(s,t,loza(3+j),.08,p,cu=.3) for j,(t,p) in enumerate(((.10,-.6),(.62,.5),(1.2,.7)))]; habla(s,.08,7,168,1.30,-.3,1,1,.21,.25); pon(s,1.60,loza(9),.20,.6,cu=.4); pon(s,1.62,golpe(1.,.4),.34,cu=.3); pon(s,2.02,grillo(),.055,.3,cu=.3); pon(s,2.30,grillo(),.05,.3,cu=.3)
    for t,f_,p,j in((2.50,150,-.7,1),(2.60,340,.6,2),(2.72,205,.1,3),(2.98,360,.5,4),(3.06,160,-.6,5),(3.30,210,.2,6)): pon(s,t,risa(f_,6,.95,j),.17,p,cu=.3)
    [pon(s,t,palmada(),.26,p,cu=.3) for t,p in((2.86,-.5),(3.30,.5),(3.62,-.4))]; [pon(s,t,loza(20+int(t*10)),.12,.2,cu=.3) for t in(2.9,3.34,3.66)]; titulo(s,2.85,.7); pon(s,3.96,aire(.14,700,3000,pk=.8),.16); pon(s,4.02,golpe(1.,.5),.48,cu=.3); habla(s,4.12,7,122,1.15,0,0,8,.25,ba=2600); pon(s,4.05,madera(180,.2,24),.20,cu=.3)
@nu
def e02(s):
    amb(s,a_casa(3),.008); titulo(s,.0,.6); pon(s,.36,tela(.34),.12,.3); titulo(s,.52,.8); pon(s,.80,tela(.12),.12); pon(s,.82,golpe(1.,.4),.26); [pon(s,t,latido(),g) for t,g in((.86,.55),(1.42,.60),(1.98,.55))]; pon(s,.98,brillo(7,2100,.5,3),.05,cu=.4); [pon(s,1.0+.2*k,poc(700+80*k,1300+80*k,.05),.05,(-1)**k*.4) for k in range(4)]
@nu
def e03(s):
    amb(s,a_calle(1),.022,0,1.05); habla(s,.08,7,285,.86,.3,0,11,.20,.3); pon(s,1.0,aire(.13,900,3400,pk=.8),.18); amb(s,bar(1.1)*.8,.03,1.05,2.10); habla(s,1.12,5,142,.84,.2,0,12,.22); pon(s,1.72,loza(15),.10,.5,cu=.3)
    pon(s,2.05,aire(.13,900,3400,pk=.8),.18); amb(s,a_casa(2),.012,2.10,3.75); titulo(s,2.06,.6); pon(s,2.34,aire(.18,2600,500,pk=.7),.20); pon(s,2.52,golpe(1.,.8),.95,cu=.35); pon(s,2.52,madera(120,.35,14),.70,cu=.4); pon(s,2.66,carton(1.,190,3),.14,cu=.3); pon(s,3.02,voz(.5,lambda u:150*(1-.35*u),[(0,'o'),(1,'u')],SI,.16,1.,.012,.18,.8,14),.09,-.3,cu=.3)
@nu
def e04(s):
    amb(s,a_casa(7),.009); titulo(s,-.03,.7); [pon(s,t,chispazo(.10,k),.13+.02*(k%3),(-1)**k*.2,cu=.3) for k,t in enumerate((.16,.27,.36,.50,.58,.70,.78,.90))]; [pon(s,t,clic(2100,.05,120),.12,cu=.3) for t in(.42,.86)]; pon(s,.55,norm(np.sign(np.sin(pi2*50*tt(.08)))*env(.08)),.05); pon(s,.80,norm(np.sign(np.sin(pi2*50*tt(.08)))*env(.08)),.05)
    pon(s,1.02,ting(2093,.9,4.),.07,cu=.4); pon(s,1.04,brillo(7,2000,.4,2),.08,cu=.4); pon(s,1.30,desliza(700,2200,.24,14,.03),.05); pon(s,1.52,golpe(1.,.9),.95,cu=.35); pon(s,1.52,chasquido(400,5200,18,.4),.55,cu=.3); pon(s,1.60,soplo(.6,700),.14); pon(s,2.02,voz(.16,lambda u:190*(1+.2*u),[(0,'e'),(1,'e')],SI,.3,1.,.012,.2,.8,21),.10,cu=.2); pon(s,2.14,voz(.16,lambda u:170*(1+.1*u),[(0,'e'),(1,'e')],SI,.3,1.,.012,.2,.8,22),.09,cu=.2)
    pon(s,2.30,aire(.14,900,3000,pk=.8),.16); titulo(s,2.36,.8); [pon(s,t,clic(1700+200*(k%3),.03,150),.12,.1*(k%3-1),cu=.3) for k,t in enumerate(np.arange(2.55,3.75,.13))]; pon(s,3.55,soplo(.45,480),.09); pon(s,3.90,aire(.14,900,3000,pk=.8),.12)
    [pon(s,t,voz(.62,lambda u:86+8*np.sin(np.pi*u),[(0,'n'),(1,'n')],SI,.35,1.,.03,.2,.7,24+j,900),.11,-.4,cu=.2) for j,t in enumerate((4.0,5.15))]; titulo(s,4.05,.5); pasos(s,(4.12,4.32,4.50),.13,.5,20,.3,.7); pon(s,4.58,tela(.40),.16,-.2); titulo(s,5.05,.6); [pon(s,t,clic(1500+90*k,.03,150),.07,.2,cu=.3) for k,t in enumerate((5.2,5.36,5.66,5.8,6.0))]; pon(s,5.12,latido(),.40); pon(s,5.70,latido(),.40)
@nu
def e05(s):
    amb(s,lluvia_(6.2),.050); titulo(s,-.03,.6); [(pon(s,t,motor(.20,62,40,.6,k),.30,.3,cu=.15),pon(s,t,metal((410,870,1320),.22,14,.5,k),.10,.3)) for k,t in enumerate((.18,.45,.72))]; pon(s,1.0,soplo(.35,900),.10,.4); titulo(s,1.40,.8)
    [(pon(s,t,paso(700+k,1.2,1.2),.26,-.3,cu=.1),pon(s,t+.10,paso(730+k,1.,1.2),.20,0,cu=.1),pon(s,t,gota(700+90*(k%4)),.05,-.2)) for k,t in enumerate(np.arange(1.45,3.3,.36))]; pon(s,1.55,esfuerzo(.8,126,.3,31),.16,-.3,cu=.15); pon(s,2.45,esfuerzo(.8,240,.3,32,'n'),.10,0,cu=.15); pon(s,1.6,crujido(1.6,70,33),.05,.4)
    pon(s,2.75,motor(1.05,58,92,.25,34)*np.linspace(.05,1,int(1.05*F))[:len(motor(1.05,58,92,.25,34))],.42,.9,p2=-.9); pon(s,3.25,aire(.42,300,3200,pk=.35),.34,.7,p2=-.8); pon(s,3.50,norm(fil(nz(.9),350,6500)*env(.9,.01,.6)),.62,cu=.3); pon(s,3.50,golpe(1.,.7),.60,cu=.2); [pon(s,3.62+.05*k,gota(R.uniform(600,1500)),.09,R.uniform(-.8,.8)) for k in range(16)]
    [pon(s,t,gota(900+70*k),.13,(-1)**k*.4,cu=.3) for k,t in enumerate((4.28,4.52,4.9,5.3,5.62))]; habla(s,4.72,8,265,1.15,.3,1,35,.20,.2)
@nu
def e06(s):
    amb(s,a_casa(3),.009); titulo(s,-.03,.6); [pon(s,t+.22,moneda_(40+k),.20,(-1)**k*.15,cu=.35) for k,t in enumerate((.10,.34,.56,.78,1.0))]; pon(s,1.20,aire(.16,2400,600,pk=.75),.22); pon(s,1.35,palmada(),.42,.2,cu=.3); pon(s,1.35,golpe(1.,.7),.72,cu=.3); titulo(s,1.38,.5)
    [pon(s,1.62+.035*k,moneda_(60+k),.13,-.3-.05*k,cu=.3) for k in range(9)]; pon(s,1.60,aire(.30,500,2600,pk=.5),.14,-.3); pon(s,2.02,madera(420,.12,40),.30,cu=.35); [pon(s,2.12+.075*k,poc(260,420,.03),.07,-.1+.05*k) for k in range(11)]
@nu
def e07(s):
    amb(s,a_casa(4),.008); v=norm(fil(nz(3.6),180,900)*(1+.5*np.sin(pi2*17*tt(3.6)))); amb(s,np.stack([v,v],1) if np.ndim(a_casa(1))==2 else v,.030); titulo(s,.05,.6); titulo(s,.75,.8); pon(s,.95,ting(2349,.9,4.),.05,.3,cu=.3); pon(s,1.55,norm(fil(nz(.42),500,2600)*(1+np.sin(pi2*31*tt(.42)))*env(.42,.05,.1)),.13,.4,cu=.2); pon(s,2.10,voz(.55,lambda u:270*(1.05-.3*u),[(0,'a'),(1,'a')],SI,.22,1.15,.012,.18,.9,51),.11,.4,cu=.25); pon(s,2.5,risa(180,4,.7,52),.08,-.4,cu=.3)
    [pon(s,t,gaviota(1500,.36,53+j),.030,.7,cu=.5) for j,t in enumerate((1.05,2.75))]
@nu
def e08(s):
    amb(s,a_casa(7),.010); pon(s,.12,carton(1.,320,4),.10,-.3,cu=.3); [pon(s,t,norm(np.sign(np.sin(pi2*50*tt(.07)))*env(.07)),.05) for t in(.62,.80)]; pon(s,.95,clic(700,.09,50),.75,cu=.45); pon(s,.95,golpe(1.,.7),.62,cu=.4); pon(s,.98,grave(80,34,.7,5),.36)
    [pon(s,t,poc(900,1500,.04),.07,p,cu=.3) for t,p in((1.75,-.3),(1.86,-.3),(2.25,.3),(2.36,.3))]; habla(s,1.98,6,138,1.05,-.35,0,61,.20,ba=2400); pon(s,3.02,soplo(.35,520),.06,-.3); clicluz(s,3.35,.55,.1); pon(s,3.42,ting(1760,1.2,3.2),.06,cu=.45); pon(s,3.44,brillo(8,1900,.6,62),.09,cu=.45); habla(s,3.94,7,262,1.10,.35,1,63,.20,.1); [pon(s,t,latido(),g) for t,g in((4.9,.45),(5.46,.45))]; [pon(s,4.88+.18*k,poc(700+70*k,1300+70*k,.05),.05,(-1)**k*.4) for k in range(5)]
@nu
def e09(s):
    amb(s,a_casa(3),.008,0,2.15); titulo(s,-.03,.7); pon(s,.55,soplo(.36,480),.05,-.3); pon(s,.95,ting(1976,.7,5.),.17,cu=.4); pon(s,1.06,ting(2637,.9,4.4),.17,cu=.4); pon(s,.95,poc(600,1500),.12); pon(s,1.02,voz(.34,lambda u:200+90*u,[(0,'a'),(1,'a')],SI,.5,1.,.012,.2,.6,71),.12,-.3,cu=.2); pon(s,1.06,voz(.32,lambda u:330+110*u,[(0,'a'),(1,'a')],SI,.5,1.2,.012,.2,.6,72),.11,.3,cu=.2); pon(s,1.57,golpe(1.,.6),.70,cu=.25)
    pon(s,2.08,aire(.13,900,4200,pk=.85),.22); B=2.15; pon(s,B,grito(250,.85,'i',73,1.05,.1),.26,-.3,cu=.35); pon(s,B+.03,grito(520,.95,'i',74,1.25,.05),.24,.3,cu=.35); pon(s,B,golpe(1.,.6),.55,cu=.2)
    for k in range(5): t=B+.571*k; (pon(s,t,boing(190,120,.30,16,.3,9),.13,-.3),pon(s,t,golpe(1.,.4),.34,-.2)) if k else None; (pon(s,t+.286,boing(210,130,.30,16,.3,9),.12,.3),pon(s,t+.286,golpe(1.,.4),.30,.2)) if t+.286<4.8 else None
    pon(s,3.25,risa(230,6,.9,75),.12,-.4,cu=.3); pon(s,3.7,risa(400,6,.9,76),.10,.4,cu=.3); [pon(s,t,fil(golpe(1.,.35),None,700),.75,cu=.5) for t in(3.20,3.42)]; pon(s,3.64,fil(guau(6,118,.95,0,77,900),None,900)*1.6,.34,cu=.6)
@nu
def e10(s):
    amb(s,a_casa(5),.008); T=(0.,.85,1.6,2.35); NB=(1,6,17,40)
    for k,t in enumerate(T): pon(s,t,poc(420+120*k,1200+300*k,.09),.24,cu=.3); titulo(s,t,.6+.12*k); [pon(s,t+.16+(.022*NB[k]+.02)*j/max(1,min(NB[k],14)),carton(1.,120+17*(j%5),80+j+20*k),.20-.05*(NB[k]>9),R.uniform(-.8,.8),cu=.2) for j in range(min(NB[k],14))]
    [pon(s,t,cin(.16,k),.10,(-1)**k*.3,cu=.2) for k,t in enumerate((.12,.42,.62,1.0,1.18,1.36,1.5,1.72,1.84,1.96,2.08,2.2,2.4,2.5,2.6))]; pon(s,2.42,golpe(1.,.8),.66,cu=.25); pon(s,2.72,aire(.14,600,3600,pk=.85),.22); pon(s,2.76,carton(1.4,95,99),.50,cu=.3); pon(s,2.78,golpe(1.,.7),.60,cu=.25); pon(s,2.96,cin(.22,3),.14,.1); habla(s,3.0,6,330,1.05,.2,1,91,.24,.2,4600); pon(s,3.35,voz(.5,lambda u:170+40*u,[(0,'o'),(1,'o')],SI,.14,1.,.012,.18,.8,92,900),.12,-.6,cu=.3)
@nu
def e11(s):
    amb(s,a_casa(5),.010); titulo(s,-.03,.5); habla(s,.34,5,150,.66,.5,0,101,.21); habla(s,1.10,4,158,.56,.5,0,102,.21,.45); pon(s,1.86,aire(.12,900,2600,pk=.6),.08,-.2); pon(s,2.02,grillo(),.04,.2,cu=.3); pon(s,2.48,aire(.36,500,3400,pk=.8),.26,-.4,p2=.5); pon(s,2.54,tela(.32),.18,-.2,p2=.4); pon(s,2.89,palmada(),.22,.5,cu=.25); pon(s,2.89,golpe(1.,.5),.46,cu=.25); habla(s,2.98,5,176,.80,-.3,1,103,.21,.1); titulo(s,2.96,.6); pon(s,3.62,risa(185,5,.85,104),.13,.4,cu=.3); pon(s,3.70,risa(360,5,.8,105),.09,-.1,cu=.3)
@nu
def e12(s):
    titulo(s,-.03,.6); pon(s,.26,metal((92,151,233),1.1,2.6,.5,111),.34,gy=.3); pon(s,.30,norm(fil(nz(1.1),60,520)*(1+.8*np.sign(np.sin(pi2*19*tt(1.1))))*env(1.1,.1,.15)),.24,gy=.35); pon(s,1.32,golpe(1.,1.),.60,gy=.4); titulo(s,1.0,.8); amb(s,a_calle(1),.014,.6,1.75); pon(s,1.68,aire(.14,800,3600,pk=.85),.18)
    amb(s,a_gym(4),.012,1.75,4.9)
    for k,t in enumerate((1.75,2.60,3.45)): titulo(s,t,.7+.15*k); [pon(s,t+.04+.05*j,poc(330+60*(j%4),980+90*(j%4),.07),.13,R.uniform(-.8,.8),cu=.25) for j in range((2,5,8)[k])]; pasos(s,[t+.10+.05*j for j in range((2,5,8)[k])],.12,.2,40*k,.2)
    pon(s,3.80,coro(1.0,[(0,'e'),(.2,'e'),(1,'e')],(150,330),10,sem=112),.26,gy=.35); [pon(s,3.86+R.uniform(0,.9),palmada(),R.uniform(.08,.18),R.uniform(-.9,.9),gy=.25) for k in range(26)]
@nu
def e13(s):
    amb(s,a_gym(8)*.5,.012); pon(s,.0,norm(fil(nz(4.6),60,240)*env(4.6,.6,1.2)),.050); titulo(s,.0,.6); pon(s,.45,golpe(1.,1.2),.92,gy=.5); pon(s,.45,grave(76,28,1.4,2.4),.55); pon(s,1.25,soplo(.55,480),.09,-.2,gy=.2); pasos(s,(2.06,2.28,2.50),.24,.7,60,.0); [pon(s,t+.10,paso(400+j,.6),.06,.7,gy=.5) for j,t in enumerate((2.06,2.28,2.50))]; pon(s,2.66,tela(.34),.15,.4,gy=.2); pon(s,2.92,madera(160,.15,30),.14,.3,gy=.2)
    habla(s,3.04,7,128,.92,-.35,0,121,.22,ba=2300); habla(s,4.10,3,246,.50,.35,0,122,.23,-.05); clicluz(s,4.55,.5,.1); pon(s,4.60,ting(1760,1.1,3.4),.05,gy=.3)
    for j in range(9): t=5.28+.20*j; clicluz(s,t,.40,(-.8,.8,-.5,.5,-.9,.9,0,-.3,.4)[j]); pon(s,t+.02,ting(1760,.9,4.),.035,(-.8,.8,-.5,.5,-.9,.9,0,-.3,.4)[j],gy=.35); pon(s,t-.10,paso(500+j,.9),.12,(-.8,.8,-.5,.5,-.9,.9,0,-.3,.4)[j],gy=.2)
    titulo(s,5.75,.7); [pon(s,t,latido(),g) for t,g in((5.0,.45),(5.6,.5),(6.2,.55),(6.8,.55))]
@nu
def e14(s):
    pon(s,.0,norm(fil(nz(4.),90,420)*env(4.,.3,.5)),.05); titulo(s,-.02,.8); pon(s,.25,poc(500,1500,.09),.20,cu=.3); pon(s,.27,ting(1976,.9,4.),.07,cu=.3); pon(s,.60,aire(2.4,220,900,pk=.5),.10,.4,p2=-.4)
    for k in range(4):
        t=.15+.86*k; m_=motor(1.2,70,88,.3,130+k)*np.sin(np.pi*np.linspace(0,1,int(1.2*F)))[:len(motor(1.2,70,88,.3,130+k))]
        if t<3.2: pon(s,t+.1,m_,.20,-.9,p2=.9); pon(s,t+.5,aire(.5,350,1900,pk=.5),.10,-.6,p2=.6)
    titulo(s,1.35,.7)
    for k in range(1,14): t=1.40+.115*(k-1); pon(s,t,poc(520+45*(k%5),1500+60*(k%5),.06),.17,R.uniform(-.7,.7),cu=.3); pon(s,t,clic(2300,.04,130),.12,cu=.3)
    pon(s,2.82,golpe(1.,.7),.52,cu=.25)
@nu
def e15(s):
    amb(s,a_parque(6),.014); titulo(s,-.02,.5); pasos(s,(.05,.32),.18,-.5,140,.1); pon(s,.85,soplo(.42,430),.07,-.4); habla(s,1.40,4,112,.80,-.4,0,141,.26,-.12,2300); habla(s,2.22,2,104,.40,-.4,0,142,.22,-.2,2300); pasos(s,(2.80,2.96),.24,.3,144,.1); pon(s,3.05,tela(.40),.24); pon(s,3.05,golpe(1.,.6),.44); pon(s,3.12,soplo(.62,420),.10,-.2)
    [(pon(s,t,fil(palmada(),None,1400),.30,.1),pon(s,t,golpe(1.,.3),.16)) for t in(3.98,4.28,4.62)]; titulo(s,3.60,.5); pon(s,4.40,gota(1150),.05,-.2,cu=.4); pon(s,4.05,voz(.30,lambda u:118*(1-.2*u),[(0,'n'),(1,'n')],SI,.5,1.,.02,.2,.6,145,1200),.10,-.3); [pon(s,t,latido(),.42) for t in(3.4,4.0,4.6)]
@nu
def e16(s):
    amb(s,a_parque(2),.014,0,1.75); titulo(s,-.02,.6); [pon(s,t,llaves(150+k),.22,-.4,cu=.25) for k,t in enumerate((.50,.74,.98,1.20))]; pon(s,.66,grito(420,.42,'i',151,1.2,.05),.13,.4,cu=.2); pasos(s,(.72,1.07,1.42),.12,.4,150,.1); pon(s,1.70,aire(.13,800,3200,pk=.85),.16)
    amb(s,a_casa(4),.010,1.75,4.9); [pon(s,t,crunch(.13,160+k,.7),.11,p,cu=.4) for k,(t,p) in enumerate(((1.95,-.4),(2.30,.4),(2.62,-.4),(2.98,.4)))]; titulo(s,1.85,.6); pon(s,2.45,golpe(1.,.4),.10,gy=.4); habla(s,3.55,3,258,.62,.4,1,152,.23,-.05); [pon(s,t,latido(),.42) for t in(3.9,4.46)]; [pon(s,4.05+.18*k,poc(700+70*k,1300+70*k,.05),.05,(-1)**k*.4,cu=.3) for k in range(5)]; pon(s,4.12,risa(180,4,.6,153),.09,-.4,cu=.35)
@nu
def e17(s):
    amb(s,a_parque(3),.013,0,2.45); titulo(s,.10,.6); [pon(s,t,fil(metal((230,410,690),.18,18,.5,170+k),None,2200),.22,-.2,cu=.15) for k,t in enumerate((.22,.67,1.08))]; pon(s,.45,soplo(.45,470),.08,-.2); pon(s,.62,voz(.42,lambda u:310*(1-.25*u),[(0,'n'),(1,'n')],SI,.2,1.2,.02,.17,.8,171),.07,.3,cu=.2)
    pon(s,1.13,motor(1.32,46,78,.55,172),.62,0,cu=.15); pon(s,1.15,golpe(1.,.7),.60,cu=.2); pon(s,1.18,chasquido(300,3000,16,.35),.36,-.6); pon(s,1.55,golpe(1.,.4),.30,-.6); pon(s,1.24,grito(230,.30,'o',173,1.05,.1),.16,-.2,cu=.2); pon(s,1.22,grito(430,.34,'a',174,1.2,.1),.15,.3,cu=.2); habla(s,1.55,5,215,.62,-.2,1,175,.23,.55)
    pon(s,2.40,aire(.13,800,3600,pk=.85),.20); B=2.45; amb(s,a_casa(3),.008,B,5.2); [pon(s,t,latido(),.5) for t in(B+.05,B+.38)]; pon(s,B+.60,aire(.46,500,5200,pk=.55),.40,-.5,p2=.9); pon(s,B+.62,tela(.42),.34,-.3,p2=.8); pon(s,B+.98,golpe(1.,.9),.70,cu=.25); pon(s,B+1.06,grito(500,.55,'a',176,1.2,.1),.15,.3,cu=.25); pon(s,B+1.04,voz(.5,lambda u:150+50*u,[(0,'o'),(1,'o')],SI,.3,1.,.012,.18,.8,177),.12,-.3,cu=.25)
    [pon(s,B+t,ting(f_,1.0,3.8),.055,p,cu=.4) for t,f_,p in((1.12,2637,-.5),(1.30,2960,0),(1.46,3320,.5),(2.02,2794,-.2),(2.24,3136,.4))]; titulo(s,B+1.47,.8); pon(s,B+1.55,motor(1.15,38,52,.12,178)*np.clip(tt(1.15)/.5,0,1)[:len(motor(1.15,38,52,.12,178))],.24,cu=.1)
@nu
def e18(s):
    amb(s,lluvia_(4.5),.050); titulo(s,.05,.6); [(pon(s,t,paso(750+k,1.1,1.2),.20,.0,cu=.1),pon(s,t+.17,paso(770+k,1.,1.2),.17,.2,cu=.1)) for k,t in enumerate((.08,.44,.80,1.12))]; pon(s,.10,esfuerzo(.7,150,.3,181),.12,0,cu=.15); pon(s,.35,motor(1.45,92,46,.2,182)*np.linspace(.5,1,int(1.45*F))[:len(motor(1.45,92,46,.2,182))],.30,-.9,p2=-.35); pon(s,1.22,norm(np.sin(pi2*np.cumsum(np.interp(tt(.45),[0,.45],[1850,1500]))/F)*env(.45,.1,.15)),.030,-.4,cu=.2); pon(s,1.24,voz(.26,lambda u:300+60*u,[(0,'i'),(1,'i')],SI,.3,1.2,.012,.2,.7,183),.09,.3,cu=.2); pon(s,1.72,poc(700,500,.06),.10,-.4)
    pon(s,2.10,aire(.13,800,3400,pk=.85),.18); titulo(s,2.22,.9); pon(s,2.20,golpe(1.,.6),.42,cu=.2)
    for j,p in enumerate((-.7,-.35,.05,.35)): [pon(s,2.22+.05*j+.36*k,paso(800+10*j+k,1.2,1.2),.20,p,cu=.1) for k in range(6)]
    habla(s,2.95,4,160,.85,-.4,1,184,.24,.35); [pon(s,3.42,esfuerzo(.7,f_,.4,185+j),.13,p,cu=.15) for j,(f_,p) in enumerate(((122,-.6),(236,-.3),(150,.1),(260,.4)))]; pon(s,3.70,motor(.65,40,86,.5,189),.34,.6,cu=.1)
@nu
def e19(s):
    amb(s,a_casa(1),.010,0,1.25); v=norm(fil(nz(1.3),180,900)*(1+.5*np.sin(pi2*17*tt(1.3)))); amb(s,np.stack([v,v],1),.028,0,1.25); titulo(s,-.02,.6); pon(s,.42,aire(.86,260,5200,pk=.95),.34); pon(s,1.25,golpe(1.,.8),.55); amb(s,a_mar(3),.120,1.25,4.2); [pon(s,t,gaviota(f_,.40,190+j),.065,p,p2=-p,cu=.2) for j,(t,f_,p) in enumerate(((1.45,1450,-.7),(1.95,1650,.5),(2.35,1520,.6),(3.35,1400,-.5)))]; titulo(s,1.80,.7); pon(s,2.15,voz(.7,lambda u:285*(1.05-.3*u),[(0,'a'),(1,'a')],SI,.25,1.15,.012,.18,.9,195),.12,.4); pon(s,2.75,risa(185,5,.8,196),.12,-.4); pon(s,2.9,risa(350,5,.8,197),.10,.4)
@nu
def e20(s):
    amb(s,a_casa(8),.010); titulo(s,-.02,.5); pon(s,.22,carton(1.,170,201),.22,-.2,cu=.35); pon(s,.34,norm(fil(nz(.4),300,2600)*env(.4,.05,.2)),.09,-.2,cu=.3); pon(s,.74,voz(.36,lambda u:140+40*u,[(0,'n'),(1,'n')],SI,.12,1.,.02,.18,.8,202),.12,-.3,cu=.3); pon(s,1.30,aire(.14,700,2800,pk=.85),.16); pon(s,1.36,golpe(1.,1.),.62,cu=.4); titulo(s,1.42,.5); pon(s,1.62,soplo(.55,1500),.09); pon(s,1.75,tela(.24),.07); titulo(s,2.20,.8); [pon(s,t,latido(),g) for t,g in((1.95,.45),(2.55,.55),(3.05,.5))]
    pon(s,3.12,aire(.12,900,2800,pk=.8),.12); pon(s,3.35,voz(.30,lambda u:170+60*u,[(0,'a'),(1,'a')],SI,.5,1.,.012,.2,.6,203),.11,-.3,cu=.25); habla(s,3.80,3,166,.60,-.3,0,204,.21,.35); habla(s,4.55,9,250,1.45,.35,1,205,.22,-.05); [pon(s,t,latido(),g) for t,g in((5.2,.45),(5.8,.5),(6.4,.5))]; [pon(s,5.45+.18*k,poc(700+60*k,1300+60*k,.05),.055,(-1)**k*.4,cu=.3) for k in range(6)]; pon(s,6.05,risa(190,5,.8,206),.12,-.3,cu=.3); pon(s,6.12,risa(350,4,.7,207),.09,.3,cu=.3)
@nu
def e21(s):
    amb(s,a_casa(3),.008,0,2.75); titulo(s,-.02,.5); pon(s,.26,tela(.34),.10,.3); pon(s,.70,tela(.12),.10); pon(s,.72,golpe(1.,.4),.24); [pon(s,t,latido(),.55) for t in(.82,1.42,2.02,2.55)]; pon(s,2.68,aire(.16,500,2400,pk=.85),.12); amb(s,a_mar(5),.105,2.75,6.6); titulo(s,3.20,.9); pon(s,3.20,grave(88,34,.9,4),.30); pon(s,3.12,tela(.30),.06,.2); [pon(s,t,gaviota(1400,.4,210+j),.035,p,cu=.3) for j,(t,p) in enumerate(((3.9,.6),(5.5,-.5)))]; [pon(s,t,latido(),.42) for t in(3.6,4.2)]; pon(s,4.75,golpe(1.,.9),.72,gy=.3); pon(s,4.75,madera(150,.3,16),.36,gy=.3)
