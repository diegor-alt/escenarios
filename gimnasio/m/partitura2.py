# partitura2.py: el sonido de las historias (sin música).  uso: HIST=1 partitura2.py salida.wav
import re
_src=open('/home/user/gimnasio/m/partitura.py').read(); _par=re.split(r'\n(?=# ---------- )',_src); exec(_par[0]); _mez=[x for x in _par if x.startswith('# ---------- mezcla')][0]
_B={re.search(r"s='(s\d\d)'",x).group(1):x for x in _par[1:] if re.search(r"s='(s\d\d)'",x)}
NU={}; nu=lambda f:NU.__setitem__(f.__name__,f)
SI=lambda u:np.clip(u/.08,0,1)*np.clip((1-u)/.3,0,1)
def risa(f=330,n=5,d=.8,sem=0,esc=1.1): return voz(d,lambda u:f*(1.12-.22*u+.06*np.sin(pi2*n*u)),[(0,'a'),(1,'a')],lambda u:np.clip(np.sin(np.pi*((u*n)%1)),0,1)**.8*(1-.45*u),.20,esc,.012,.18,.9,sem,4200)
def grito(f,d=.3,v='u',sem=0,esc=1.2,caida=.25): return voz(d,lambda u:f*(1+.10*np.sin(np.pi*np.clip(u*1.5,0,1))-caida*u),[(0,v),(1,v)],SI,.08,esc,.012,.17,1.,sem,4500)
def ninos(d): # patio lejano: voces de niños muy flojas
    y=np.zeros((int((d+.5)*F),2)); r=np.random.default_rng(5)
    for k in range(int(d*7)): x=grito(r.uniform(300,520),r.uniform(.15,.45),r.choice(['a','e','i','o']),100+k,1.25,r.uniform(0,.3))*r.uniform(.2,1); i=int(r.uniform(0,d-.4)*F); p=r.uniform(-.9,.9); y[i:i+len(x),0]+=x[:len(y)-i]*(1-p)/2; y[i:i+len(x),1]+=x[:len(y)-i]*(1+p)/2
    return norm(fil(y[:int(d*F)],250,2200))
def bar(d): # murmullo de restaurante
    y=np.zeros((int((d+1)*F),2)); r=np.random.default_rng(9)
    for k in range(int(d*5)): x=guau(int(r.integers(2,6)),r.uniform(110,240),r.uniform(.5,1.1),1,200+k,900)*r.uniform(.3,1); i=int(r.uniform(0,d-.3)*F); p=r.uniform(-.9,.9); x=x[:len(y)-i]; y[i:i+len(x),0]+=x*(1-p)/2; y[i:i+len(x),1]+=x*(1+p)/2
    for k in range(int(d*1.2)): x=loza(900+k)*r.uniform(.05,.16); i=int(r.uniform(0,d-.4)*F); p=r.uniform(-.9,.9); x=x[:len(y)-i]; y[i:i+len(x),0]+=x*(1-p)/2; y[i:i+len(x),1]+=x*(1+p)/2
    return norm(y[:int(d*F)])
