# e5.py: definición, la calle, el novato y el espejo del final
from e4 import *
from e2 import _lg
def brocoli(E,M4,z=1.): h=E.hueso(M4); M=E.nm; E.cono(E.grupo(),M['tallo'],h,(0,-.035*z,0),(0,.012*z,0),.010*z,.014*z,0,capa=3); g=E.grupo(); [E.elip(g,M['verde'],h,(.021*z*math.cos(a)*(k>0),(.024+.010*(k==0))*z,.021*z*math.sin(a)*(k>0)),(.0185*z,.0175*z,.0185*z),.004,mus=60+k,de=.9,capa=3) for k,a in enumerate((0,.4,1.6,2.9,4.1,5.3))]
def burger(E,M4,z=1.,mord=0): # hamburguesa gigante
    h=E.hueso(M4); S=E.material; M=E.nm; pan=S('pan',luz='#dd9a48',medio='#b87430',sombra='#6c3a16',hondo='#36190a',brillo='#ffdca0',plumas=.4,tex=.10,bri=.8,brt=.94,rim=.8,clase=870); car=S('carne',luz='#7a3f24',medio='#5a2a18',sombra='#2f130c',hondo='#180806',plumas=.5,tex=.25,texf=30,rim=.6,clase=871); que=S('queso',luz='#ffc63a',medio='#e39a22',sombra='#93560f',hondo='#4a2808',plumas=.1,tex=.04,bri=.7,brt=.94,rim=.8,clase=872); lec=S('lechuga',luz='#86c552',medio='#5b9a3c',sombra='#2f5c26',hondo='#152c12',plumas=.4,tex=.12,rim=.7,clase=873)
    def capas(y,al,r,m,rr=.01): g=E.grupo(); E.cil(g,m,h,(0,y*z,0),r*z,al*z,rr*z,capa=3); (E.elip(g,m,h,(-.115*z,y*z,.085*z),(.060*z,.09*z,.060*z),.003,op=1,capa=3) if mord else None)
    capas(-.052,.016,.118,pan,.014); capas(-.027,.0085,.128,lec,.006); capas(-.006,.013,.122,car,.010); capas(.012,.0055,.130,que,.004); capas(.028,.010,.120,car,.008); capas(.042,.0055,.128,que,.004); g=E.grupo(); E.elip(g,pan,h,(0,.048*z,0),(.122*z,.070*z,.122*z),0,capa=3); E.corte(g,pan,h,(0,.046*z,0),RX(180),capa=3); (E.elip(g,pan,h,(-.115*z,.07*z,.085*z),(.060*z,.09*z,.060*z),.003,op=1,capa=3) if mord else None)
    R=random.Random(2); [E.elip(E.grupo(),M['blanco'],h,(.10*z*u*math.cos(a),(.048+.070*math.sqrt(max(0,1-(u*.10/.122)**2)))*z,.10*z*u*math.sin(a)),(.0065*z,.0035*z,.0045*z),0,capa=1) for u,a in ((R.uniform(.1,.95),R.uniform(0,6.28)) for _ in range(20))]
    for a,l in((1.2,.035),(2.0,.05),(.4,.028)): E.cono(E.grupo(),que,h,(.126*z*math.cos(a),.012*z,.126*z*math.sin(a)),(.128*z*math.cos(a),(.012-l)*z,.128*z*math.sin(a)),.012*z,.006*z,0,capa=1)
