# partitura.py: cada golpe en su sitio.  uso: partitura.py salida.wav
from son import *
tum=lambda g=1.:grave(140,68,.18,20,.5)*g
def nada(s,t,g=1.): pon(s,t,tum(),.30*g,cu=.3); pon(s,t+.02,voz(.46,lambda u:178*(1-.26*u),[(0,'u'),(.35,'a'),(1,'u')],lambda u:np.sin(np.pi*np.clip(u*1.04,0,1))**.6,.03,.92,.008,.2,.7,5,1800),.11*g,cu=.35)
def despierta(s,t,pul,n=2): pon(s,t,bip(n,.034,.022),.26,-.15,cu=.25); pon(s,t+pul-.10,aire(.12,700,3600,pk=.9),.30); pon(s,t+pul,golpe(1.,.5),.62,cu=.25); pon(s,t+pul,chasquido(1300,6500,75),.30,cu=.2); pon(s,t+pul,madera(200),.25,cu=.3)
grillo=lambda:norm(np.concatenate([np.sin(pi2*4650*tt(.017))*np.sin(np.pi*tt(.017)/.017) if k%2==0 else np.zeros(int(.026*F)) for k in range(7)]))
def timbre(f): t=tt(1.5); return norm(sum(a*np.sin(pi2*f*r*t)*np.exp(-t*(2.6+1.4*j)) for j,(r,a) in enumerate(((1,1),(2.01,.5),(3.02,.32),(4.2,.18),(6.8,.08))))*np.clip(t/.002,0,1)+.12*np.pad(chasquido(1500,7000,120,.05),(0,int(1.5*F)-int(.05*F))))
# ---------- 1. a la barra
s='s01'; amb(s,a_gym(3),.020); pon(s,0,aire(.44,320,2300,pk=.75),.34,gy=.15); pon(s,.03,crujido(.36,130,1),.10,gy=.2); pon(s,.06,esfuerzo(.36,120,.30,2),.10); pon(s,.41,grave(92,44,.34,11),.42,gy=.2); pon(s,.41,metal(BARRA,.9,4.5,.4,3),.15,.2,gy=.4)
pon(s,.40,coro(.95,[(0,'o'),(.6,'o'),(1,'u')],(110,240),10,sem=1),.17,gy=.45); pon(s,.32,tum(),.22); pon(s,1.03,aire(.22,2200,380,pk=.7),.34); pon(s,1.24,golpe(1.,.8),.85,gy=.28); pon(s,1.24,paso(1,1.2),.30,-.2,gy=.2); pon(s,1.255,paso(2,1.2),.26,.2,gy=.2)
pon(s,1.68,tela(.28),.13); pon(s,1.72,aire(.24,600,2400),.13); pon(s,2.02,ting(2637,1.1,4.5),.13,-.1,gy=.3); pon(s,2.04,brillo(5,2300,.18,3),.07,gy=.3); pon(s,2.44,aire(.50,450,5200,pk=.80),.46,-.7,p2=.7)
# ---------- 2. hace un año
s='s02'; amb(s,a_parque(4),.016); pon(s,0,golpe(1.,.5),.42,cu=.2)
for k,t in enumerate((.18,.42,.66,.88)): pon(s,t,fil(crunch(.12,k,.7),hi=2600),.13,cu=.15)
for (tp,p,f0,n,fv,su,sm_) in((1.02,-.5,235,6,148,0.,21),(1.72,.5,262,6,212,.34,22),(2.44,-.5,205,6,132,.26,23)):
    pon(s,tp-.38,paso(sm_,.9),.15,p*1.5); pon(s,tp-.20,paso(sm_+9,.9),.17,p); pon(s,tp-.11,aire(.12,700,2600,pk=.85),.15,p); pon(s,tp,boing(f0,f0*.52),.36,p*.4,cu=.2); pon(s,tp,poc(420,240,.06),.16,p*.4); pon(s,tp,poc(),.12,p); pon(s,tp+.06,guau(n,fv,.92,0,sm_,2100,su),.19,p,cu=.3)