titulo=lambda s,t,g=1.: (pon(s,t,golpe(1.,.6),.46*g,cu=.2),pon(s,t-.05,aire(.14,600,2600,pk=.8),.14*g))
habla=lambda s,t,n,f,d,p=0.,al=1,k=0,g=.19,su=0.,ba=3800: (pon(s,t-.03,poc(380,1150),.11,p),pon(s,t+.02,guau(n,f,d,al,k,ba,su),g,p,cu=.28))
pasos=lambda s,L,g=.24,p=0.,k0=0,cu=.2,peso=1.: [pon(s,t,paso(300+k0+j,peso),g,p*(1 if np.ndim(p)==0 else 1),cu=cu) for j,t in enumerate(L)]
# ================= PARTE 1
@nu
def p1(s):
    amb(s,a_parque(6),.013); amb(s,ninos(5.3)*np.interp(tt(5.3),[0,3.2,3.9,5.3],[1,1,.15,.10])[:,None],.055); titulo(s,.0,.8)
    for tp,f_,p,j in((.72,400,-.7,0),(1.32,430,.6,1),(1.86,350,-.4,2),(2.32,380,.8,3)): pon(s,tp-.14,grito(f_,.26,'u',20+j),.24,p*.6,cu=.2); pon(s,tp-.12,poc(420,1250),.13,p*.6); pon(s,tp+.02,tela(.14),.08,p); pasos(s,[tp+.26+k*.19 for k in range(4)],.20,p,j*7,.15); pon(s,tp+.20,aire(.42,420,1700,pk=.4),.09,p,p2=np.sign(p)*1.)
    pon(s,3.10,norm(barre(1.7,240,480,.5,620)*env(1.7,.4,.5)),.055); pon(s,3.42,golpe(1.,.9),.80,cu=.2); pon(s,3.42,grave(90,34,.9,4),.50); pon(s,3.55,soplo(.40,620),.05); pon(s,4.05,soplo(.30,1300),.12,-.4); habla(s,4.32,2,330,.42,-.4,0,31,.17)
@nu
def p2(s):
    amb(s,a_casa(5),.010); titulo(s,.10,.8); pon(s,.12,voz(.34,lambda u:360+80*u,[(0,'i'),(1,'i')],SI,.10,1.3,.012,.17,1.,3),.08,cu=.3)
    for k in range(5): pon(s,1.0+.42*k,clic(2300 if k%2==0 else 1750,.05,110),.20,.35 if k%2 else -.35,cu=.5); pon(s,1.0+.42*k,madera(900 if k%2==0 else 700,.08,60),.07,.35 if k%2 else -.35,cu=.5)
    pon(s,1.20,desliza(560,250,1.2,3,.02),.030,cu=.3); pon(s,1.62,golpe(1.,.6),.46,cu=.3); pon(s,1.85,soplo(.45,560),.06,cu=.3)
    pasos(s,(2.62,2.84,3.02),.16,.6,60,.3); pon(s,3.10,clic(1300,.05,90),.24,.2,cu=.4); titulo(s,2.95,.5); pon(s,3.33,loza(12),.14,0,cu=.35); pon(s,3.36,brillo(8,1900,.40,7),.10,cu=.35); habla(s,3.66,5,255,.86,.4,1,33,.18,.15)
@nu
def p3(s):
    amb(s,a_casa(3),.010); titulo(s,.12,.6)
    for tc in(.85,1.65): pon(s,tc-.10,aire(.24,700,4200,pk=.45),.28); pon(s,tc,golpe(1.,.5),.40,cu=.2)
    for k in range(9): t=.10+k/3.4; (pon(s,t,crunch(.11,40+k,.8+.12*k),.13+.012*k,cu=.15),pon(s,t+.10,poc(300,520,.05),.05))
    for t in np.r_[np.arange(.45,.85,.4),np.arange(1.0,1.65,.16),np.arange(1.74,2.7,.075)]: pon(s,t,loza(int(t*100)),.055,-.5,cu=.3)
@nu
def p4(s):
    amb(s,a_parque(5),.013); titulo(s,.08,.8); pon(s,.20,tela(.26),.12); pon(s,.30,crunch(.12,5,.5),.04); [pon(s,t,latido(),g) for t,g in((.35,.34),(.86,.38),(1.34,.30))]
    habla(s,1.46,8,292,1.36,.5,1,36,.17,.1); [pon(s,t,palmada(),.12,.1,cu=.25) for t in(1.56,1.95,2.34)]
    pon(s,2.62,golpe(1.,.8),.72,cu=.25); pon(s,2.64,crunch(.34,8,1.8),.52,cu=.2); pon(s,2.64,chasquido(900,5200,40),.34,cu=.3); pon(s,2.66,grave(98,34,.8,4.2),.46); pon(s,2.98,desliza(560,190,.85,5,.03),.060,cu=.3); pasos(s,(3.12,3.40,3.68,3.98),.17,.6,80); pon(s,3.35,soplo(.5,520),.07)