# --- 12. definición: un brócoli y las tripas cantando
def s12(t,i):
    q=dos(t); n=int(t*15); E=Escena(); comida(E); Y=.80; mesa(E,Y); FF=dict(F3,gordo=.30); ru_=max(0,1-abs(q-1.02)/.42) if .6<q<1.44 else 0; vi_=ru_*math.sin(q*70)
    L=pista([(0,dict(cab=(20,0,0),mira=(0,-.50),boca='triste',cejas=(1.,-1.),parp=.25,ojos=1.,mD=v3(-.13,Y+.17,.30),espalda=7.)),(.44,dict(cab=(18,0,0),mira=(0,-.50))),(.62,dict(cab=(26,0,0),mira=(0,-.52),boca='o',cejas=(1.3,-.4),parp=.05,ojos=1.2),'sal'),(1.30,dict(cab=(24,0,0),mira=(0,-.52))),(1.46,dict(cab=(4,36,4),mira=(.75,.05),boca='o',ojos=1.45,parp=0.,cejas=(1.4,-.4)),'sal'),(2.18,dict(cab=(3,38,4),mira=(.78,.0),boca='o')),(2.36,dict(cab=(4,0,0),mira=(0,0),boca='seria',cejas=(-.3,1.2),parp=.24,ojos=1.),'reb'),(2.50,dict(mD=v3(-.13,Y+.17,.30))),(2.68,dict(mD=v3(-.07,1.125,.185),boca='abierta',cab=(6,0,0)),'sal'),(2.80,dict(boca='aprieta',cejas=(-.3,1.3))),(2.90,dict(mD=v3(-.13,1.09,.26))),(3.5,dict(cab=(4,0,0)))])(q)
    mD=L.pop('mD'); L.update(FF,raiz=v3(0,.60,-.20),manoD=mD+v3(.003*vi_,0,0),manoI=v3(.27,Y+.055,.20),codoD=v3(-.8,.95,.1),codoI=v3(.8,.95,.1),punD='agarra',giD=(-20,-24,0),tripa=(.010*vi_,.010*vi_,.014*vi_)); 
    for l,s in(('I',1),('D',-1)): L['pie'+l]=v3(s*.16,.08,.30)
    w=actor(E,L,dict(R3,logo=logo(),logon='c1',logop=(.0,.035,.050)),cinta=ROJO); m=w['manoD']@T(0,.05,.035)@RZ(-75)@RX(-10); h=E.hueso(m); g=E.grupo(); E.cono(g,E.nm['acero'],h,(0,-.10,0),(0,.07,0),.0065,.005,0,capa=3); [E.cono(g,E.nm['acero'],h,(x*.4,.066,0),(x,.115,0),.0032,.0024,.002,capa=3) for x in(-.012,0,.012)]
    if q<2.78: brocoli(E,m@T(0,.125,0)@RZ(10),1.15)
    plato(E,0,Y,.33,.21); muslo(E,T(.055,Y+.035,.33)@RY(25)@RZ(82),.62) ; E.elip(E.grupo(),E.nm['arroz'],0,(-.045,Y+.016,.335),(.044,.026,.034),0,capa=1); [E.elip(E.grupo(),E.nm['arroz'],0,(-.045+.05*math.cos(k*2.1),Y+.020,.345+.042*math.sin(k*2.1)),(.0085,.0085,.016),0,RY(k*50),capa=1) for k in range(3)]
    # el amigo y su hamburguesa
    a=sal((q-.0)/.01); bi=.5-.5*math.cos(q*7.5); G=dict(raiz=v3(0,.62,0),cab=(4+3*bi,-14,2),boca='llena' if int(q*7.5/math.pi)%2 else 'abierta',mira=(-.5,0),cejas=(1.,.2),parp=.4,espalda=8.,manoI=v3(.12,1.02+.06*bi,.29),manoD=v3(-.12,1.02+.06*bi,.29),codoI=v3(.6,.8,.1),codoD=v3(-.6,.8,.1),punI='abierta',punD='abierta',giI=(-85,0,0),giD=(-85,0,0),pieI=v3(.15,.08,.3),pieD=v3(-.15,.08,.3)); gw=gente(E,2,G,sitio=(.62,0,-.34),rumbo=-26,capa=3); mm=(gw['manoI'][:3,3]+gw['manoD'][:3,3])/2; burger(E,T(*(mm+v3(-.015,.055,.05)))@RY(-26)@RX(-14),1.18,1)
    cy=mix(0,1,sm((q-1.42)/.2)*(1-sm((q-2.22)/.2))); dz=sm((t-2.30)/.2); c=camx(v3(.10*cy,1.30,2.42-.30*cy-.42*dz)+tem(t,.010*ru_),(.0+.20*cy,1.215-.02*cy-.005*dz,0),42,giro=0); f=pinta(E,c,telon('b3',.60,.36,1.42,4.,.66,tinte=(1.12,1.,.88)),n,luz=(-.42,.9,.5),contra=(.9,.35,-.35),centro=(0,1.1,.1),radio=1.3); p=Papel(); c2=p.c
    letras(c2,'DEFINICIÓN',540,270,176,esc=reb((t-.08)/.14),rot=-4,col='#ffcf4a')
    if .62<t<1.42: r=t-.62; onom(c2,'GRRRRR…',540,1260,220,esc=reb(r/.12)*(1-ent((r-.70)/.1))*(1+.05*math.sin(t*60)),n=int(t*30),rot=-5,cols=('#f7ecd4','#e8542c'),sep=1.05)
    if 1.62<t<2.25: X,Y_,_=pantalla(c,(w['cab']@np.r_[.028,.005,.098,1])[:3]); r=(t-1.62)/.6; c2.drawLine(X,Y_,X+2,Y_+66*r,pin('#bfe6f2',235,9)); gota(c2,X+2,Y_+74*r,13)
    if 2.80<t<3.1: X,Y_,_=pantalla(c,(w['cab']@np.r_[0,.03,.1,1])[:3]); r=(t-2.80)/.3; chispas(c2,X,Y_,90,300,12,4,u=r,w=12); onom(c2,'¡CRAC!',765,1050,200,esc=reb(r*.3/.1),n=n,rot=8)
    f=p.sobre(f)
    if t<.12: f=latigo(f,420*(1-t/.12)+3,90)
    return final(f,i)