pon(s,2.94,desliza(1300,420,.42,7,.02),.045); pon(s,3.35,carton(.6,120),.22,-.3,cu=.2); [pon(s,t,paso(40+k,.9),.13,p) for k,(t,p) in enumerate(((3.22,-.7),(3.30,.7),(3.46,-.9),(3.55,.9)))]
# ---------- 3. la mano en el aire
s='s03'; amb(s,a_parque(4),.016); [pon(s,(k/2-.1)*1.42/2.602,paso(50+k,1.),.26,-.8+.33*k) for k in range(1,6)]; pon(s,.14,aire(.28,420,1700),.13); pon(s,.20,desliza(430,820,.20,1,.0),.045); pon(s,.78,aire(.66,260,900),.09,-.3,p2=.5)
pon(s,1.45,palmada(),.78,.15,gy=.30); pon(s,1.45,grave(110,48,.3,12),.34); pon(s,1.47,brillo(5,1500,.12,9),.06); pon(s,1.84,aire(.30,4600,260,pk=.45),.36,.5,p2=-.3); pon(s,2.10,norm(barre(1.30,260,520,.5,760)*env(1.30,.3,.4)),.050)
pon(s,2.22,grillo(),.040,.5,cu=.3); pon(s,2.78,grillo(),.040,.5,cu=.3); pon(s,2.50,desliza(640,235,.62,6,.025),.075,cu=.3); pon(s,2.50,tela(.6),.025,.4)
# ---------- 4. se acabó
s='s04'; amb(s,a_casa(4),.010); [pon(s,t,boing(f,f*.6,.42,9,.32,8),.20,cu=.35) for t,f in((.55,165),(.98,150))]; [pon(s,t-.02,crujido(.16,210,k),.045,cu=.3) for k,t in enumerate((.55,.98))]; pon(s,1.24,soplo(.48,760),.12,cu=.35)
pon(s,2.26,tela(.26),.16,cu=.2); pon(s,2.30,aire(.18,700,2600),.11); pon(s,2.33,crujido(.29,290,5),.075); pon(s,2.62,palmada(),.55,gy=.25); pon(s,2.62,golpe(1.,.9),.95,gy=.30); pon(s,2.62,grave(96,30,1.15,3.0),.60); pon(s,2.80,golpe(1.,.6),.46,gy=.2)
# ---------- 5. las 5:30
s='s05'; amb(s,a_casa(2),.010); pon(s,0,bip(4),.30,-.3,cu=.30); pon(s,.36,bip(4),.30,.3,cu=.30); pon(s,.30,tela(.24),.08,-.5); pon(s,.48,aire(.25,480,3800,pk=.9),.46,-.4,p2=0); pon(s,.72,golpe(1.,.9),1.0,gy=.22); pon(s,.72,madera(180,.3,18),.48,cu=.35); pon(s,.72,chasquido(1200,6500,60),.40,cu=.3); pon(s,.73,boing(430,310,.30,24,.2,10),.07)
[pon(s,.735+.157*k,loza(60),.13*.55**k,.45,cu=.4) for k in range(5)]
# ---------- 6. día 1
s='s06'; amb(s,a_gym(3),.020); pon(s,-.10,aire(.24,900,4200,pk=.4),.30); pon(s,.02,golpe(1.,.5),.44,cu=.2); pon(s,.12,traca(2.35,21,.25,1.,1),.13,.1,gy=.2); pon(s,.48,esfuerzo(1.45,110,.22,3),.17,cu=.2); pon(s,1.96,esfuerzo(.62,150,.30,4,'g',1.),.22,cu=.25)
[pon(s,t,discos(1.,70+k,7),.045,-.6,gy=.35) for k,t in enumerate((.02,1.208,2.416))]; [pon(s,t,soplo(.26,1500),.030,-.6) for t in(.45,1.66)]
# ---------- 7. los días pasan
s='s07'; amb(s,a_casa(7),.010); A=[0,1.12,1.46,1.76,2.74,3.04,3.32,4.58,4.85,5.09,5.29,5.49]
[pon(s,A[k]+.0,tum(),.26,cu=.3) for k in(0,3,6,11)]; pon(s,.06,tela(.24),.12,cu=.2); pon(s,.12,crujido(.20,230,8),.06,cu=.2); pon(s,.26,esfuerzo(.30,130,.2,6),.08,cu=.3); nada(s,.66)
despierta(s,A[1],.17,3); pon(s,A[2],aire(.28,400,2300),.26); pon(s,A[2]+.03,soplo(.24,1300),.16); pon(s,A[2]+.24,discos(1.,80,6),.15,gy=.2)
[pon(s,A[3]+t,boing(f,f*.58,.36,15,.32,8.5),.24,-.3,cu=.35) for t,f in((.22,290),(.44,265))]; nada(s,A[3]+.58)
despierta(s,A[4],.15,2); pon(s,A[5],aire(.27,1800,350),.26); pon(s,A[5]+.04,traca(.2,24,.6,1.,3,DISCO[2:]),.09,gy=.2); pon(s,A[5]+.02,esfuerzo(.24,120,.3,7),.12)
pon(s,A[6]+.02,aire(.22,480,2900,pk=.8),.20,cu=.2); pon(s,A[6]+.62,golpe(1.,.6),.55,cu=.3); pon(s,A[6]+.62,palmada(),.22,cu=.3); pon(s,A[6]+.63,boing(150,86,.80,8,.42,4.2),.42,cu=.25); nada(s,A[6]+.96,.9)
despierta(s,A[7],.12,2); pon(s,A[8],soplo(.22,1100),.20); pon(s,A[8]+.16,paso(90,1.2),.30); pon(s,A[8],aire(.22,420,2000),.18); despierta(s,A[9],.08,1); pon(s,A[10],aire(.20,500,2600),.26); pon(s,A[10]+.10,discos(1.,84,6),.15,gy=.2)
nada(s,A[11]+.28,1.25); pon(s,A[11]+.28,golpe(1.,.6),.26,cu=.3); pon(s,A[11]+.46,soplo(.32,640),.08,cu=.3)
# ---------- 8. el bíceps
s='s08'; amb(s,a_casa(4),.010); t=tt(.86); pon(s,0,norm(fil(nz(.86),1900,6200)*np.abs(np.cos(34*t/1.0))**1.4*env(.86,.03,.02)),.11,.2,cu=.25); pon(s,0,tum(),.26,cu=.3); pon(s,.36,tela(.34),.08,-.3); pon(s,.52,crujido(.34,250,11),.085,-.3); 
pon(s,.86,rasga(.44),.70,-.25,gy=.12); pon(s,.86,golpe(1.,.8),.85,gy=.22); pon(s,.98,aire(.24,700,2700,pk=.8),.14,cu=.2); pon(s,1.58,madera(880,.10,52),.14,.2,cu=.4); pon(s,1.655,madera(1010,.08,64),.09,.25,cu=.4); pon(s,1.62,aire(.18,800,4200),.28)
[pon(s,1.72+t,grave(88,43,.27,12,.6),.72*g,cu=.1) for t,g in((.132,1.),(.395,.9),(.658,1.),(.90,.8))]; [pon(s,1.72+t,crujido(.10,330,20+k),.04) for k,t in enumerate((.10,.36,.62))]; pon(s,1.83,golpe(1.,.4),.36); [pon(s,1.72+t,ting(f,.9,5),.10,p,cu=.35) for t,f,p in((.12,2637,-.4),(.36,3136,.5),(.57,3729,-.6))]
pon(s,2.80,aire(.28,380,2500),.24); pon(s,2.89,golpe(1.,.6),.52,cu=.2); pon(s,2.90,brillo(8,1800,.42,5),.13,cu=.3); pon(s,2.96,voz(.62,lambda u:190+170*np.sin(np.pi*np.clip(u*.8,0,1)),[(0,'u'),(.25,'i'),(1,'i')],lambda u:np.clip(u/.1,0,1)*np.clip((1-u)/.3,0,1),.07,1.,.012,.17,1.,31),.13,cu=.35); [pon(s,t,paso(100+k,1.1),.28,cu=.2) for k,t in enumerate((3.07,3.55))]
# ---------- 9. paquetes
s='s09'; amb(s,a_casa(5),.010); pon(s,.03,timbre(659.3),.20,.25,cu=.45); pon(s,.33,timbre(523.3),.20,.25,cu=.45); pon(s,.40,aire(.22,1700,420),.13); pon(s,.62,carton(1.,140),.50,cu=.25); pon(s,.63,soplo(.18,700),.10)
for k,(x,_,_,tc,_,_,_) in enumerate(CAJ:=__import__('e3').CAE): pon(s,tc-.10,aire(.11,1500,500),.06,x*1.6); pon(s,tc,carton(1.,(132,150,118,160,142,172,136,178)[k],k),.50+.02*k,x*1.6,cu=.25)
pon(s,1.80,golpe(1.,.5),.44); pon(s,1.84,ting(2960,.7,6),.08); pon(s,1.70,aire(.36,380,6200,pk=.94),.32)
for j in range(5): tj=2.05+.36*j; pon(s,tj,chasquido(2600,14000,34,.25),.34,cu=.2); pon(s,tj,grave(105,46,.28,11,.7),.50); pon(s,tj,aire(.20,3400,600,pk=.25),.28,(-1)**j*.4); pon(s,tj+.03,tela(.18),.15,(-1)**j*-.3); pon(s,tj+.02,ting((2489,2794,2637,2960,3322)[j],.7,6),.07,(-1)**j*.5,cu=.4)
pon(s,3.90,aire(.22,500,4000,pk=.8),.30)
# ---------- 10. arroz con pollo
s='s10'; amb(s,a_casa(5),.010); pon(s,.08,golpe(1.,.6),.52,cu=.2); movil_=lambda k:fil(discos(1.,200+k,6),1100,3200); [pon(s,.10+.5*k,movil_(k),.050,.65) for k in range(9)]; pon(s,.28,loza(1),.10,-.1,cu=.3); pon(s,.46,fil(crunch(.13,3,.7),hi=3000),.14); pon(s,.62,fil(crunch(.11,4,.7),hi=3000),.12); pon(s,.62,aire(.30,300,2200,pk=.85),.24)
d=3.10; t=tt(d); vs=[x for k in range(15) for x in((k/15,'m'),((k+.5)/15,'a'))]+[(1,'m')]; pon(s,.84,voz(d,lambda u:128*(1+.10*np.sin(pi2*1.1*u*d)+.12*u),vs,lambda u:.35+.65*np.sin(np.pi*((u*15)%1))**.8,.05,.95,.015,.18,.9,41,2900),.155,cu=.2)
for k in range(30): tk=.84+k*.1053; (pon(s,tk,loza(300+k),.075,-.15,cu=.25) if k%2 else pon(s,tk,crunch(.085,300+k,.9),.12,.12,cu=.15)); pon(s,tk-.02,aire(.09,900,2600),.055,(-1)**k*.5)
pl=lambda q:int(1+46*float(np.clip((q-.8)/3.1,0,1)**2*(3-2*np.clip((q-.8)/3.1,0,1)))**1.35) if q>.8 else 1; np0=0; ul=-1
for i in range(int(4.85*30)): v=min(26,pl(i/30)-1); (pon(s,i/30,loza(500+v),.12+.002*v,-.65,cu=.3),) if v>np0 and i/30-ul>.055 else None; ul=i/30 if v>np0 and i/30-ul>.055 else ul; np0=max(np0,v)
pon(s,3.98,loza(777),.16,-.65,cu=.35); pon(s,4.05,desliza(330,120,.13,0,0),.18); pon(s,4.26,eructo(.58),.62,cu=.35); pon(s,4.26,grave(70,34,.6,4,.1),.28); [pon(s,4.30+.052*k,loza(800+k),.05*(1-k/10),-.65,cu=.3) for k in range(9)]
# ---------- 11. peso muerto
s='s11'; amb(s,a_gym(5),.020); pon(s,.05,golpe(1.,.5),.44,cu=.2); pon(s,.44,metal(BARRA,.5,8,.4,9),.07,gy=.3); pon(s,.62,crujido(1.30,88,12),.17,gy=.2); pon(s,.62,traca(1.25,19,.2,1.,5,DISCO[2:]),.075,-.5,gy=.25); pon(s,.78,esfuerzo(1.18,104,.52,8,'g',1.),.24,cu=.2)
VA=[(0,'a'),(.36,'a'),(.46,'m'),(.60,'o'),(1,'o')]; TI=[(0,'i'),(.40,'i'),(.52,'e'),(.66,'a'),(1,'a')]; SY=lambda u:np.clip(u/.06,0,1)*(1-.55*np.exp(-((u-.46)/.05)**2))*np.clip((1-u)/.3,0,1)
for (t,v,f,p,g,k) in((.84,VA,(120,200),-.45,.24,1),(1.06,TI,(170,265),.5,.21,2),(1.36,VA,(120,215),-.35,.22,3),(1.60,TI,(150,255),.4,.23,4)): pon(s,t,coro(.50,v,f,6,am=SY,sem=50+k),g,gy=.35)
pon(s,1.96,golpe(1.,1.),1.0,gy=.30); pon(s,1.96,grave(92,28,1.3,2.8),.62); pon(s,1.965,discos(1.,21,3.),.30,gy=.4); pon(s,1.99,coro(1.0,[(0,'e'),(.7,'e'),(1,'a')],(120,270),13,sem=61),.32,gy=.45); pon(s,2.02,tum(),.3)
pon(s,2.55,aire(.27,1900,260,pk=.85),.32); [(pon(s,2.82+t,golpe(1.,1.),1.12*g,gy=.35),pon(s,2.82+t,discos(1.,22+k,3.2),.72*g,-.35,gy=.4),pon(s,2.826+t,discos(1.,32+k,3.4),.66*g,.35,gy=.4)) for k,(t,g) in enumerate(((0,1.),(.185,.42),(.37,.20)))]; pon(s,2.82,grave(80,26,1.2,3.0),.80)
pon(s,3.24,aire(.16,600,2800,pk=.85),.20,-.4); pon(s,3.39,palmada(),.95,-.3,gy=.35); pon(s,3.39,grave(110,46,.3,11),.40); pon(s,3.42,coro(.92,[(0,'e'),(.5,'e'),(1,'e')],(125,275),12,sem=71),.27,gy=.4); [pon(s,t,palmada(),g,p,gy=.35) for t,g,p in((3.52,.34,.5),(3.66,.22,-.6),(3.74,.26,.3),(3.86,.20,-.2),(3.93,.24,.6),(4.06,.18,-.5),(4.14,.20,.2),(4.25,.16,.5))]
# ---------- 12. definición
s='s12'; amb(s,a_casa(4),.010); pon(s,-.08,aire(.20,700,4000,pk=.45),.26); pon(s,.08,golpe(1.,.6),.52,cu=.2); pon(s,.36,loza(2),.07,-.2,cu=.3); pon(s,.62,tripas(.80,1),.62,cu=.3); pon(s,.62,grave(62,38,.7,3,.0),.22)
pon(s,1.42,aire(.18,600,2300),.15,-.2,p2=.4); [pon(s,t,fil(crunch(.12,600+k,.7),hi=2800),.13,.5,cu=.2) for k,t in enumerate((1.52,1.74,1.96,2.16))]; pon(s,1.50,voz(.70,lambda u:138*(1+.10*np.sin(pi2*1.4*u)),[(0,'m'),(.25,'a'),(.5,'m'),(.75,'a'),(1,'m')],None,.04,.95,.01,.18,.7,44,1900),.09,.5,cu=.25); pon(s,1.66,poc(900,1300,.05),.05); pon(s,2.21,gota(),.10,.1,cu=.4)
pon(s,2.20,aire(.20,2300,600),.15); pon(s,2.36,golpe(1.,.5),.40); pon(s,2.50,aire(.18,420,1900,pk=.8),.13); pon(s,2.80,crunch(.30,7,1.7),.62,cu=.2); pon(s,2.80,chasquido(700,4200,50),.30); [pon(s,t,crunch(.10,70+k,1.),.22,cu=.15) for k,t in enumerate((2.98,3.08))]
# ---------- 13. correr al amanecer
s='s13'; amb(s,a_mar(4),.075); [pon(s,k/4.1,paso(130+k,1.25,.8),.50,(-1)**k*.14,cu=.12) for k in range(15)]; [pon(s,.12+k*.488,soplo(.20,1750 if k%2 else 1000),.085) for k in range(7)]; pon(s,.42,golpe(1.,.4),.34); pon(s,0,norm(fil(nz(3.4),260,1300)*env(3.4,.2,.2)),.022)
sm3=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1)); ul=0; dv=240
for i in range(int(3.*60)): v=int(240+125*sm3((i/60-.45)/2.5)); (pon(s,i/60,clic(1500+700*(v-240)/125,.035,170),.05,.3),) if v//4!=dv//4 else None; dv=v
pon(s,2.72,aire(.28,350,3600,pk=.9),.26); pon(s,2.98,golpe(1.,.9),.95,gy=.25); pon(s,2.98,grave(92,30,1.,3.4),.55); pon(s,3.0,brillo(6,2100,.2,8),.08,cu=.3)
# ---------- 14. la calle
s='s14'; amb(s,a_calle(5),.050); [(pon(s,k/1.84,paso(150+k,1.6,.9),.56,(-1)**k*.10,cu=.18),pon(s,k/1.84,grave(76,40,.22,15,.1),.26)) for k in range(8)]
for t,n,f,d,p,su,k in((.45,4,196,.78,-.5,0.,1),(1.45,5,250,.90,.5,.30,2),(2.55,5,172,.86,-.5,.0,3)): pon(s,t,poc(380,1150),.15,p); pon(s,t+.05,guau(n,f,d,1,80+k,4200,su),.20,p,cu=.25)
pon(s,.85,coro(.7,[(0,'u'),(.3,'o'),(1,'o')],(130,260),7,sem=81),.085,.2,gy=.2) if False else pon(s,.85,coro(.7,[(0,'u'),(.3,'o'),(1,'o')],(130,260),7,sem=81),.085,gy=.2); pon(s,2.05,coro(.8,[(0,'o'),(1,'o')],(120,250),7,sem=82),.075,gy=.2)
pon(s,3.46,ting(2793,1.1,4.5),.16,-.1,cu=.4); pon(s,3.50,brillo(6,2300,.22,12),.08,cu=.35)
# ---------- 15. el novato
s='s15'; amb(s,a_gym(4),.020); pon(s,0,traca(1.10,21,.7,1.,9),.12,-.3,gy=.2); pon(s,.02,esfuerzo(.98,158,.18,14,'n',1.05),.15,-.3,cu=.2); [pon(s,t,paso(170+k,1.5),.44,p,cu=.15) for k,(t,p) in enumerate(((.40,.9),(.64,.6),(.90,.35)))]
pon(s,.98,clic(1600,.06,90),.13); pon(s,.99,aire(.44,380,1700,pk=.6),.17); pon(s,1.40,metal(BARRA,.7,6,.3,14),.07,-.2,gy=.3); pon(s,1.10,voz(.40,lambda u:176+70*u,[(0,'o'),(1,'o')],None,.08,1.06,.012,.17,.9,15),.085,-.3,cu=.25); pon(s,1.16,tum(),.34); pon(s,1.46,golpe(1.,.5),.40,cu=.2)
pon(s,1.72,tela(.30),.09,.3); pon(s,2.02,aire(.40,1400,300,pk=.9),.10,-.2); pon(s,2.08,tela(.30),.12,.1); pon(s,2.42,palmada(),.34,-.2,cu=.25); pon(s,2.42,golpe(1.,.5),.44,cu=.2); pon(s,2.44,brillo(8,1900,.36,17),.13,cu=.3)
pon(s,2.50,metal(BARRA,1.2,3.4,.6,15),.24,-.1,gy=.4); pon(s,2.505,golpe(1.,.5),.26,gy=.2); pon(s,2.73,metal(BARRA,.8,5,.5,16),.10,.1,gy=.4); pon(s,2.62,aire(.16,600,2400),.12,-.3); pon(s,2.70,coro(.80,[(0,'e'),(1,'e')],(140,265),5,sem=91),.13,gy=.35)
# ---------- 16. el espejo
s='s16'; amb(s,a_casa(7),.009); [pon(s,t,latido(),g) for t,g in((.14,.50),(.86,.55),(1.72,.42),(2.30,.42))]; pon(s,.66,tela(.40),.055,cu=.2); pon(s,1.22,aire(.15,500,2000,pk=.9),.12); pon(s,1.36,golpe(1.,.7),.62,cu=.35); pon(s,1.36,grave(84,38,.8,5,.2),.40); pon(s,1.37,cristal(1.5,1),.13,cu=.3)
pon(s,1.54,tum(),.26); pon(s,1.87,tum(),.28); pon(s,2.12,aire(.66,280,5600,pk=.93),.27,-.5,p2=.3); pon(s,2.74,golpe(1.,1.),1.0,gy=.32); pon(s,2.74,grave(92,27,1.5,2.5),.70); pon(s,2.75,cristal(1.9,2),.36,gy=.2); pon(s,2.78,brillo(9,1700,.5,21),.13,gy=.3)
pon(s,3.76,tripas(.80,5),.62,cu=.3); pon(s,3.76,grave(60,36,.7,3,.0),.22); pon(s,4.58,aire(.18,600,2300),.12); [pon(s,4.84+.143*k,tela(.10),.050,.3) for k in range(6)]; pon(s,4.76,poc(360,1100),.16); pon(s,4.92,voz(.56,lambda u:168*(1-.10*u+.05*np.sin(pi2*3*u)),[(0,'e'),(1,'e')],lambda u:np.sin(np.pi*((u*3)%1))**.8*(1-.35*u),.14,.95,.012,.18,.8,33,3000),.13,.1,cu=.3); pon(s,5.72,aire(.44,450,5000,pk=.76),.42)
# ---------- 17. día 366
s='s17'; amb(s,a_gym(2),.020); pon(s,.06,golpe(1.,.5),.50,cu=.2); pon(s,.15,tela(.30),.15); pon(s,.30,desliza(1850,2500,.07,0,0),.028,gy=.2); pon(s,.46,soplo(.22,900),.08); pon(s,.68,aire(.24,320,2500,pk=.75),.32); pon(s,.70,paso(190,1.3),.30,gy=.2); pon(s,.90,palmada(),.24,gy=.3); pon(s,.90,metal(BARRA,1.1,3.4,.5,18),.26,gy=.4); pon(s,.90,grave(96,44,.3,11),.34); pon(s,.96,crujido(.40,130,19),.08,gy=.2); pon(s,1.36,aire(.30,300,1500,pk=.9),.22)
# ---------- mezcla
def ir(d,lo,hi,pre,sem): r=np.random.default_rng(sem); t=tt(d); x=r.normal(0,1,(len(t),2))*np.exp(-t*6.9/d)[:,None]*np.clip(t/.004,0,1)[:,None]; x=fil(fil(x,lo=lo),hi=hi); [x.__setitem__((int(k*F),c),x[int(k*F),c]+g) for k,c,g in((.011,0,3.),(.017,1,2.6),(.026,0,1.9),(.034,1,1.6))]; x/=np.sqrt((x**2).sum(0)); return np.pad(x,((int(pre*F),0),(0,0)))
con=lambda x,h:np.stack([fftconvolve(x[:,c],h[:,c])[:len(x)] for c in(0,1)],1)
m=sec+con(sg,ir(1.15,220,6500,.012,1))*.62+con(sp,ir(.42,300,7500,.004,2))*.55
m=m[:int(round(DUR*F))]; m=fil(m,lo=28); m*=1.30; m=np.tanh(m*.9)/.9 # calor en los golpes
pk=maximum_filter1d(np.abs(m).max(1),int(.006*F)); g=np.minimum(1,.84/(pk+1e-9)); w=np.hanning(int(.008*F)); g=np.convolve(np.pad(g,(len(w),len(w)),'edge'),w/w.sum(),'same')[len(w):-len(w)]; m=m*g[:,None]; m[-int(.012*F):]*=np.linspace(1,0,int(.012*F))[:,None]
wf.write(sys.argv[1],F,(np.clip(m,-.97,.97)*32767).astype(np.int16)); print('segundos',len(m)/F,'pico',np.abs(m).max())
for s_ in OF: a=int(OF[s_]*F); b=int(min([v for v in OF.values() if v>OF[s_]]+[DUR])*F); print(s_,'%.2f'%OF[s_],'rms %.1f'%(20*np.log10(np.sqrt((m[a:b]**2).mean())+1e-9)),end=' | ')