@nu
def p6(s):
    amb(s,a_casa(5),.012); pon(s,0,aire(.16,2600,700),.12); habla(s,.30,6,238,1.05,.5,0,41,.18,ba=3000); pon(s,.10,tela(.2),.05); pon(s,1.96,aire(.30,300,2300,pk=.7),.18); habla(s,2.16,7,225,1.15,.5,0,42,.17,ba=3000)
    for k in range(3): t=2.35+.74*k; pon(s,t,latido(),.95); pon(s,t+.02,norm(np.sin(pi2*1180*tt(.10))*env(.10,.004,.03)),.075,cu=.4); pon(s,t,grave(70,34,.4,9,.1),.34)
@nu
def p8a(s):
    amb(s,a_casa(3),.010); titulo(s,.10,.7); pon(s,.42,brillo(10,1800,.5,3),.14,.3,cu=.35); pon(s,.44,ting(2637,1.4,3.),.10,.3,cu=.4); pon(s,.95,ting(3136,1.2,3.4),.07,.4,cu=.4); pon(s,.50,voz(.55,lambda u:150+40*u,[(0,'o'),(1,'o')],SI,.14,1.,.012,.18,.8,45),.09,-.3,cu=.25); pon(s,.92,tela(.30),.08,-.3)
@nu
def p8b(s):
    amb(s,a_casa(4),.010); habla(s,.22,5,196,.98,.5,0,46,.18); pon(s,1.52,tela(.16),.12,-.3); pon(s,1.62,golpe(1.,.6),.56,cu=.2); habla(s,1.64,4,148,.62,-.4,0,47,.26); habla(s,2.42,5,232,.78,.5,1,48,.18,.3); pon(s,2.40,poc(500,1400),.12,.4)
@nu
def p8c(s):
    amb(s,a_casa(4),.010); pon(s,.05,aire(.18,500,2400,pk=.9),.14); pon(s,.45,aire(.18,500,2400,pk=.9),.14)
    for t,g in((.24,.9),(.64,1.1)): pon(s,t,metal((980,1570,2410,3900),.5,9,.5,51),.26*g,cu=.35); pon(s,t,madera(170,.25,18),.60*g,cu=.3); pon(s,t,golpe(1.,.5),.55*g,cu=.2)
    pon(s,.93,aire(.20,900,4000,pk=.5),.24); pon(s,1.02,metal((1900,2870,4100),.5,8,.3,52),.05,.4,cu=.4); pon(s,1.06,tela(.24),.09,.4); titulo(s,1.30); pon(s,1.32,ting(2349,1.2,3.6),.07,.3,cu=.4)
@nu
def p12(s):
    amb(s,a_gym(7),.014); [pon(s,t,gota(980+60*k),.055,.7,gy=.6) for k,t in enumerate((.42,1.62,3.9,5.3))]; titulo(s,.0,.55); titulo(s,.12,.55); pon(s,.55,soplo(.60,540),.09,-.2,gy=.15)
    pasos(s,(1.56,1.76,1.96),.24,.6,90,.1); pon(s,2.36,madera(130,.3,14),.34,.3,gy=.15); pon(s,2.30,crujido(.26,150,8),.07,.3,gy=.2); pon(s,2.12,tela(.30),.09,.4); pon(s,2.98,palmada(),.12,-.1,gy=.2)
    habla(s,2.98,10,112,1.62,.4,0,55,.24,ba=2400); habla(s,4.86,4,108,.80,.4,0,56,.26,ba=2400); pon(s,5.72,aire(.35,300,2200,pk=.85),.18); pon(s,6.35,chasquido(1500,9000,50),.50,gy=.2); pon(s,6.35,golpe(1.,.7),.80,gy=.2); pon(s,6.37,ting(2093,1.,4.),.07,gy=.3)
