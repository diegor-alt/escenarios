# e4.py: volumen (arroz con pollo, peso muerto, choques de mano) y definición (hambre y correr)
from e3 import *
from e2 import _lg
def comida(E):
    S=mats(E); S('arroz',luz='#fbf4e2',medio='#e6d8bd',sombra='#a58f76',hondo='#5c4a3e',brillo='#ffffff',plumas=0,tex=.05,rim=.6,clase=860); S('pollo',luz='#d98a3a',medio='#b0622a',sombra='#6a3014',hondo='#34150a',brillo='#ffd08a',plumas=.5,tex=.16,texf=18,bri=.8,brt=.94,rim=.9,clase=861); S('loza',luz='#e9eef0',medio='#bccad0',sombra='#6d8088',hondo='#33424a',brillo='#ffffff',plumas=.2,tex=.03,bri=1.,brt=.93,rim=.9,clase=862); S('verde',luz='#5fae4a',medio='#3d8038',sombra='#1f4a26',hondo='#0e2614',brillo='#b8e88a',plumas=.4,tex=.14,texf=22,rim=.7,clase=863); S('tallo',luz='#a9cf7a',medio='#7da858',sombra='#456a34',hondo='#20341a',plumas=.2,tex=.06,rim=.6,clase=864); return S
def muslo(E,M4,z=1.,capa=3): h=E.hueso(M4); M=E.nm; g=E.grupo(); E.elip(g,M['pollo'],h,(0,0,0),(.034*z,.046*z,.032*z),0,capa=capa); E.cono(g,M['pollo'],h,(0,-.02*z,0),(0,-.078*z,0),.022*z,.0125*z,.02*z,capa=capa); g=E.grupo(); E.cono(g,M['blanco'],h,(0,-.07*z,0),(0,-.112*z,0),.0085*z,.0085*z,0,capa=capa); [E.elip(g,M['blanco'],h,(s*.008*z,-.118*z,0),(.0115*z,.011*z,.011*z),.004,capa=capa) for s in(1,-1)]
def plato(E,x,y,z,R_=.13,capa=3): M=E.nm; E.cono(E.grupo(),M['loza'],0,(x,y,z),(x,y+.018,z),R_*.62,R_,0,capa=capa) if False else None; g=E.grupo(); E.cil(g,M['loza'],0,(x,y+.008,z),R_,.008,.006,capa=capa); E.cil(g,M['loza'],0,(x,y+.004,z),R_*.62,.008,.004,.02,capa=capa)
def cuenco(E,x,y,z,ni=1.,R_=.20,sem=0,ex=0.): # cuenco enorme con montaña de arroz y pollo
    M=E.nm; g=E.grupo(); E.elip(g,M['loza'],0,(x,y+.145,z),(R_,.150,R_),0,capa=3); E.corte(g,M['loza'],0,(x,y+.130,z),RX(0),capa=3); E.cil(g,M['loza'],0,(x,y+.012,z),R_*.45,.012,.006,.02,capa=3); E.toro(E.grupo(),M['azul'],0,(x,y+.130,z),R_*.995,.007,180,rot=RX(90),capa=3)
    h=.24*ni; g=E.grupo(); m=M['arroz']; b=y+.125; E.elip(g,m,0,(x,b,z),(R_*.93,max(.02,h),R_*.93),0,capa=3); R=random.Random(9)
    for i in range(74):
        a=R.uniform(0,2*math.pi); u=math.sqrt(R.random()); ph=math.acos(1-u*u) if u<1 else 1.5; xx=R_*.93*math.sin(ph)*math.cos(a); zz=R_*.93*math.sin(ph)*math.sin(a); yy=h*math.cos(ph)
        if zz<-.06: continue
        E.elip(g,m,0,(x+xx,b+yy,z+zz),(.0065,.0065,.0145),.004,RY(R.uniform(0,180))@RX(R.uniform(-60,60)),mus=70+i,de=.7,capa=1)
    if ni>.35:
        for j,(a,u,r) in enumerate(((.35,.62,40),(2.3,.55,-55),(1.35,.80,15),(3.6,.4,80))): ph=u*1.35; muslo(E,T(x+R_*.95*math.sin(ph)*math.cos(a),b+h*math.cos(ph)+.022,z+R_*.95*math.sin(ph)*math.sin(a))@RY(r)@RZ(62)@RX(20),1.25)