s12.dur=3.15
# --- 13. correr hasta definir
def s13(t,i):
    q=t; n=i//2; E=Escena(); suelo(E,m='asfalto' if False else 'suelo'); g=sm((q-.35)/2.6); FF=mezF(dict(F3,gordo=.32),F4,g); FF['rojo']=.12; v=2.05; L=corre(q*v); L.update(FF); jad=int(q*v*2)%2
    L.update(cab=(-3+3*math.cos(4*math.pi*q*v),2*math.sin(2*math.pi*q*v),0),boca='aprieta' if q<2.7 else 'sonrisa',cejas=(-.1,1.1) if q<2.7 else (.3,.6),parp=.24,punI='puno',punD='puno'); ro=dict(R3,logo=logo(),logon='c1',logop=(.0,.035,.050)); w=actor(E,L,ro,cinta=ROJO)
    im=abs(math.cos(2*math.pi*q*v)); z=sm(t/3.4); c=camx(v3(.55-.35*z,.72+.10*z,3.15-.30*z)+v3(0,.012*im,0),(0,1.245+.012*im+.02*z,0),45,giro=3-4*z); X,Y_,_=pantalla(c,(0,0,-30)); f=telon('b9s',.5,.52,1.30-.16*z,2.0,.95)
    f=pinta(E,c,f,n,luz=(-.35,.8,.75),contra=(.75,.35,-.65),rimc='#ffb060'); f=rayas(f,i,90+0,0) if False else f; R=random.Random(i); m=np.zeros((H,W),np.uint8)
    for k in range(26): # líneas del suelo que corren hacia atrás
        x0=R.uniform(-3.,3.); z0=R.uniform(-6,2.); a=pantalla(c,(x0,0.004,z0)); b=pantalla(c,(x0,0.004,z0-R.uniform(.5,1.6))); 
        if a[2]>.3 and b[2]>.3: cv2.line(m,(int(a[0]*Q*16),int(a[1]*Q*16)),(int(b[0]*Q*16),int(b[1]*Q*16)),190,max(1,int(5*Q)),cv2.LINE_AA,4)
    y0=int(Y_*Q); m[:max(0,y0)]=0; hu=np.abs(f.astype(np.int16)-np.int16([138,192,217])).sum(2)<120; al=(m.astype(np.float32)/255*hu*.55)[...,None]; f=(f*(1-al)+np.float32(hexa('#5a3a22'))*al).astype(np.uint8)
    f=rayos(f,i//2,540,900,760,36,op=.35); p=Papel(); c2=p.c; suda(c2,c,w['cab'],t+1,7,.04,.55,22)
    letras(c2,'DEFINICIÓN',540,250,150,rot=-4,col='#ffcf4a',esc=1-ent((t-.30)/.12)) if t<.42 else None
    d=int(240+125*sm((t-.45)/2.5)); letras(c2,'DÍA %d'%d,540,250,186,esc=reb((t-.42)/.13),rot=-4) if t>.42 else None
    f=p.sobre(f)
    if 2.98<t<3.11: f=golpetazo(f,int((t-2.98)*15+.5))
    return final(f,i,tono=(.94,1.,1.07))
s13.dur=3.5
# --- 14. en tirantes por la calle: todos se giran
def s14(t,i):
    q=dos(t,24); n=int(t*12); E=Escena(); suelo(E); v=.92; f_=q*v; L=anda(f_,A=.27,br=20,codo=34,abre=20,ancho=.085); L.update(F4); gu=q>3.45; L.update(cab=(-6+1.5*math.cos(4*math.pi*f_),3*math.sin(2*math.pi*f_)+(8*sm((q-.9)/.2)*(1-sm((q-1.7)/.2)))*-1+(14*sm((q-2.1)/.2)*(1-sm((q-3.1)/.2))),3*math.sin(2*math.pi*f_)),boca='sonrisita' if q<.8 else 'sonrisa',cejas=(.5,.45),parp=(.38,.38) if not gu else (.38,.97),mira=(0,0),homI=(.15,L['homI'][1]),homD=(.15,L['homD'][1]),espalda=-3.); w=actor(E,L,R4,cinta=ROJO); vel=4*.27*v
    PG=((0,-.74,.35,0),(1,.76,-.10,1),(2,-.80,-1.55,2),(3,.80,1.75,3),(2,-.72,2.55,4)); PG=PG[:4]
    for j,x,z0,k in PG:
        z=z0-vel*q*1.0
        if z<-6 or z>1.7: continue
        s=1 if x<0 else -1; pas=sm((.45-z)/.9); g=sm((.9-z)/.5); mir=math.degrees(math.atan2(-x,-z)); ru0=s*38; rr=mix(ru0,(90 if s>0 else -90)-s*35*pas*0,g); o=dict(ojos=1.+.7*g,parp=.03,boca='abierta' if g>.5 else 'o',cejas=(.6+.9*g,-.2),cab=(-4,s*mix(0,26,pas),0),mira=(s*.5*pas,0),raiz=v3(0,.98,0)); 
        if j==0: o.update(manoD=v3(-.12,1.50,.22),codoD=v3(-.6,1.1,.2),punD='abierta') if g>.4 else None
        if j==1: o.update(manoI=v3(.20,1.28,.36),manoD=v3(.02,1.26,.38),codoI=v3(.6,1.,.1),codoD=v3(-.5,1.,.1),punI='abierta',punD='abierta')
        if j==2: o.update(manoI=v3(.36,1.66,.12),codoI=v3(.8,1.3,.1),punI='puno')
        gente(E,j,o,sitio=(x,0,z),rumbo=rr,capa=3)
    z=sm(t/4.3); bo=.014*math.cos(4*math.pi*t*v-.5); c=camx(v3(.10*math.sin(t*.8),.62-.05*z,3.25-.42*z)+v3(0,bo,0),(0,1.20+.04*z+bo,0),44,giro=-2+3*z); f=pinta(E,c,telon('b5',.5+.02*math.sin(t),.52,1.36-.20*z,2.5,.93),n,luz=(-.42,.85,.6),contra=(.9,.35,-.4),rimc='#ffd08a'); p=Papel(); c2=p.c
    B=((.45,1.75,'¡Qué máquina!',300,300,(-60,190),-4),(1.45,2.85,'¿Cuánto\\nllevas?',800,300,(60,180),4),(2.55,4.05,'¡Estás\\nenorme!',275,310,(-40,190),-5))
    for a,b,s,x,y,co,ro in B:
        if a<=t<b+.12: bocata(c2,s.replace('\\n','\n'),x,y+4*math.sin(t*5),84,co,esc=reb((t-a)/.15)*(1-ent((t-b)/.12)),rot=ro,n=n,sem=x)
    if t>3.45: X,Y,_=pantalla(c,(w['cab']@np.r_[-.045,.13,.12,1])[:3]); r=(t-3.45)/.45; destello(c2,X-26,Y-34,82*math.sin(math.pi*cl(r)),rot=60*r)
    return final(p.sobre(f),i,tono=(.96,1.,1.05))
s14.dur=4.3
# --- 15. el novato: ahora él es el ejemplo
NO=dict(ropa=dict(sup='camiseta',csup='#7f8b6a',manga=.52,inf='#4a4038',zap='#8a8078'),piel='clara',pelo='cepillo',cpelo='#6a3a1e',nombre='nov')
def s15(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E); te=(1-sm((q-1.05)/.25)); T1=lambda s:te*(math.sin(q*47+s)+.6*math.sin(q*71+s*2)); ay=sm((q-.98)/.25); su=sm((q-1.72)/.2)
    y=mix(1.385,1.94,sm((q-.95)/.45)); y=y+(-.0); so=q>=1.70; yb=y if not so else mix(1.94,1.30,sm((q-1.70)/.3))
    xN=-.28; gx=.012*T1(0); cn=q>=2.42
    L=dict(gordo=.95,mus=.10,defi=0.,cabeza=.98,raiz=v3(gx*.4,.955+.004*T1(2),0),manoI=v3(.28+gx,yb,.12),manoD=v3(-.28+gx,yb,.12),codoI=v3(.75,.9,.35),codoD=v3(-.75,.9,.35),giI=(0,-14,0),giD=(0,-14,0),boca='aprieta' if q<1.05 else ('sonrisa' if (q>1.4) else 'o'),cejas=(.3,.9) if q<1.05 else (1.,-.2),parp=.12,mira=(0,.4) if q<1.0 else (.7,.35),cab=(-6,0 if q<1.05 else 30,0),rojo=.6*te,pieI=v3(.18,.075,.02),pieD=v3(-.18,.075,.02),rodI=v3(.26-.12*abs(math.sin(q*21))*te,.5,.7),rodD=v3(-.26+.12*abs(math.sin(q*21+1))*te,.5,.7))
    if so: k=sm((q-1.95)/.25); L.update(manoI=v3(.28,mix(yb,.98,k),mix(.12,.20,k)),manoD=v3(-.28,mix(yb,.98,k),mix(.12,.20,k)),raiz=v3(0,.97,0),cab=(-8,30,0),boca='sonrisa')
    if q>2.62: k=reb((q-2.62)/.2); L.update(manoI=v3(.27,mix(.98,1.02,k),mix(.2,.13,k)),manoD=v3(-.36,mix(.98,1.66,k),mix(.2,.06,k)),codoI=v3(.8,1.15,-.1),codoD=v3(-.9,1.35,.05),flex=(0,1),cab=(-3,8,0),mira=(0,0),cejas=(1.,.3),raiz=v3(0,.975+.05*abs(math.sin((q-2.62)*11)),0))
    wn=actor(E,L,NO['ropa'],cinta=ROJO if cn else None,piel=NO['piel'],pelo=NO['pelo'],cpelo=NO['cpelo'],nombre='nov',sitio=(xN,0,0),rumbo=4,capa=3)
    cb,rb=en_punos(wn,.10)
    ent_=sal((q-.55)/.40); xP=mix(1.65,.42,ent_); M=dict(F4); f_=q*1.4; M.update(anda(f_,A=.2*(1-ent_),br=14)) if ent_<.98 else M.update(raiz=v3(0,.985,0)); M.update(cab=(3,-34,0),mira=(-.6,-.1),boca='sonrisita' if q<1.3 else 'sonrisa',cejas=(.6,.2),parp=.3,mundo=1)
    if q>.92 and not so: M.update(manoD=v3(xN+.30,cb[1]-.120,.24),codoD=v3(.10,1.1,.6),punD='senala',brI=(16,-12,0,60)) # con un dedo
    tb=(wn['cab']@np.r_[0,.193,.03,1])[:3]
    if so:
        k=sm((q-1.74)/.24); k3=sm((q-2.05)/.35); ow=v3(.42,1.80,.12); a_=v3(.30,1.30,.25)+(ow+v3(-.10,-.02,.0)-v3(.30,1.30,.25))*k; b_=v3(.62,1.25,.2)+(ow+v3(.10,-.02,.0)-v3(.62,1.25,.2))*k; ta,tc=tb+v3(-.12,-.05,.10),tb+v3(.13,-.05,.10); a_=a_+(ta-a_)*k3; b_=b_+(tc-b_)*k3; rt=sm((q-2.50)/.25); a_=a_+(v3(.12,1.32,.18)-a_)*rt; b_=b_+(v3(.70,1.0,.12)-b_)*rt; rh=sm((q-2.72)/.22); a_=a_+(v3(-.045,1.475,.13)-a_)*rh; M.update(manoD=a_,manoI=b_,codoD=v3(.05,1.0,.5),codoI=v3(.95,1.1,.3),punD='agarra' if rt<.5 else 'abierta',punI='agarra' if rt<.5 else 'puno')
    wp=actor(E,M,R4,cinta=ROJO if q<1.95 else None,sitio=(xP,0,-.04),rumbo=-16,capa=3)
    if 1.95<=q<2.42: mc=E.material('cintaS',luz=ROJO,medio='#9a2220',sombra='#4e0f14',hondo='#25060a',plumas=.5,tex=.1,clase=906); a1,b1=wp['munecaD']+v3(.0,.05,.03),wp['munecaI']+v3(0,.05,.03); me=(a1+b1)/2+v3(0,.0,.05); [E.cono(E.grupo(),mc,0,u,vv,.013,.013,0,capa=3) for u,vv in((a1,me),(me,b1))]
    if q<1.95: barra(E,cb,(),rot=rb)
    elif q<2.02: barra(E,(xN+gx,yb+.060,.15),())
    elif q<2.35: u=q-2.02; barra(E,(xN,max(.03,yb+.045-4.9*u*u*1.2),.15+.5*u),(),rot=RZ(0))
    im=math.exp(-max(0,t-2.42)*7)*(t>=2.42); z=sm((t-1.6)/.8); c=camx(v3(.05-.12*z,1.28+.12*z,3.72-.34*z)+tem(t,.010*im),(.02-.08*z,1.24+.15*z,0),41,giro=1.*im*ru(t*37)); f=pinta(E,c,telon('b8',.5,.50,1.14+.05*z,3.5,.84),n,luz=(-.45,.86,.5),contra=(.9,.3,-.4)); p=Papel(); c2=p.c
    if t<1.05: suda(c2,c,wn['cab'],t,2,.08,.5,18,.1)
    if 2.42<=t<2.85: X,Y,_=pantalla(c,tb); r=(t-2.42)/.43; chispas(c2,X,Y,130,430,16,6,u=r,w=16)
    letras(c2,'Ahora el ejemplo',540,1330,118,esc=reb((t-1.15)/.14),rot=-3) if t>1.15 else None; letras(c2,'soy yo.',540,1470,150,esc=reb((t-1.45)/.14),rot=-3,col='#ffcf4a') if t>1.45 else None
    return final(p.sobre(f),i)
s15.dur=3.6
# --- 16. el espejo: gracias por empezar
def s16(t,i):
    q=dos(t); n=int(t*15); TB=1.36; TC=2.74; ch=q>=TC; r=q-TC; sx,sz,mx_=.52,.70,.405; y0,y1,an=.16,2.05,.80
    P0=v3(.33,.98,.10); PB=v3(.17,1.33,.655)
    L=pista([(0,dict(cab=(4,0,0),boca='sonrisita',cejas=(.6,-.1),parp=.3,mira=(0,0),m=P0,raiz=v3(0,.98,0),espalda=0.)),(.62,dict(m=P0,cab=(4,0,0))),(1.06,dict(m=v3(.20,1.27,.40),cab=(0,0,0),cejas=(.8,-.1)),'ss'),(1.22,dict(m=v3(.20,1.27,.38))),(TB,dict(m=PB,espalda=6.),'ent'),(TB+.10,dict(m=PB)),(TB+.30,dict(m=PB+v3(0,0,-.015),boca='sonrisa')),(TC-.02,dict(m=PB+v3(0,0,-.015),espalda=5.)),(TC+.14,dict(m=PB,boca='sonrisa')),(3.52,dict(m=v3(.22,1.25,.42),espalda=2.,cab=(0,0,0),mira=(0,0),boca='sonrisa')),(3.80,dict(m=v3(.15,1.06,.24),cab=(22,0,0),mira=(0,-.9),boca='o',cejas=(1.3,-.4),espalda=6.),'sal'),(4.55,dict(cab=(20,0,0),m=v3(.15,1.06,.24))),(4.74,dict(cab=(-4,4,-5),mira=(0,.1),boca='sonrisa',cejas=(1.1,.1),parp=.45,m=v3(.31,1.00,.10),espalda=0.),'reb'),(6.2,dict(cab=(-4,4,-5)))])(q)
    m=L.pop('m'); hu=max(0,1-abs(q-4.16)/.42) if 3.74<q<4.58 else 0; vi_=hu*math.sin(q*70); L.update(manoI=m,codoI=v3(.72,1.05,.1),brD=(16,-6,0,36),punI='puno' if q<3.70 else 'abierta',tripa=(.006*vi_,.006*vi_,.008*vi_)); kn=reb((q-4.56)/.2) if q>4.56 else 0; L.update(manoD=v3(mix(-.33,-.13,kn),mix(1.0,1.60,kn),mix(.08,-.10,kn)+.02*math.sin(q*22)*(q>4.8)),codoD=v3(-.95,1.62,-.05),punD='abierta',giD=(-150,0,0)) if q>4.56 else None; A=dict(L); A.update(F4)
    B=dict(L); viejo=q<TC+.10
    if viejo: B.update(F1); B.update(boca='seria' if q<.70 else ('sonrisita' if q<TB else 'sonrisa'),cejas=(1.,-.8),parp=.22)
    else: B.update(F4)
    z=sm(t/1.9); z2=sm((t-TC-.3)/2.8); im=math.exp(-max(0,t-TB)*9)*(t>=TB)+1.7*math.exp(-max(0,t-TC)*7)*(t>=TC); c=camx(v3(-.62-.05*z2,1.58,2.92-.20*z-.06*z2)+tem(t,.004+.012*im),(.60-.09*z2,1.20+.03*z+.02*z2,-.1),38.5-1.*z2,giro=-1.5)
    E=Escena(); mats(E); rb=dict(R1) if viejo else dict(R4); actor(E,refleja(B),rb,sitio=(sx,0,-sz),rumbo=6,cinta=None if viejo else ROJO,parpadeo=(.40,2.1,3.3),t=q); mb=degr('#4c8482','#17343a',None,.42) if viejo else rayos(degr('#f0b04a','#7a3a1a',None,.42),n,360,820,360,80,op=.35,col='#5a2410',gr=1.3); im_=pinta(E,c,mb,n,luz=(.5,.75,.5),contra=(-.85,.3,-.4),centro=(sx,1,-sz)); im_=np.clip(im_*np.float32([1.02,.97,.90] if viejo else [.96,1.,1.03]),0,255).astype(np.uint8)
    X,Y,_=pantalla(c,(sx-.17,1.33+.045,0.))
    if TB<=t<TC: im_=onda(im_,X,Y,max(0,t-TB)+.02,am=9,la=80,v=620,ro=230)
    elif t>=TC-.01 and t-TC<1.7: im_=onda(im_,X,Y,max(0,t-TC)+.02,am=36*math.exp(-2.3*max(0,t-TC)),la=110,v=900,ro=460)
    k=mascara(c,[(mx_+s*an/2,y,0) for s,y in((-1,y0),(1,y0),(1,y1),(-1,y1))]).astype(np.float32)[...,None]/255; f=telon('b2',.42,.50,1.15,3.,.66 if viejo else .80); f=f*(1-k)+im_*k; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); br=np.clip(1-np.abs(((xx+yy*.55)/Q-760-60*z)/70),0,1)*.09+np.clip(1-np.abs(((xx+yy*.55)/Q-950-60*z)/26),0,1)*.09; f=np.clip(f+br[...,None]*k*np.float32([235,240,225]),0,255).astype(np.uint8)
    E=Escena(); marco(E,mx_,y0,y1,0,an,.06); wa=actor(E,A,R4,cinta=ROJO,sitio=(sx,0,sz),rumbo=174); f=pinta(E,c,f,n,luz=(-.55,.75,.35),contra=(.85,.35,.1),centro=(sx,1,sz)); p=Papel(); c2=p.c
    if TB<=t<TB+.30: u=(t-TB)/.30; chispas(c2,X,Y,60,250,14,8,u=u,w=13)
    if TC<=t<TC+.40: u=(t-TC)/.40; chispas(c2,X,Y,90,430,18,8,u=u,w=16)
    if t>TB+.16 and t<3.80: e=(1-ent((t-3.50)/.12)); letras(c2,'Gracias',540,1300,170,esc=reb((t-TB-.18)/.16)*e,rot=-3); letras(c2,'por empezar.',540,1450,146,esc=reb((t-TB-.50)/.16)*e,rot=-3,col='#ffcf4a')
    if 3.76<t<4.64: g=t-3.76; onom(c2,'GRRRRR…',540,1330,220,esc=reb(g/.12)*(1-ent((g-.76)/.1))*(1+.05*math.sin(t*60)),n=int(t*30),rot=-5,cols=('#f7ecd4','#e8542c'),sep=1.05)
    if t>4.74: letras(c2,'(con un poquito\nde hambre)',540,1340,120,esc=reb((t-4.74)/.15),rot=-3)
    f=p.sobre(f)
    if TC<=t<TC+.13: f=golpetazo(f,int((t-TC)*15+.5))
    elif TC+.13<=t<TC+.40: u=(t-TC-.13)/.27; f=np.clip(f.astype(np.float32)+(1-u)**2*150,0,255).astype(np.uint8)
    if t>5.75: f=latigo(f,30+560*ent((t-5.75)/.30,2),90)
    return final(f,i,tono=(1.03,.98,.94) if viejo else (.95,1.,1.05))