@nu
def p13(s):
    amb(s,a_casa(3),.012); pon(s,-.02,tum(),.20); titulo(s,-.03,.3); titulo(s,.55,.4); pon(s,1.08,tela(.30),.08,-.3); pon(s,1.62,clic(1500,.06,80),.42,cu=.4); pon(s,1.62,madera(520,.09,50),.16,cu=.3); pon(s,1.95,soplo(.38,700),.08,-.3,cu=.25)
@nu
def p15(s):
    amb(s,a_casa(5),.010); titulo(s,-.02); pon(s,.60,tela(.30),.08,-.2); pon(s,1.02,metal((1900,2870,4100),.6,7,.3,57),.09,.2,cu=.4); pon(s,1.10,aire(.45,300,1700,pk=.7),.14); pon(s,1.20,tela(.36),.12)
    pon(s,2.30,aire(.18,700,4200,pk=.5),.28); [pon(s,2.40+k*.21,tela(.20),.22,(-1)**k*.3) for k in range(5)]; pon(s,2.44,esfuerzo(.90,140,.4,58),.17,cu=.2); titulo(s,2.55); [pon(s,2.52+k*.22,boing(210+20*k,150,.20,18,.25,12),.06) for k in range(4)]
    pon(s,3.40,golpe(1.,1.),1.,gy=.35); pon(s,3.40,grave(86,26,1.4,2.6),.70); pon(s,3.80,golpe(1.,.7),.60,gy=.3)
# ================= PARTE 2
@nu
def q1(s):
    amb(s,a_casa(5),.008); titulo(s,-.02,.6); [pon(s,.04+k*.20,tela(.20),.22,(-1)**k*.3) for k in range(5)]; pon(s,.10,esfuerzo(.80,140,.4,58),.17,cu=.2); pon(s,.86,aire(.18,500,4200,pk=.9),.32)
    pon(s,1.02,poc(260,900,.10),.40); pon(s,1.08,golpe(1.,1.),1.0,gy=.3); pon(s,1.08,grave(92,30,1.1,3.),.55); pon(s,1.12,brillo(10,1800,.5,61),.16,cu=.35); pon(s,1.18,voz(.62,lambda u:170+150*np.sin(np.pi*np.clip(u*.8,0,1)),[(0,'i'),(.2,'a'),(1,'a')],SI,.08,1.02,.012,.17,1.,62),.17,cu=.3)
    pon(s,2.48,aire(.22,700,4200,pk=.5),.30); pon(s,2.56,golpe(1.,.8),.72,gy=.3); pon(s,2.57,metal((620,1010,1730),.7,7,.4,63),.10,gy=.4); titulo(s,2.80,.7); pon(s,3.6,soplo(.4,800),.05)