def cuchara(E,M4,lleno=1): h=E.hueso(M4); M=E.nm; g=E.grupo(); E.cono(g,M['acero'],h,(0,-.10,0),(0,.075,0),.0065,.005,0,capa=3); E.elip(g,M['acero'],h,(0,.11,.004),(.030,.042,.010),.01,capa=3); [E.elip(E.grupo(),M['arroz'],h,(0,.11,.016),(.027,.037,.022),0,capa=3)] if lleno else None
_te={}
def pantallita(k): # vídeo de gym en el móvil
    if k not in _te:
        a=degr('#d8433a','#5e1016'); E=Escena(); mats(E); u=.5-.5*math.cos(k/6*2*math.pi); L=dict(F4,raiz=v3(0,.98,0),manoI=v3(.27,mix(1.0,1.46,u),mix(.30,.24,u)),manoD=v3(-.27,mix(1.0,1.46,u),mix(.30,.24,u)),codoI=v3(.5,1.0,-.4),codoD=v3(-.5,1.0,-.4),giI=(0,-20,0),giD=(0,-20,0),flex=(u,u),boca='aprieta',cejas=(0,1.)); w=actor(E,L,dict(R4,csup='#e9e3d3'),piel='oscura',pelo='cepillo',nombre='tv'); barra(E,(0,mix(1.04,1.50,u),mix(.335,.275,u)),(('amar',.20),)); f=dibuja(E,camara((0,1.3,3.0),(0,1.28,0),30,360,640),fondo=cv2.resize(a,(360,640)),ss=1,linea=.6); p=skia.Surface(f2:=np.dstack([f,np.full(f.shape[:2],255,np.uint8)]).copy(),skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType); c=p.getCanvas(); c.drawRect(skia.Rect.MakeWH(360,640),pin('#000000',50)); q=skia.Path(); q.addPoly([skia.Point(30,590),skia.Point(30,618),skia.Point(54,604)],True); c.drawPath(q,pin(CREMA)); c.drawRect(skia.Rect.MakeXYWH(70,600,260,8),pin(CREMA,120)); c.drawRect(skia.Rect.MakeXYWH(70,600,40+36*k,8),pin(ROJO)); del p; _te[k]=f2
    return _te[k]