s16.dur=6.05
# --- 17. día 366: a la barra otra vez, y termina justo en el primer cuadro del vídeo
def s17(t,i):
    q=dos(t); n=int(t*15); B=2.50; D=1.5; E=Escena(); suelo(E); gi=sm((q-.16)/.30); sa=sal((q-.70)/.20,2); ag=math.sin(math.pi*cl((q-.46)/.26)) if q<.72 else 0; r=q-.90; ca=math.exp(-max(0,r)*4.5)*math.cos(max(0,r)*12)*(r>0)*(1-sm((q-1.30)/.15))
    y=mix(.985-.19*ag,1.60,sa)-.055*ca; L=dict(raiz=v3(0,y,-.02*sa),espalda=mix(14*ag,-4,sa),cab=(mix(-4-16*sm((q-.45)/.2),-6,sa),0,0),boca='sonrisa' if q<.34 else 'aprieta',cejas=(.25,.55),parp=.36,mira=(0,.1),homI=(sa,0),homD=(sa,0),flex=(.5*sa,.5*sa)); L.update(F4)
    if q<.70:
        for s,l in((1,'I'),(-1,'D')): L['br'+l]=(17+10*ag,-6-46*ag,8,30+10*ag); L['pie'+l]=v3(s*.155,.075,0); L['pi'+l]=(s*16.,0.)
    else:
        k=sm((q-.70)/.16)
        for s,l in((1,'I'),(-1,'D')): L['mano'+l]=v3(s*.44,mix(1.35,B-.075,k),mix(.25,0,k)); L['codo'+l]=v3(s*1.1,1.5,-.12); L['pie'+l]=v3(s*mix(.155,.055,k),max(.075,y-.80-.10*(1-k)),(-.24-.03*s)*k+.05*ca); L['rod'+l]=v3(s*.12,y-.4,.6); L['pi'+l]=(0.,48.*k); L['gi'+l]=(0,-28,0)
    w=actor(E,L,R4,cinta=ROJO,rumbo=180*gi); S=mats(E); M=E.nm; E.cono(E.grupo(),M['acero'],0,(-1.5,B,0),(1.5,B,0),.019,.019,0,capa=3); [E.caja(E.grupo(),M['hierro'],0,(s*.98,1.3,-.02),(.045,1.32,.045),.008,capa=3) for s in(1,-1)]
    for j,(x,z,ru_) in enumerate(((-.66,-1.55,16),(.70,-1.75,-18),(-.05,-2.6,0))):
        k=sm((q-.55)/.35); o=dict(ojos=1.,cejas=(.3*(1-k),-.3*k),boca='o' if q>.62 else 'sonrisa',mira=((.35 if x<0 else -.35)*(x!=0),.5*k),parp=.02,cab=(-16*k,0,4*math.sin(j)),brI=(12,20,0,40),brD=(12,20,0,40),punI='abierta',punD='abierta',raiz=v3(0,.98+.012*math.sin((q-D)*5+j),0)); gente(E,(0,1,2)[j],o,sitio=(x,0,z),rumbo=ru_,capa=1)
    z=sm((t-.42)/.62); im=math.exp(-max(0,t-.90)*8)*(t>=.90)*(1-sm((t-1.25)/.2)); c=camx(v3(.42*z,mix(1.22,1.42,z),mix(3.05,2.55,z))+tem(t,.014*im),v3(0,mix(1.30,2.07,z),0),mix(43,47,z),giro=-3*z); f=pinta(E,c,telon('b1',.46,.40,1.22,4,.86),n,luz=(-.45,.9,.5),contra=(.9,.35,-.35)); p=Papel(); c2=p.c
    if .90<=t<1.18: u=(t-.90)/.28; [chispas(c2,*pantalla(c,(s*.44,B,0))[:2],40,230,9,int(5+s),u=u,w=12) for s in(1,-1)]
    letras(c2,'DÍA 366',540,1340,200,esc=reb((t-.06)/.15)*(1-ent((t-1.34)/.12)),rot=-4); f=p.sobre(f)
    if t<.10: f=latigo(f,520*(1-t/.10)+3,90)
    if t>1.40: f=rayas(f,i,90,int(500*(t-1.40)),op=.8,largo=(300,900),gr=(3,12))
    return final(f,i)
s17.dur=1.5