@nu
def q5(s):
    amb(s,a_gym(6),.014); titulo(s,.02,.6); pon(s,.0,norm(barre(2.5,180,900,.6)*env(2.5,1.2,.25)),.13); [pon(s,t,latido(),g) for t,g in((.20,.55),(.92,.62),(1.62,.70),(2.20,.76))]; [pon(s,t,paso(400+k,1.3),.20,gy=.6) for k,t in enumerate((.36,1.10))]
    pon(s,1.24,aire(.30,300,1500,pk=.4),.18); titulo(s,1.42,.7); [pon(s,t,ting(f,1.3,3.2),.075,p,cu=.45) for t,f,p in((1.50,2637,-.4),(1.75,3136,.5),(2.00,3520,-.2))]; pon(s,1.55,brillo(9,2000,.8,66),.10,cu=.4)
    B=2.55; pon(s,B-.08,aire(.18,900,4200,pk=.5),.26); pon(s,B+.12,voz(.40,lambda u:150+60*u,[(0,'o'),(1,'o')],SI,.14,1.,.012,.18,.8,67),.10,-.2,cu=.25); pon(s,B+.62,desliza(1500,430,.32,0,0),.10,-.3)
    pon(s,B+.95,golpe(1.,.9),1.,-.2,gy=.25); pon(s,B+.95,discos(1.,68,4),.34,-.3,gy=.3); pon(s,B+.95,crunch(.16,9,1.6),.30,-.3); pon(s,B+1.06,voz(1.15,lambda u:250+190*np.sin(np.pi*np.clip(u*1.2,0,1))**.7+14*np.sin(pi2*7*u),[(0,'a'),(.7,'a'),(1,'i')],lambda u:np.clip(u/.05,0,1)*np.clip((1-u)/.25,0,1),.12,1.02,.016,.18,1.1,69),.30,-.1,gy=.25)
    [pon(s,B+1.06+.37*k,paso(410+k,1.5),.36,-.1) for k in range(1,4)]; pon(s,B+1.25,voz(.35,lambda u:330+90*u,[(0,'o'),(1,'a')],SI,.12,1.25,.012,.17,1.,70),.09,.5,cu=.3)
@nu
def q6(s):
    amb(s,a_gym(5),.018); habla(s,.18,5,282,.86,.5,1,71,.18,.25); habla(s,1.36,5,158,1.0,-.4,1,72,.18); [pon(s,1.50+.16*k,poc(700+90*k,1300+90*k,.05),.09,-.3+.15*k) for k in range(5)]; pon(s,1.42,brillo(7,2300,.5,73),.06,-.2,cu=.35)
    pon(s,2.55,boing(420,200,.30,20,.2,10),.08,-.3); pon(s,2.72,grillo(),.05,.3,cu=.3); pon(s,3.02,grillo(),.05,.3,cu=.3); pon(s,3.28,golpe(1.,.5),.44,cu=.2); habla(s,3.30,5,226,.60,-.4,1,74,.24,.2); pon(s,3.58,risa(345,6,.95,75),.15,.5,cu=.3)
@nu
def q7(s):
    amb(s,a_gym(3),.018,0,3.0); pon(s,.33,palmada(),.90,gy=.35); pon(s,.60,palmada(),.80,gy=.35); habla(s,.38,4,128,.62,0,0,81,.28,ba=3200)
    for t,g,p in((1.32,.6,-.6),(1.86,.6,.6)): habla(s,t+.02,3,(236 if p<0 else 188),.42,p,1,int(t*40),.16); pon(s,t+.14,palmada(),.42*g/.6,p,gy=.3); pasos(s,[t+.48+.18*k for k in range(4)],.22,p,int(t*10),.15); pon(s,t+.40,aire(.40,420,1700,pk=.4),.09,p,p2=np.sign(p)*1.)
    pon(s,2.42,soplo(.45,560),.07); pon(s,2.99,chasquido(500,5200,30),.26,cu=.3); pon(s,2.99,grave(80,36,.5,6),.30); amb(s,a_parque(1),.016,3.0,3.75); pon(s,3.02,ninos(.72),.05); pon(s,3.70,aire(.16,900,3200,pk=.8),.16)
    amb(s,a_casa(4),.008,3.75,7.25); pasos(s,(3.92,4.12),.18,.6,120); pon(s,4.40,tela(.22),.10,.1); [pon(s,t,latido(),g) for t,g in((4.30,.45),(4.92,.55),(5.50,.62))]; habla(s,4.36,6,268,1.15,.45,1,82,.19); pon(s,4.82,voz(.26,lambda u:210+90*u,[(0,'o'),(1,'o')],SI,.12,1.,.012,.18,.8,83),.10,-.3,cu=.25)
    pon(s,5.52,brillo(12,1700,.8,84),.15,cu=.4); [pon(s,5.52+.16*k,poc(700+60*k,1300+60*k,.05),.07,(-1)**k*.4) for k in range(8)]; titulo(s,5.75,.7); pon(s,5.93,golpe(1.,1.),1.,gy=.3); pon(s,5.93,grave(92,30,1.1,3.),.58)