def movil(E,M4,k): S=mats(E); h=E.hueso(M4); g=E.grupo(); E.caja(g,E.nm['negro'],h,(0,0,0),(.058,.108,.007),.012,capa=3); E.calco(g,h,(0,0,.007),(.052,.099,.01),E.textura(('tel',k),pantallita(k)),cara=.8)
def mesa(E,y=.80): mats(E); E.caja(E.grupo(),E.nm['madera'],0,(0,y-.035,.12),(1.6,.035,.40),.010,capa=3); E.caja(E.grupo(),E.nm['madera'],0,(0,y-.16,.44),(1.5,.09,.02),.006,capa=1)
# --- 10. volumen: comer sin parar viendo vídeos de gym
def s10(t,i):
    q=t if .9<t<3.9 else dos(t); n=int(t*15); E=Escena(); comida(E); g=sm((q-.7)/3.1); FF=mezF(dict(F2,mus=.62,defi=.35),dict(F3,gordo=.42),g); Y=.80; mesa(E,Y)
    ve=mix(0,1,sm((q-.75)/.5))*(1-sm((q-3.95)/.12)); fa=0
    fa=1.15*q+ (0 if q<.75 else 3.6*max(0,min(q,3.95)-.75)*1.0); pl=int(1+46*sm((q-.8)/3.1)**1.35) if q>.8 else 1; fin=q>4.0
    u=(fa%1); a=.5-.5*math.cos(2*math.pi*u); b=.5-.5*math.cos(2*math.pi*(fa+.5)); bo=v3(-.005,1.185,.13); cu=v3(-.10,Y+.30,.30); ni=1.-.42*((fa*.5)%1)
    if not fin:
        mD=cu+(bo+v3(-.085,-.055,.055)-cu)*a+v3(-.10*math.sin(math.pi*a),0,.02); mI=v3(.11,Y+.26,.32)+(v3(.100,1.125,.20)-v3(.11,Y+.26,.32))*b+v3(.10*math.sin(math.pi*b),0,.02)
        L=dict(FF,raiz=v3(0,.60,-.20),cab=(8+5*math.sin(fa*2*math.pi),(24 if (q%1.5)<.95 else 2)*(1),2*math.sin(fa*6.3)),mira=((.75,-.15) if (q%1.5)<.95 else (0,-.5)),boca='mastica' if a<.35 or int(q*14)%2 else 'abierta',cejas=(.7,.2),parp=.12,ojos=1.08,espalda=9.,manoD=mD,manoI=mI if q>.6 else v3(.26,Y+.06,.22),codoD=v3(-.8,.95,.1),codoI=v3(.8,.95,.1),punD='agarra',punI='agarra',giD=(-20,-24,0),giI=(-20,-24,0))
    else:
        r=q-4.0; bu=r>.26; L=dict(FF,raiz=v3(0,.60,-.20),cab=(-10*sm(r/.2)+(-9 if bu else 0),(7 if bu else 0),(-4 if bu else 0)),mira=(0,.2),boca='llena' if not bu else 'grita',cejas=(.6,-.3),parp=.75 if not bu else .55,manoD=v3(-.185,1.045,.215),manoI=v3(.175,1.005,.215),codoD=v3(-.85,.95,-.05),codoI=v3(.85,.95,-.05),punD='abierta',punI='abierta',giD=np.array(RZ(-108)@RY(180)),giI=np.array(RZ(104)@RY(180)),tripa=(0,0,.02*math.exp(-max(0,r-.26)*6)*math.sin((r-.26)*40)*bu),pecho=-6*sm(r/.2)); 
    for l,s in(('I',1),('D',-1)): L['pie'+l]=v3(s*.16,.08,.30)
    w=actor(E,L,dict(R3,logo=logo(),logon='c1',logop=(.0,.035,.050)),cinta=ROJO)
    if not fin: 
        cuchara(E,w['manoD']@T(-.0,.05,.035)@RZ(-75)@RX(-10),a<.93)
        if q>.6: muslo(E,w['manoI']@T(0,.05,.03)@RZ(98)@T(0,.075,0),1.35)
        if ve>.3:
            for (m1,fn_,sx) in((mD,lambda z:cu+(bo+v3(-.085,-.055,.055)-cu)*z+v3(-.10*math.sin(math.pi*z),0,.02),-1),(mI,lambda z:v3(.11,Y+.26,.32)+(v3(.100,1.125,.20)-v3(.11,Y+.26,.32))*z+v3(.10*math.sin(math.pi*z),0,.02),1)): p0=fn_(1. if (a if sx<0 else b)<.5 else 0.); estela(E,p0,m1,.055,['hpielc','hpielc','arroz'],7,int(q*60)+(sx>0),gr=(.009,.019),largo=(.3,.95),ini=.12)
    cuenco(E,0,Y,.30,ni if not fin else .12)
    np_=min(26,pl-1); [plato(E,-.40+.006*math.sin(k*2.3),Y+.0175*k,.12+.006*math.cos(k*1.7),.125) for k in range(np_)]
    movil(E,T(.34,Y+.115,.34)@RY(-33)@RX(-12),int(t*12)%6); S=E.material; E.cil(E.grupo(),S('vaso',luz='#bfe3e6',medio='#8fbcc4',sombra='#4d7680',hondo='#243c46',brillo='#ffffff',plumas=.1,tex=.03,bri=1.2,brt=.92,rim=1.,clase=831),0,(.40,Y+.09,.24),.045,.09,.008,capa=3)
    R=random.Random(int(t*30)); 
    if ve>.3: [E.elip(E.grupo(),E.nm['arroz'],0,(R.uniform(-.34,.34),R.uniform(Y+.25,1.62),R.uniform(.2,.5)),(.006,.006,.013),0,RY(R.uniform(0,180))@RX(R.uniform(0,90)),capa=1) for _ in range(16)]
    sh=.008*ve+(.022*math.exp(-max(0,t-4.26)*4) if t>4.26 else 0); z=sm(t/4.0); c=camx(v3(0,1.30,2.42-.28*z)+tem(t,sh),(0,1.215,0),42,giro=1.2*ve*math.sin(t*9)); no=.5-.5*math.cos(2*math.pi*(t-.8)*.9) if ve>0 else 0; no=no*ve
    f=pinta(E,c,telon('b3',.60,.36,1.42,4.,.84-.38*no,tinte=(1.+.22*no,1.,1.-.10*no)),n if ve<.3 else i//2,luz=(-.42,.9,.5),contra=(.9,.35,-.35),centro=(0,1.1,.1),radio=1.3)
    if ve>.3: f=rayas(f,i,0,int(26*ve),op=.5,largo=(200,600),gr=(2,7),zona=(0,760,1080,1300))
    p=Papel(); c2=p.c; letras(c2,'VOLUMEN',540,290,190,esc=reb((t-.10)/.14),rot=-4,col='#ffcf4a')
    if pl>1: letras(c2,'PLATO %d'%pl,540,1545,130,esc=1+.10*math.exp(-((fa*1.)%1)*5)*ve,rot=3)
    if t>4.26: r=t-4.26; onom(c2,'¡BUUURP!',560,1130,250,esc=reb(r/.12),n=int(t*30),rot=-7); [chispas(c2,540,760,200+60*k,420+60*k,10,9+k,u=cl(r/.35),a0=200,a1=340,w=12) for k in range(1)] if r<.35 else None
    f=p.sobre(f)
    if t<.12: f=latigo(f,460*(1-t/.12)+3,0)
    return final(f,i)
s10.dur=4.85
# --- 11. el peso muerto con los colegas y el choque de manos de verdad
PC=-70; GIB=np.array(RX(176)) # puños hacia abajo, con la barra dentro
def s11(t,i):
    q=dos(t) if not(.8<t<2.0 or 2.55<t<2.95) else t; n=int(t*15); E=Escena(); suelo(E); FF=dict(F3,rojo=.55*sm((q-.5)/1.0)*(1-sm((q-2.7)/.5)))
    te=sm((q-.6)/.3)*(1-sm((q-2.0)/.2)); T1=lambda s:te*(math.sin(q*61+s)+.6*math.sin(q*97+s*2))
    up=sm((q-1.08)/.86); up=up if q<1.94 else 1.; ca_=0 if q<2.56 else ent((q-2.56)/.26,2); al=q>=2.82; co=.30*sm((q-.62)/.42)*(1-.45*up)*(1-ca_)
    by=.225+.645*up; by=by-(by-.225)*ca_+(.07*math.exp(-(q-2.82)*7)*abs(math.sin((q-2.82)*17)) if al else 0)
    y=float(np.interp(up,np.linspace(0,1,9),(0.659, 0.676, 0.694, 0.717, 0.746, 0.785, 0.836, 0.9, 0.975))); inc=mix(56,0,up); y-=(.30*(1-.45*up)-co)*.285 if q<2.5 else 0; bz=mix(.185,.212,up)+.075*math.sin(math.pi*up)
    if q<2.56 or q<2.62: # tirando
        L=dict(FF,raiz=v3(.004*T1(1),y,mix(-.25,0,up)),incl=inc,espalda=mix(6,-5,up),pecho=mix(0,-5,up),cab=(mix(PC,-6,up),0,1.5*T1(3)),manoI=v3(.27+.002*T1(5),by+co*.264+.062,bz+.030),manoD=v3(-.27,by+co*.264+.062,bz+.030),codoI=v3(.6,.7,-.4),codoD=v3(-.6,.7,-.4),boca='aprieta' if q<1.5 or q>1.98 else 'grita',cejas=(-.2,1.3),parp=.10 if q>.4 else .4,mira=(0,.1),flex=(.4,.4),homI=(.7*(1-up)+.2,.3-.9*up),homD=(.7*(1-up)+.2,.3-.9*up),giI=GIB,giD=GIB,punI='agarra',punD='agarra')
    else:
        r=q-2.62; k=reb((r-.42)/.28); L=dict(FF,raiz=v3(0,.975,0),cab=(mix(-6,-3,sm(r/.3)),mix(0,-20,k),0),boca='aprieta' if r<.30 else 'sonrisa',cejas=(.2,.4) if r>.3 else (-.2,1.),parp=.28,mira=(-.4*k,.1),manoD=v3(mix(-.40,-.40,k),mix(.95,1.76,k),mix(.10,.24,k)),codoD=v3(-.95,1.2,.0),punD='abierta',brI=(18,-10,0,46),flex=(.3,.3),giD=(0,-12,0))
    for l,s in(('I',1),('D',-1)): L['pie'+l]=v3(s*.18,.075,.0); L['pi'+l]=(s*16,0); L['rod'+l]=v3(s*.55,.5,.8)
    w=actor(E,L,dict(R3,logo=logo(),logon='c1',logop=(.0,.035,.050)),cinta=ROJO); barra(E,(0,by+co*.33,bz),(('rojo',.225),('rojo',.225),('rojo',.225),('azul',.215)),comba=co)
    # colegas: animan y luego vienen a chocar
    r=q-2.95; k=sm(r/.42); gr=.5+.5*math.sin(q*16)
    G=((0,-.86,-.95,26,-.60,.10,58),(1,.84,-1.05,-26,.66,-.12,-50),(2,-.30,-1.75,6,-.80,-.60,40))
    for j,(g,x0,z0,r0,x1,z1,r1) in enumerate(G):
        x,z,ru_=mix(x0,x1,k),mix(z0,z1,k),mix(r0,r1,k); o=dict(boca='grita' if (q<2.6 and int(q*8+j)%3) else ('sonrisa' if q>2.3 else 'abierta'),cejas=(1.,.3),parp=.05,mira=(.2,-.2),cab=(-4,0,5*math.sin(q*12+j*2)),raiz=v3(0,.98+.05*abs(math.sin(q*9+j))*(q<2.6)+.03*abs(math.sin(r*14))*(0<r<.45),0))
        if r<0.12: o.update(manoI=v3(.34,1.72+.10*gr,.10),manoD=v3(-.34,1.72+.10*(1-gr),.10),codoI=v3(.8,1.4,.1),codoD=v3(-.8,1.4,.1),punI='puno',punD='puno')
        else: # la mano que choca
            tg=v3(-.415,1.90,.27) if j==0 else (v3(-.40,1.86,.14) if j==2 else v3(.30,1.52,.16)); l='I' if j!=1 else 'D'; k2=sm((r-.10)/.30); o.update(mundo=1); o['mano'+l]=v3(x+(.25 if j!=1 else -.25),1.35,z+.25)*(1-k2)+(tg+v3(-.05 if j!=1 else .03,-.06,0))*k2; o['codo'+l]=v3(x,1.0,z+.6); o['pun'+l]='abierta'; o['br'+('D' if l=='I' else 'I')]=(14,-10,0,40); 
        gente(E,g,o,sitio=(x,0,z),rumbo=ru_,capa=3 if r>0 else 1)
    im=(math.exp(-max(0,t-1.96)*8) if t>=1.96 else 0)+1.6*(math.exp(-max(0,t-2.82)*7) if t>=2.82 else 0)+.9*(math.exp(-max(0,t-3.40)*9) if t>=3.40 else 0); z=sm(t/2.0); y2=sm((t-2.9)/.5); c=camx(v3(.62-.62*y2,mix(.55,.50,z)+.86*y2,mix(3.45,3.30,z)+.12*y2)+tem(t,.004*te+.024*im),v3(-.10*y2,mix(1.10,1.27,z)+.10*y2,0)+tem(t,.02*im,4),44-3*y2,giro=-4*(1-y2)+1.4*im*ru(t*37)); f=pinta(E,c,telon('b6',.5,.60-.05*z,1.10,3.5,.78),n if te<.3 else i//2,luz=(-.45,.88,.5),contra=(.9,.3,-.4))
    if 1.96<=t<2.09: f=golpetazo(f,int((t-1.96)*15+.5))
    elif 1.96<t<2.5: f=rayos(f,n,540,900,560,90,op=.85)
    elif .75<t<1.96: f=rayos(f,i//2,540,950,mix(800,620,te),40,op=.55)
    p=Papel(); c2=p.c; suda(c2,c,w['cab'],t,5,.055 if te>.3 else .2,.5,20,.5) if t<2.6 else None
    letras(c2,'DÍA 180',540,275,190,esc=reb((t-.05)/.13)*(1-ent((t-.72)/.12)),rot=-4) if t<.85 else None
    if .85<t<1.94: bocata(c2,'¡VAMOS!',285,300,80,(-90,190),esc=reb((t-.85)/.14),rot=-5,n=i//2,f='knewave',pinchos=1)
    if 1.05<t<1.94: bocata(c2,'¡TIRA!',800,330,76,(90,190),esc=reb((t-1.05)/.14),rot=6,n=i//2,f='knewave',pinchos=1)
    if 2.0<t<2.72: letras(c2,'¡180 KG!',540,275,200,esc=reb((t-2.0)/.13)*(1-ent((t-2.62)/.10)),rot=-5)
    if 2.82<=t<3.2: u=(t-2.82)/.38; [chispas(c2,*pantalla(c,(s*.95,.03,.2))[:2],60,330,10,int(7+s),u=u,a0=185,a1=355,w=15) for s in(1,-1)]; onom(c2,'¡BOOOM!',540,1330,290,esc=reb((t-2.85)/.1)*(1-ent((t-3.1)/.1)),n=n,rot=-5)
    if t>=3.38: r=t-3.38; X,Y,_=pantalla(c,(-.42,1.95,.28)); estrella(c2,X,Y,250*reb(r/.12+.2)*(1-ent((r-.30)/.12)),n,puntas=13) if r<.42 else None; onom(c2,'¡CHOCA!',600,280,220,esc=reb((r-.02)/.12),n=n,rot=-7)
    return final(p.sobre(f),i)
s11.dur=4.35