@nu
def q8(s):
    amb(s,a_parque(2),.014,0,1.45); [pon(s,k/2.9,paso(430+k,1.2,.8),.34,-.25,cu=.1) for k in range(5)]; [pon(s,.10+k/2.9,paso(440+k,1.,.8),.26,.35,cu=.1) for k in range(5)]; [pon(s,.10+.40*k,soplo(.18,1600 if k%2 else 1000),.07,-.3) for k in range(4)]; titulo(s,.0,.6); titulo(s,.30,.6); pon(s,.55,aire(.5,350,2400,pk=.6),.16,.2,p2=.6); pon(s,.92,risa(350,4,.5,85),.10,.5)
    B=1.45; pon(s,B-.08,aire(.20,900,4200,pk=.5),.26); pon(s,B,golpe(1.,.6),.5,cu=.2)
    for k,t in enumerate((B+.02,B+.52,B+1.28)): pon(s,t,golpe(1.,.4),.34); pon(s,t+.02,habla_:=grito((330,350,390)[k],.42,'e',86+k,1.22,.05),.17,.2,cu=.25)
    pon(s,B+.05,esfuerzo(.70,120,.3,89),.15,cu=.2); pon(s,B+.80,esfuerzo(.70,128,.35,90),.16,cu=.2)
    B=3.05; pon(s,B-.08,aire(.20,900,4200,pk=.5),.26); pon(s,B+.02,crujido(.66,120,91),.15,cu=.2); pon(s,B+.02,esfuerzo(.62,132,.4,92),.17,-.4,cu=.2); pon(s,B+.05,voz(.6,lambda u:290+60*u,[(0,'n'),(1,'n')],None,.10,1.2,.02,.17,.8,93),.09,.4,cu=.2); pon(s,B+.55,aire(.17,500,3400,pk=.95),.24)
    pon(s,B+.72,golpe(1.,.9),1.,gy=.25); pon(s,B+.72,madera(150,.35,14),.62,cu=.3); pon(s,B+.74,loza(94),.10,.4,cu=.3); pon(s,B+.90,grito(390,.42,'i',95,1.25,.0),.20,.4,cu=.3); titulo(s,B+1.14,.6); pon(s,B+.95,boing(260,120,.5,14,.3,6),.10,-.4)
@nu
def q9(s):
    amb(s,bar(5.4),.060); pon(s,0,aire(.20,900,3000,pk=.4),.14); habla(s,.28,7,176,1.10,0,0,101,.18); pon(s,1.76,poc(500,900),.07); pon(s,2.10,aire(.25,300,2400,pk=.95),.22)
    for p,k in((-.45,0),(.45,1)): pon(s,2.35+.012*k,madera(230+30*k,.2,22),.62,p,cu=.3); pon(s,2.35+.012*k,clic(1200,.06,60),.40,p,cu=.3); pon(s,2.85+.05*k,poc(420,1500,.07),.30,p,cu=.3)
    pon(s,2.35,golpe(1.,.5),.60,cu=.2); pon(s,3.02,grillo(),.055,.1,cu=.3); pon(s,3.42,risa(185,5,.95,103),.12,-.4,cu=.3); pon(s,3.52,risa(340,6,1.0,104),.12,.4,cu=.3); titulo(s,3.60,.7); pon(s,3.62,brillo(9,2000,.7,105),.09,cu=.35); [pon(s,3.50+.16*k,poc(700+60*k,1300+60*k,.05),.06,(-1)**k*.5) for k in range(8)]
@nu
def q11(s):
    amb(s,a_calle(5),.045); v=.84; [(pon(s,k/(2*v),paso(150+k,1.6,.9),.46,(-1)**k*.10-.15,cu=.18),pon(s,k/(2*v)+.02,paso(170+k,1.1,.9),.26,.3,cu=.18)) for k in range(7)]; titulo(s,-.03); pon(s,-.03,golpe(1.,.9),.6,gy=.2)
    for k in range(34): t=.35+k*.107+R.uniform(-.03,.03); pon(s,t,palmada(),R.uniform(.05,.13),R.uniform(-.9,.9),gy=.12) if t<3.9 else None
    habla(s,1.38,4,172,.80,-.5,1,111,.19); habla(s,2.78,5,246,.86,.5,1,112,.18,.30); pon(s,.9,coro(.8,[(0,'u'),(.3,'o'),(1,'o')],(130,260),7,sem=81),.07,gy=.2)
@nu
def q12(s):
    amb(s,a_gym(6),.014); [pon(s,t,gota(980+60*k),.05,.7,gy=.6) for k,t in enumerate((.45,2.0,5.2))]; titulo(s,.0,.6); titulo(s,.28,.6); pon(s,.60,soplo(.5,560),.07,-.3,gy=.15); pasos(s,(1.06,1.26,1.46),.26,.6,130,.1); pon(s,1.88,madera(130,.3,14),.36,.3,gy=.15); pon(s,1.62,tela(.3),.10,.4)
    pon(s,2.16,tela(.40),.18,.1); pon(s,2.58,brillo(8,2000,.5,113),.11,-.3,cu=.35); pon(s,2.62,voz(.30,lambda u:190+60*u,[(0,'o'),(1,'o')],SI,.12,1.05,.012,.18,.8,114),.09,-.4,cu=.25); habla(s,2.78,6,150,1.16,.4,0,115,.23,ba=3000); pon(s,4.38,palmada(),.14,-.1,gy=.2); habla(s,4.35,4,146,.84,.4,0,116,.24,ba=3000); pon(s,5.0,ting(2637,1.,4.),.05,-.3,cu=.4)
@nu
def q13(s):
    amb(s,a_casa(7),.009); [pon(s,t,latido(),g) for t,g in((.14,.50),(.86,.55),(1.72,.42),(2.30,.42))]; pon(s,.66,tela(.40),.055,cu=.2); pon(s,1.22,aire(.15,500,2000,pk=.9),.12); pon(s,1.36,golpe(1.,.7),.62,cu=.35); pon(s,1.36,grave(84,38,.8,5,.2),.40); pon(s,1.37,cristal(1.5,1),.13,cu=.3)
    pon(s,1.54,tum(),.26); pon(s,1.87,tum(),.28); pon(s,2.12,aire(.66,280,5600,pk=.93),.27,-.5,p2=.3); pon(s,2.74,golpe(1.,1.),1.0,gy=.32); pon(s,2.74,grave(92,27,1.2,2.8),.70); pon(s,2.75,cristal(1.2,2),.34,gy=.2); pon(s,2.78,brillo(9,1700,.5,21),.13,gy=.3)
@nu
def q14(s):
    amb(s,a_mar(6),.095); v=.60; [(pon(s,k/(2*v),paso(500+k,1.,.9),.17,-.15,cu=.1),pon(s,k/(2*v)+.03,paso(520+k,.8,.9),.11,.2,cu=.1)) for k in range(7)]; titulo(s,.25,.55); titulo(s,.75,.55); titulo(s,2.60,.6); titulo(s,3.0,.8); pon(s,3.0,grave(88,34,.9,4),.34); pon(s,4.5,golpe(1.,.9),.62,gy=.3); pon(s,4.52,ting(2093,1.4,3.),.06,gy=.4)
import os as _os
if _os.environ.get('HIST')=='3': exec(open('/home/user/gimnasio/m/partitura3.py').read())
for _m,_s in ORD: NU[_s](_s) if _s in NU else exec(_B[_s])
exec(_mez)
