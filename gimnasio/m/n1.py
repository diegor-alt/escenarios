# n1.py: «Algo estable», primera mitad
from reparto import *; from reparto import _co
def sent(x,z=-.12,**k): d=dict(raiz=v3(0,.62,-.06),pieI=v3(.15,.08,.30),pieD=v3(-.15,.08,.30),mundo=1,manoI=v3(x+.125,.872,z+.30),manoD=v3(x-.125,.872,z+.30),codoI=v3(x+.42,.90,z-.15),codoD=v3(x-.42,.90,z-.15),punI='abierta',punD='abierta',boca='seria',parp=.22); d.update(k); return d
def vaso(E,x,z,y=.80,c='#8c2430'): mats(E); g=E.grupo(); E.cil(g,pasta(E,'vino'+c,c,bri=.9,brt=.93),0,(x,y+.045,z),.030,.045,.004,capa=3); E.toro(E.grupo(),pasta(E,'vidrio2','#d9ecea',bri=1.,brt=.92),0,(x,y+.105,z),.031,.0035,180,rot=RX(90),capa=3)
def tenedor(E,M4,bocado=1): h=E.hueso(M4); mats(E); m=E.nm['acero']; E.cono(E.grupo(),m,h,(0,-.06,0),(0,.10,0),.0055,.004,0,capa=3); g=E.grupo(); [E.cono(g,m,h,(s*.010,.10,0),(s*.010,.150,0),.0032,.0022,.0,capa=3) for s in(-1,0,1)]; E.cono(g,m,h,(-.011,.10,0),(.011,.10,0),.004,.004,0,capa=3); E.elip(E.grupo(),pasta(E,'bocado','#b5672c'),h,(0,.150,0),(.026,.020,.020),.004,capa=3) if bocado else None
def corbata(E,w,c='#b8322c'): mc=pasta(E,'corb'+c,c); P=w['pec']; h=E.hueso(P); E.caja(E.grupo(),mc,h,(0,.165,.130),(.019,.016,.010),.004,.004,capa=3); [E.cono(E.grupo(),mc,h,(0,.150-.062*k_,.140+.010*math.sin(math.pi*(k_+.3)/4)),(0,.150-.062*(k_+1),.140+.010*math.sin(math.pi*(k_+1.3)/4)),.013+.004*k_,.017+.004*k_,.0,ez=.45,capa=3) for k_ in range(5)]
RISA=lambda q,k:dict(boca='sonrisa' if int(q*9+k)%3==0 else 'grita',cejas=(.9,-.3),parp=.86,ojos=.9)
# --- 1. la cena
def e01(t,i):
    q=dos(t); n=int(t*15); E=Escena(); comida(E); mesa(E,.80); X=(-.58,-.17,.24,.64); A1,A2,A3=1.62,2.52,4.0; ri=q>=A2 and q<A3; r=q-A2
    for x in X: plato(E,x,.80,.28,.115)
    [muslo(E,T(x,.855,.29)@RZ(80+30*j)@RY(40*j),1.0) for j,x in enumerate(X)]; vaso(E,-.38,.12); vaso(E,.44,.10); vaso(E,.05,.36,c='#c98a2a')
    up=sm((q-.05)/.30)*(1-sm((q-A2-.7)/.6)); br=sm((q-.05)/.30)*(1-sm((q-A1-.35)/.30)); ha=int(q*8)%2 and .2<q<1.35
    tj=lambda k:.5+.5*math.sin(r*(15+k)+k)
    # el padre
    P=sent(X[0],cab=(4,24,0),mira=(.6,.1)); 
    if q<A1: P.update(boca='mastica' if int(q*7)%2 else 'seria',cejas=(.2,0))
    elif q<A2: P.update(boca='o',cejas=(1.,-.1),ojos=1.2,parp=.02,manoI=v3(X[0]+.10,1.09,.22),punI='puno',codoI=v3(X[0]+.5,.8,.2))
    elif ri: P.update(RISA(q,0),cab=(-16-8*tj(0),10,6*math.sin(r*9)),espalda=-6-4*tj(0),manoD=v3(X[0]-.16,.88+.14*tj(1),.24),punD='puno')
    else: u=sm((q-A3)/.22); P.update(boca='abierta' if int(q*8)%2 and q<A3+1.1 else 'seria',cejas=(-.1,.5),cab=(2,30,-3),parp=.2,manoD=v3(X[0]-.19,1.20+.03*math.sin(q*13),.20),punD='senala',codoD=v3(X[0]-.42,.86,.05))
    w=padre(E,P,sitio=(X[0],0,-.12))
    if A1<=q<A2 or q<A1: tenedor(E,w['manoI']@T(0,.05,.03)@RZ(-60)) if q>=A1 else None
    # él
    L=sent(X[1],raiz=v3(0,mix(.62,.86,up),-.06),cab=(-6*up,6,0),boca='grita' if ha else 'sonrisa',cejas=(.9,-.1),parp=.10,mira=(.1,.1)); L.update(manoD=v3(X[1]-.14,mix(.872+.10*up,1.62,br),.18),punD='puno' if br>.5 else 'abierta',codoD=v3(X[1]-.5,1.2-.2*(1-br),.1-.2*(1-br)))
    if q>=A1: L.update(boca='sonrisita' if q<A2 else ('o' if r<.5 else 'triste'),cejas=(.9,-.3-.6*sm(r/.8)),mira=(.7*math.sin((q-A1)*5),0) if q<A2 else (0,-.5*sm(r/.8)),cab=(mix(-6,16,sm((r-.3)/.8)),14*math.sin((q-A1)*5)*(q<A2),0),espalda=8*sm((r-.4)/.8))
    leo(E,L,sitio=(X[1],0,-.12),parpadeo=(.9,),t=q)
    # ella: no se ríe, lo mira a él
    S=sent(X[2],cab=(2,-26,4),mira=(-.6,.1),boca='sonrisa' if q<A1 else ('sonrisita' if q<A2 else 'seria'),cejas=(.6,-.2) if q<A2 else (.4,-.6),parp=.16); sara(E,S,sitio=(X[2],0,-.12),parpadeo=(1.2,3.3),t=q)
    # el primo
    G=sent(X[3],cab=(4,-26,0),mira=(-.6,.05))
    if q<A1: G.update(boca='mastica' if int(q*6)%2 else 'llena')
    elif q<A2: G.update(boca='o',cejas=(1.,-.1),ojos=1.2,parp=.02)
    elif ri: G.update(RISA(q,1),cab=(-10+20*tj(2),-14,-6*math.sin(r*8)),espalda=8*tj(2),manoD=v3(X[3]-.10,.88+.12*tj(3),.20),punD='puno',manoI=v3(X[3]+.04,1.02,.12))
    else: G.update(boca='sonrisa',parp=.5,cab=(8,-22,0))
    primo(E,G,sitio=(X[3],0,-.12))
    if q<A1: c=camx(v3(.02,1.44,2.75-.10*t)+tem(t,.003),(.02,1.24,0),40)
    elif q<A3: v=t-A1; c=camx(v3(.02,1.46,3.30-.12*v)+tem(t,.003+.012*(ri)),(.02,1.16,0),40)
    else: v=t-A3; c=camx(v3(-.30,1.36,2.35-.12*v)+tem(t,.003),(-.38,1.22,0),40)
    f=pinta(E,c,telonh('n_com',c,HZ['n_com'],1.12,3.,.86,tinte=(.94,.98,1.08),cx=.5),n,luz=(-.35,.95,.5),contra=(.9,.35,-.35),centro=(0,1.1,.1),radio=1.4)
    if A1<=t<A1+.12 or A3<=t<A3+.12: f=latigo(f,360*(1-((t-A1) if t<A3 else (t-A3))/.12)+3,0)
    p=Papel(); c2=p.c; dice(c2,'¡Voy a montar\nuna empresa!',560,300,104,(-40,210),t,.06,A1-.05,n); 
    if A1+.25<t<A2: letras(c2,'…',392,268,290,esc=reb((t-A1-.25)/.15)*(1-ent((t-A2+.08)/.08)))
    for k,(x,y,s,a) in enumerate(((250,385,155,-10),(805,360,165,8),(530,225,145,-3))): onom(c2,'¡JA, JA!' if k<2 else '¡JA!',x+8*math.sin(t*19+k),y+8*math.cos(t*17+k),s,esc=reb((t-A2-.10*k)/.13)*(1-ent((t-A3+.12)/.1)),n=n,rot=a) if t>A2+.10*k and t<A3 else None
    rotulo(c2,'Todos se rieron.',540,1480,128,t,A2+.35,A3-.1); dice(c2,'Búscate algo\nestable.',640,310,112,(-190,170),t,A3+.10,9,n)
    f=p.sobre(f); return final(sale(entra(f,t),t,e01.dur) if t>.2 else f,i)
e01.dur=5.5
# --- 2. menos ella: la mano debajo de la mesa
def manos(E,q,a,ro1=None,ro2=None,y=.62,ab=0.): # las dos manos; a: 0 separadas, 1 cogidas
    L=dict(raiz=v3(0,.56,-.30),pieI=v3(.15,.08,.35),pieD=v3(-.15,.08,.35),mundo=1,manoI=v3(-.055,y+.035+.003*math.sin(q*2),.07),codoI=v3(-.32,.85,-.35),punI='puno' if a<1 or ab<.5 else 'abierta',manoD=v3(-.75,.7,.0),punD='puno'); leo(E,L,ro1,sitio=(-.33,0,0))
    S=dict(raiz=v3(0,.56,-.30),pieI=v3(.13,.08,.35),pieD=v3(-.13,.08,.35),mundo=1,manoD=v3(mix(.28,.005,a),y+.085+.06*math.sin(a*math.pi)+.003*math.sin(q*2),mix(.0,.085,a)),codoD=v3(.45,.95,-.30),punD='abierta',manoI=v3(.8,.7,0),punI='puno',giD=(0,14*a,-22*a)); sara(E,S,ro2,sitio=(.35,0,0))
def e02(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); a=sm((q-.35)/.45); manos(E,q,a,ab=1. if q>1.25 else 0.)
    z=sm(t/2.2); c=camx(v3(.0,1.02,1.18-.12*z)+tem(t,.002),(-.0,.60,.02),40); f=pinta(E,c,degr('#3a2a30','#120c12'),n,luz=(-.35,.9,.5),contra=(.9,.35,-.35),centro=(0,.6,0),radio=1.2); x,y,_=pantalla(c,(-.01,.68,.11)); f=foco(f,x,y,460,.10*a)
    p=Papel(); c2=p.c; rotulo(c2,'Todos',540,270,130,t,.0,9) ; rotulo(c2,'menos ella.',540,425,160,t,.55,9,col='#ffcf4a'); amores(c2,t,.95,x,y-60,4,3,260,30)
    f=p.sobre(f); return final(sale(entra(f,t),t,e02.dur),i,tono=(.88,.86,.88))
e02.dur=2.3
# --- 3. los consejos
def sello(E,M4): h=E.hueso(M4); mats(E); E.cil(E.grupo(),E.nm['madera'],h,(0,.075,0),.020,.045,.008,capa=3); E.elip(E.grupo(),E.nm['madera'],h,(0,.135,0),(.034,.030,.034),0,capa=3); E.caja(E.grupo(),pasta(E,'goma','#7a1f1c'),h,(0,.016,0),(.085,.016,.045),.004,capa=3)
def papelbanco(d):
    def f(c):
        c.drawRect(skia.Rect.MakeWH(384,512),pin('#f4ecda')); a=fuente('londrina',62); [c.drawString(s,192-a.measureText(s)/2,y,a,pin('#2a5a68')) for s,y in(('PRÉSTAMO',86),)]; [c.drawLine(44,130+38*k,(340,300,322,250,336)[k%5],130+38*k,pin('#8a8a92',255,6)) for k in range(8)]
        if d: c.save(); c.translate(192,300); c.rotate(-17); b=fuente('londrina',92); w=b.measureText('DENEGADO'); c.drawRect(skia.Rect.MakeXYWH(-w/2-16,-78,w+32,104),pin('#c8261e',255,10)); c.drawString('DENEGADO',-w/2,4,b,pin('#c8261e')); c.restore()
    return f
def e03(t,i):
    q=dos(t); n=int(t*15); T1,T2=1.05,2.10; E=Escena(); ha=int(q*8)%2
    if t<T1:
        L=sent(0.,cab=(6,-8+4*math.sin(q*5),6),boca='abierta' if ha and q<.85 else 'sonrisita',cejas=(.9,-.5),parp=.22,mira=(.1,.1),manoD=v3(-.13,1.12,.22),punD='puno',codoD=v3(-.5,.8,.1),manoI=v3(.16,1.10+.02*math.sin(q*12),.30),codoI=v3(.5,.8,.1)); w=madre(E,L,sitio=(0,0,-.12)); mesa(E,.80); h=E.hueso(w['manoD']@T(0,.05,.035)); E.cil(E.grupo(),E.nm['blanco'],T(0,0,0) if False else 0,tuple((w['manoD']@np.r_[0,.06,.055,1])[:3]),.036,.040,.006,capa=3)
        c=camx(v3(.05,1.42,1.72-.10*t)+tem(t,.003),(0,1.33,0),40); f=pinta(E,c,telonh('n_com',c,HZ['n_com'],1.35,4.,.82,cx=.42),n,luz=(-.45,.9,.5),contra=(.9,.35,-.35)); p=Papel(); c2=p.c; dice(c2,'¿Y unas\noposiciones?',560,300,116,(-20,190),t,.06,9,n); f=entra(p.sobre(f),t)
    elif t<T2:
        r=q-T1; comida(E); L=sent(0.,cab=(2,10+4*math.sin(q*6),-4),boca='llena' if not ha else 'abierta',cejas=(.3,.2),parp=.42,mira=(-.2,.0),manoI=v3(.12,1.16-.03*ha,.24),punI='agarra',codoI=v3(.55,.8,.1),giI=(0,0,0)); w=primo(E,L,sitio=(0,0,-.12)); muslo(E,w['manoI']@T(0,.05,.03)@RZ(80)@T(0,.075,0),1.25); mesa(E,.80); plato(E,-.12,.80,.26,.12)
        c=camx(v3(-.06,1.42,1.72-.10*r)+tem(t,.003),(0,1.33,0),40); f=pinta(E,c,telonh('n_com',c,HZ['n_com'],1.35,4.,.82,tinte=(1.06,1.,.92),cx=.60),n,luz=(-.45,.9,.5),contra=(.9,.35,-.35)); p=Papel(); c2=p.c; dice(c2,'De eso\nno se vive.',540,300,122,(20,190),r,.05,9,n); f=entra(p.sobre(f),r)
    else:
        r=q-T2; rr=t-T2; g=rr>=.42; y=mix(.46,.0,ent(cl((r-.22)/.20),3)) if r<.62 else mix(0,.40,sm((r-.62)/.25)); mats(E); E.caja(E.grupo(),E.nm['madera'],0,(0,-.03,0),(1.4,.03,1.),.01,capa=3); hp=E.hueso(T(0,.004,.02)@RY(6)@RX(-90)); gg=E.grupo(); E.caja(gg,E.nm['blanco'],hp,(0,-.03,0),(.195,.260,.003),.002,capa=3); E.calco(gg,hp,(0,-.03,.003),(.190,.2535,.01),E.textura('banco%d'%g,papelito('banco%d'%g,papelbanco(g))),cara=.6)
        y*=.55; Ms=T(.02,.01+y,.02)@RY(6+17); sello(E,Ms); mn=Ms@T(0,.150,0); B=dict(raiz=v3(0,.02,-.42),espalda=22,pieI=v3(.13,-.9,-.5),pieD=v3(-.13,-.9,-.5),mundo=1,manoD=(mn@np.r_[0,.045,-.055,1])[:3],codoD=v3(-.55,.55,-.25),punD='agarra',manoI=v3(.30,.03,-.06),codoI=v3(.6,.4,-.3),punI='abierta',boca='seria',cejas=(-.1,.5),parp=.45,cab=(16,0,0),mira=(0,-.6)); wb=actor(E,{**dict(gordo=.1,mus=.2,defi=0.),**B},dict(sup='camiseta',csup='#e9e2d2',larga='#e9e2d2',manga=None,inf=None,pantalon='#2b3140'),piel='clara',pelo='cepillo',cpelo='#5b5650',nombre='ban'); corbata(E,wb); gafas(E,wb['cab'])
        sh=.02*math.exp(-abs(rr-.42)*14)*(rr>.42); c=camx(v3(.0,1.10-.08*sm(rr/1.4),1.22)+tem(t,.002+sh),(0,.235,-.12),41); f=pinta(E,c,degr('#4a3a34','#1a1212'),n,luz=(-.55,.9,.35),contra=(.9,.35,-.35),centro=(0,0,0),radio=.8); p=Papel(); c2=p.c; onom(c2,'¡PUM!',800,1010,230,esc=reb((rr-.42)/.12)*(1-ent((rr-1.0)/.12)),n=n,rot=10) if rr>.42 else None; rotulo(c2,'Y el banco…',540,1735,130,rr,-.05,9)
        f=impacto(f) if .42<=rr<.50 else f; f=entra(p.sobre(f),rr)
    return final(sale(f,t,e03.dur),i)
e03.dur=3.75

# --- utilidades de esta parte
def nube(c2,x,y,r,op=1.,col='#cfc6b8',sem=0): # nubecilla de humo con filo
    R=random.Random(sem); P=[(x+math.cos(a)*r*.62,y+math.sin(a)*r*.50,r*R.uniform(.42,.62)) for a in np.linspace(0,2*math.pi,8)[:-1]]; [c2.drawCircle(a,b,s+max(4,r*.07),pin(TINTA,255*op)) for a,b,s in P]; [c2.drawCircle(a,b,s,pin(col,255*op)) for a,b,s in P]; c2.drawCircle(x,y,r*.62,pin(col,255*op))
def humo(c2,t,t0,x,y,n=5,sem=0,alto=420,tam=70,col='#cfc6b8'):
    R=random.Random(sem)
    for j in range(n):
        a,b,g=t0+j*.11,R.uniform(-1,1),R.uniform(.7,1.3); u=(t-a)/1.1
        if 0<u<1: nube(c2,x+b*(60+120*u),y-alto*sal(u,2),tam*g*(.5+.8*u),1-ent((u-.6)/.4),col,sem+j)
def penumbra(f,c,P,k=1.,r=900,am=(.42,.27,.20),lu=(.60,.98,1.20)): # la escena a oscuras con una luz cálida en P; k: fuerza de la luz
    g=np.zeros((H,W,1),np.float32)
    if P is not None and k>0: x,y,_=pantalla(c,P); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.sqrt((xx/Q-x)**2+(yy/Q-y)**2)/r; g=(np.exp(-(d*1.25)**2)*k)[...,None]
    return np.clip(f.astype(np.float32)*(np.float32(am)*(1-g)+np.float32(lu)*g),0,255).astype(np.uint8)
def ojosn(c2,x,y,e,mx=0.,my=0.,cie=0.): # un par de ojos en la oscuridad
    for s in(1,-1): c2.save(); c2.translate(x+s*36*e,y); c2.scale(1,max(.06,1-cie)); c2.drawOval(skia.Rect.MakeXYWH(-23*e,-19*e,46*e,38*e),pin('#fbf6e8')); c2.drawCircle(mx*9*e,-my*8*e,8.5*e,pin('#120d10')); c2.restore()
PIELES['tizne']=dict(luz='#4a4444',medio='#352f31',sombra='#1e1a1c',hondo='#0d0a0b',brillo='#7a7270')
# --- 4. las noches
def pantpedidos(num):
    def f(c): c.drawRect(skia.Rect.MakeWH(512,300),pin('#0f2f36')); a=fuente('londrina',74); b=fuente('londrina',170); c.drawString('PEDIDOS',256-a.measureText('PEDIDOS')/2,92,a,pin('#9fd4cf')); c.drawString(num,256-b.measureText(num)/2,246,b,pin('#ffcf4a'))
    return f
def e04(t,i):
    q=dos(t); n=int(t*15); T1,T2=2.35,3.95; E=Escena(); p=Papel(); c2=p.c
    if t<T1:
        B=1.55; bum=q>=B; on=(1.02<q<B) or (.55<q<.62) or (.80<q<.87); lp=v3(.02,.80,.30); mesa(E,.80); kk=.003*math.sin(q*60)
        L=sent(-.02,z=-.10,espalda=14 if not bum else -4,cab=(10,-4,5) if not bum else (-8,0,0),mira=(.05,-.45) if q<1.02 else (0,-.1),boca='aprieta' if q<1.02 else ('sonrisa' if not bum else 'o'),cejas=(-.3,.55) if q<1.02 else (1.,-.2),parp=.30 if q<1.02 else .05,ojos=1. if not bum else 1.25,manoD=v3(-.13+kk,.99,.30),codoD=v3(-.50,.98,.05),punD='agarra',manoI=v3(.15,.90,.28),codoI=v3(.5,.95,0),punI='abierta',giI=(20,0,0))
        if bum: L.update(manoD=v3(-.24,1.18,.16),manoI=v3(.24,1.18,.16),punD='abierta',punI='abierta')
        w=leo(E,L,sitio=(-.02,0,-.10),**(dict(piel='tizne',pelo='rizos',cpelo='#15100f') if bum else {}))
        if not bum: h=E.hueso(w['manoD']@T(0,.05,.03)@RZ(-76)@RX(18)); E.cono(E.grupo(),pasta(E,'mango','#cf4a32'),h,(0,-.05,0),(0,.05,0),.013,.011,0,capa=3); E.cono(E.grupo(),E.nm['acero'],h,(0,.05,0),(0,.135,0),.0045,.0025,0,capa=3)
        LP=lampara(E,T(*lp),1. if on else 0.,1.0); cajac(E,T(-.46,.80,.16)@RY(16),(.11,.08,.10)); E.cil(E.grupo(),E.nm['blanco'],0,(.42,.845,.24),.038,.045,.006,capa=3)
        r=t-B; sh=.03*math.exp(-max(0,r)*7)*(r>0); c=camx(v3(.0,1.32,1.95-.12*t*.4)+tem(t,.002+sh),(0,1.10,0),40); f=pinta(E,c,telonh('n_cua',c,HZ['n_cua'],1.16,3.,.75,cx=.5),n,luz=(-.5,.8,.5),contra=(.9,.35,-.35),centro=(0,1.1,.1),radio=1.2); f=penumbra(f,c,LP,1. if on else .55,760 if on else 980,lu=(.62,.98,1.18) if on else (.95,.86,.80)); f=halo(f,c,LP,330,.55) if on else f
        x,y,_=pantalla(c,LP); [chispas(c2,x-70,y-30,24,60+50*random.Random(int(t*15)).random(),7,int(t*15),'#ffe08a',7,u=.3) for _ in(0,) if .15<q<1.02 and int(q*15)%3!=1]
        if r>-.02: estrella(c2,x,y,560*reb((r+.02)/.10)*(1-ent((r-.12)/.10)),n) if r<.24 else None; humo(c2,t,B+.03,x,y-60,9,4,620,175,'#8d857e'); onom(c2,'¡PUF!',540,1370,260,esc=reb((r-.04)/.13)*(1-ent((r-.68)/.1)),n=n,rot=-7)
        rotulo(c2,'DÍA 1',540,245,180,t,-.05,9,col='#ffcf4a'); f=impacto(f) if 0<=r<.07 else f; f=p.sobre(f); f=entra(f,t)
    elif t<T2:
        r=q-T1; mesa(E,.80); L=dict(raiz=v3(0,.62,0),pieI=v3(.15,.08,.3),pieD=v3(-.15,.08,.3),mundo=1,espalda=10+3*sm(r/1.2),cab=(8+16*sm((r-.5)/.7),4,0),manoI=v3(-.34,.86,.40),manoD=v3(.04,.86,.40),codoI=v3(-.62,.9,.75),codoD=v3(.26,.9,.75),punI='abierta',punD='abierta'); leo(E,L,sitio=(-.20,0,.80),rumbo=176)
        portatil(E,T(.14,.80,.06)@RY(4),'ped0',pantpedidos('0'),1.); lampara(E,T(-.36,.80,-.02),0.,1.); cajac(E,T(-.55,.80,.02)@RY(20),(.13,.10,.11)); v=t-T1
        c=camx(v3(.40,1.66-.05*v,2.45-.22*v)+tem(t,.002),(-.02,1.10,.05),40); f=pinta(E,c,telonh('n_cua',c,HZ['n_cua'],1.3,3.,.62,cx=.55),n,luz=(-.25,.7,-.6),contra=(.9,.45,.2),centro=(0,1.,.3),radio=1.2); f=penumbra(f,c,v3(.12,.95,.0),1.,640,am=(.70,.54,.46),lu=(1.20,1.06,.90)); rotulo(c2,'DÍA 97',540,270,180,v,-.02,9,col='#ffcf4a'); f=entra(p.sobre(f),v)
    else:
        v=t-T2; r=q-T2; mesa(E,.80); en=sm((r-.15)/.45); ma=sm((r-.62)/.30); se=sm((r-1.05)/.30); br=.006*math.sin(q*2.6)
        L=dict(raiz=v3(0,.60,-.10),pieI=v3(.15,.08,.30),pieD=v3(-.15,.08,.30),mundo=1,espalda=52,cab=(30,22,14),cue=(10,0),parp=1.,cejas=(.2,-.2),boca='o' if math.sin(q*2.6)>.3 else 'seria',manoI=v3(-.04,.86,.34),manoD=v3(-.36,.86,.30),codoI=v3(.12,.86,.10),codoD=v3(-.62,.86,.05),punI='abierta',punD='abierta'); w=leo(E,L,sitio=(-.22,0,-.16))
        # la manta
        hm=E.hueso(w['pec']); mm=pasta(E,'manta','#3f7f86',tex=.16); g=E.grupo(); by=.34*(1-ma)
        if ma>0: E.elip(g,mm,hm,(0,.10+by*.2,-.050-by),(.225,.190,.120),.05,mus=501,de=.5,capa=3); E.elip(g,mm,hm,(0,.195+by*.2,-.055-by),(.150,.085,.075),.05,mus=504,de=.5,capa=3); E.elip(g,mm,hm,(.170,.07+by*.2,-.02-by),(.095,.17,.105),.06,RZ(14),mus=502,de=.6,capa=3); E.elip(g,mm,hm,(-.170,.07+by*.2,-.02-by),(.095,.17,.105),.06,RZ(-14),mus=503,de=.6,capa=3)
        sx=mix(.95,.34,en); an_=anda(en*1.2,A=.18) if en<1 else {}
        S=dict(raiz=v3(0,.98-.02*ma*(1-se),-.02),espalda=10*ma*(1-se)+14*se,cab=(12*ma+4*se,mix(-24,-10,se),6),mira=(-.45*(1-se),-.4),boca='sonrisita',parp=.42,cejas=(.5,-.4),mundo=1); S.update({k_:v_ for k_,v_ in an_.items() if k_ in('pieI','pieD','piI','piD','raiz')})
        if se<=0: a_=(1-ma); S.update(manoD=v3(mix(sx-.18,-.02,sm((r-.5)/.3)),mix(1.05,1.12+.10*a_,sm((r-.5)/.3)),mix(.2,.10,sm((r-.5)/.3))),manoI=v3(sx-.05,1.08,.25),codoD=v3(sx-.45,1.2,.0),codoI=v3(sx+.35,1.0,.1),punD='abierta',punI='abierta')
        else: S.update(manoD=v3(mix(-.02,.17,se),mix(1.12,.985,se),mix(.10,.24,se)),codoD=v3(-.12,1.0,-.1),manoI=v3(sx+.13,.92,.26),codoI=v3(.8,.95,-.1),punD='agarra',punI='abierta')
        ws=sara(E,S,sitio=(sx,0,-.14),rumbo=-6*(1-se)); LP=lampara(E,T(.30,.80,.27),1.,1.)
        if se>.5: h=E.hueso(ws['manoD']@T(0,.05,.03)@RZ(-76)@RX(18)); E.cono(E.grupo(),pasta(E,'mango','#cf4a32'),h,(0,-.05,0),(0,.05,0),.013,.011,0,capa=3); E.cono(E.grupo(),E.nm['acero'],h,(0,.05,0),(0,.135,0),.0045,.0025,0,capa=3)
        c=camx(v3(.06,1.52,2.95-.14*v)+tem(t,.002),(.05,1.20,0),40); f=pinta(E,c,telonh('n_cua',c,HZ['n_cua'],1.16,3.,.75,cx=.5),n,luz=(.35,.75,.6),contra=(-.9,.35,-.35),centro=(0,1.1,.1),radio=1.3); f=penumbra(f,c,LP,1.,760); f=halo(f,c,LP,330,.5)
        x,y,_=pantalla(c,(w['cab']@np.r_[0,.34,.05,1])[:3]); [letras(c2,'z',x-30-46*k-20*math.sin(t*2+k),y-10-78*k-40*((t*.6+k*.33)%1),62+16*k,rot=-10,op=(1-((t*.6+k*.33)%1))*.9) for k in range(3)] if r<2.2 else None
        rotulo(c2,'Cuando yo no\npodía más,',540,180,106,v,.10,9); rotulo(c2,'seguía ella.',540,1490,150,v,1.10,9,col='#ffcf4a'); f=entra(p.sobre(f),v)
    return final(sale(f,t,e04.dur),i)
e04.dur=6.3
# --- 5. el Clio
RC=[(1630,672,104),(324,680,102)] # llantas del recorte del Clio (x, y, radio)
def lengua(R,y,x0=-90,x1=1170,n=8,alto=300,vai=0.): # borde de arriba de una salpicadura: lenguas de agua inclinadas
    p=skia.Path(); X=np.linspace(x0,x1,n+1); p.moveTo(x0-40,2300); p.lineTo(x0-40,y+60); T_=[]
    for k in range(n):
        a,b=X[k],X[k+1]; h=alto*R.uniform(.35,1.)*(1.25 if k%3==1 else .8); tx=(a+b)/2-h*.42+vai*R.uniform(.5,1.); ty=y-h; w=(b-a)
        p.cubicTo(a+w*.10,y-h*.30,tx-w*.10,ty+h*.34,tx-15,ty+8); p.quadTo(tx-2,ty-20,tx+17,ty+6); p.cubicTo(tx+w*.12,ty+h*.42,b-w*.34,y-h*.10,b,y+R.uniform(-10,50)); T_.append((tx,ty,h))
    p.lineTo(x1+40,2300); p.close(); return p,T_
def agua(c2,u,sem=0): # golpe de agua que tapa la pantalla: u 0..1
    sub=sal(cl(u/.36),2.4); baj=ent(cl((u-.40)/.60),1.7); y0=2050-2560*sub+3000*baj; vai=-70*math.sin(u*6.)
    for c_,(dy,al,col,lin,g) in enumerate(((-150,430,'#4f97a6','#2f6f7f',11),(20,330,'#8fcad3','#5fa6b4',13),(230,250,'#c3e6e6','#8fcad3',11))):
        R=random.Random(sem*10+c_); p,T_=lengua(R,y0+dy,n=(6,7,8)[c_],alto=al*(1-.55*baj),vai=vai*(1+.4*c_)); c2.drawPath(p,pin(col,255)); c2.save(); c2.clipPath(p,True); R=random.Random(sem*10+c_+5)
        if c_==2:
            for k in range(15): # masas de agua más oscuras por dentro
                x=-120+105*k+R.uniform(-40,40); y=y0+dy+R.uniform(250,2300)+(-620*u if u<.4 else 300*(u-.4)); l=R.uniform(420,900); w=R.uniform(34,92); o=skia.Path(); o.moveTo(x+w*.2,y+60); o.cubicTo(x-l*.02+w,y-l*.30,x-l*.20+w,y-l*.62,x-l*.46,y-l); o.cubicTo(x-l*.24-w*.3,y-l*.60,x-l*.07-w*.4,y-l*.28,x+w*.2,y+60); o.close(); c2.drawPath(o,pin(('#8fcad3','#a7d7dc','#74b6c4')[k%3],255)); c2.drawPath(o,pin('#4f97a6',150,5))
        for k in range(17+9*(c_==2)): # hilos que siguen la corriente
            x=R.uniform(-60,1330); y=y0+dy+R.uniform(-40,2500)+(-520*u if u<.4 else 260*(u-.4)); l=R.uniform(220,640); o=skia.Path(); o.moveTo(x,y); o.cubicTo(x-l*.05,y-l*.32,x-l*.22,y-l*.60,x-l*(.46+.10*math.sin(k)),y-l); c2.drawPath(o,pin('#f3fbf8' if k%3 else lin,235 if k%3 else 210,R.uniform(7,24)))
        for k in range(9): x,y,r=R.uniform(0,1080),y0+dy+R.uniform(120,2200)-260*u,R.uniform(10,34); c2.drawCircle(x,y,r,pin('#f3fbf8',200)); c2.drawCircle(x,y,r,pin(TINTA,210,5))
        c2.restore(); c2.drawPath(p,pin(TINTA,255,g))
        for k,(x,y,h) in enumerate(T_): v=cl(u*1.6+.1*k); gota(c2,x-26-90*v,y-40-120*math.sin(math.pi*v)*R.uniform(.5,1.2),R.uniform(15,34),-30+60*v,1.); c2.drawCircle(x+R.uniform(-60,60),y-R.uniform(60,190),R.uniform(7,17),pin('#e8f7f5')); 
_cb={}
def e05(t,i):
    q=dos(t); n=int(t*15); T1,T2,T3=1.35,3.35,4.15; E=Escena(); mats(E); em=sm((q-T1)/.3)*(1-sm((q-T3+.2)/.2)); av=min(max(0,t-T1),T3-T1); moj=t>=T2+.35; vib=(3.5*math.sin(t*95) if .18<t<1.05 else 0)
    v=.95; A=anda(q*v,A=.30,br=0) if em>.5 else {}; B=anda(q*v+.45,A=.28,br=0) if em>.5 else {}
    for quien,x,AA,ph in((leo,-.64,A,0),(sara,-.30,B,1)):
        L=dict(raiz=v3(0,.98-.06*em,-.10*em),espalda=30*em,incl=12*em,cab=(-14*em,(-30 if not ph else -46)*em,0),boca='aprieta' if em>.5 else 'seria',cejas=(-.2,.6) if em>.5 else (.6,-.4),parp=.25,mira=(.2,0),brI=(10,10,0,25),brD=(10,10,0,25)); L.update({k_:v_ for k_,v_ in AA.items() if k_ in('pieI','pieD','piI','piD')})
        zf=-.10 if ph else .12; ru_=mix(62 if not ph else 40,90,em)
        if em>.5: hx=x+.52; L.update(mundo=1,manoI=v3(hx,.90,zf-.13),manoD=v3(hx,.88,zf+.13),codoI=v3(x+.25,.75,zf-.45),codoD=v3(x+.25,.70,zf+.45),punI='abierta',punD='abierta',giI=(0,-62,0),giD=(0,-62,0))
        if t>=T3:
            r=q-T3; L.update(raiz=v3(0,.98,0),espalda=0,incl=0,cab=(4 if not ph else -8*sm((r-.35)/.2),0,0))
            if not ph: L.update(boca='o' if r<.75 else 'sonrisita',cejas=(.3,-.4) if r<.75 else (.7,-.2),parp=.50 if r<.75 else .3,brI=(26,6,0,18),brD=(26,6,0,18),punI='abierta',punD='abierta'); ru_=26
            else: L.update(boca='seria' if r<.35 else 'sonrisa',cejas=(.2,-.3) if r<.35 else (.9,-.4),parp=.4 if r<.35 else .72,brI=(26,6,0,18),brD=(20,40,0,96),punI='abierta',punD='senala' if r>.5 else 'abierta'); ru_=-24
        x_=x if t<T3 else (-.80 if not ph else -.27); w=quien(E,L,sitio=(x_,0,zf if t<T3 else .02),rumbo=ru_,**(dict(cpelo='#24120c' if not ph else '#4d1a0c') if moj else {})); _cb[ph]=w['cab']
    z=sm((t-T3)/.5); c=camx(v3(-.02-.50*z,1.22+.10*z,4.30-1.85*z)+tem(t,.004+.01*(.18<t<1.05)),(-.02-.52*z,1.02+.38*z,0),40)
    f=telonh('n_llu3',c,.514,1.5*12.1/(12.1-1.85*z),2.0,.80,cx=.40+.10*av); X0,Y0,_=pantalla(c,v3(.175,0,-.05)); e_=4.30/(4.30-1.85*z); AN=1560*e_
    f=sombra(f,X0+AN/2,Y0+10,AN*.52,56*e_,.6); f=pega(f,'clio',X0+AN/2+vib+3*math.sin(t*20)*em,Y0+24+abs(vib)*.6,AN,giro=.5*math.sin(t*90)*(.18<t<1.05),rueda=(-av*150,RC))
    for x,zz in(((-.64,-.10),(-.30,.12)) if t<T3 else ((-.80,.02),(-.27,.02))): a,b,_=pantalla(c,v3(x,0,zz)); f=sombra(f,a,b+6,150*e_,32*e_,.55)
    f=pinta(E,c,f,n,luz=(-.35,.9,.5),contra=(.95,.4,-.25)); f=np.clip(f.astype(np.float32)*np.float32([1.02,.92,.84]),0,255).astype(np.uint8)
    p=Papel(); c2=p.c
    if T2-.10<t<T2+.42: u=(t-T2+.10)/.52; f=pega(f,'gle',mix(2300,-1300,u),1760,2300,des=260,op=1.)
    lluvia(c2,t,84,1.,3); [c2.drawOval(skia.Rect.MakeXYWH(R_.uniform(0,1080)-26,R_.uniform(1420,1880),52,13),pin('#dff1f2',150,4)) for R_ in [random.Random(int(t*15)*31+k) for k in range(16 if t<T3 else 0)]]
    if t<1.25: [onom(c2,'¡ÑI!',(640,800,890)[k],(895,700,900)[k],140,sep=1.36,esc=reb((t-.18-.27*k)/.10)*(1-ent((t-1.12)/.1)),n=n,rot=(-10,4,9)[k]) for k in range(3) if t>.18+.27*k]
    rotulo(c2,'Nuestro coche\narrancaba.',540,215,122,t,-.05,1.30); rotulo(c2,'A veces.',540,250,150,t,1.42,T2-.1,col='#ffcf4a')
    if t>T2+.12:
        u=(t-T2-.12)/1.05
        if u<1: agua(c2,u,5)
        if t>T2+.2: onom(c2,'¡CHOFFF!',540,930,250,esc=reb((t-T2-.2)/.12)*(1-ent((t-T2-.72)/.1)),n=n,rot=-8)
    if t>T3: [suda(c2,c,_cb[k],t,20+k,.10,.6,22,desde=T3) for k in(0,1)]; dice(c2,'El nuestro\nserá más bonito.',592,270,98,(118,190),t,T3+.55,9,n)
    f=p.sobre(f); return final(sale(entra(f,t),t,e05.dur),i,tono=(1.05,.99,.93))
e05.dur=6.1
# --- 6. la hucha
def papeltaller(c): c.drawRect(skia.Rect.MakeWH(384,512),pin('#f4ecda')); a=fuente('londrina',84); b=fuente('londrina',118); c.drawString('TALLER',192-a.measureText('TALLER')/2,100,a,pin('#2a5a68')); [c.drawLine(46,150+36*k,(330,290,310)[k],150+36*k,pin('#8a8a92',255,6)) for k in range(3)]; c.drawString('380 €',192-b.measureText('380 €')/2,372,b,pin('#c8261e')); c.drawRect(skia.Rect.MakeXYWH(40,268,304,134),pin('#c8261e',255,8))
def polilla(c2,x,y,t): 
    a=abs(math.sin(t*26)); c2.save(); c2.translate(x,y); c2.rotate(12*math.sin(t*7))
    for s in(1,-1): c2.save(); c2.scale(s*(.35+.65*a),1); p=skia.Path(); p.moveTo(4,0); p.cubicTo(40,-60,96,-50,88,-6); p.cubicTo(84,26,40,40,4,10); p.close(); c2.drawPath(p,pin('#d8c8a4')); c2.drawPath(p,pin(TINTA,255,7)); c2.drawCircle(56,-14,9,pin('#8a6a44')); c2.restore()
    c2.drawOval(skia.Rect.MakeXYWH(-10,-26,20,62),pin('#7a5a3c')); c2.drawOval(skia.Rect.MakeXYWH(-10,-26,20,62),pin(TINTA,255,6)); [c2.drawLine(s*3,-24,s*20,-56,pin(TINTA,255,5)) for s in(1,-1)]; c2.restore()
def e06(t,i):
    q=dos(t); n=int(t*15); E=Escena(); mats(E); E.caja(E.grupo(),E.nm['madera'],0,(0,-.03,0),(1.4,.03,.75),.01,capa=3); T1,T2=1.35,1.95; CA=(.10,.34,.56,.78,1.00); k=sum(q>=x+.22 for x in CA); va=q>=T2; tr=sm((q-T1+.12)/.12)
    sac=.010*math.exp(-((q-CA[min(4,max(0,k-1))]-.22)*14)) if k and q<1.4 else 0; vo=sm((q-T1-.22)/.25)*(1-sm((q-T2)/.2)); bx=-.02-.075*tr
    bote(E,T(bx,.0+sac+.16*vo,0)@RZ(-118*vo),0 if va else 14+4*k)
    for x in CA:
        u=(q-x)/.22
        if 0<=u<1: moneda(E,(bx+.03*math.sin(x*40),.62-.50*u*u,.0),u*420+x*99)
    if tr>0:
        hp=E.hueso(T(.125,.004+.25*(1-tr),.005)@RY(-10)@RX(-90)); g=E.grupo(); E.caja(g,E.nm['blanco'],hp,(0,0,0),(.128,.170,.003),.002,capa=3); E.calco(g,hp,(0,0,.003),(.124,.165,.01),E.textura('taller',papelito('taller',papeltaller)),cara=.6)
    sh=.018*math.exp(-abs(t-T1)*12)*(t>T1); z=sm(t/2.9); c=camx(v3(.005,.55,1.17-.10*z)+tem(t,.002+sh),(.02,.140,.0),40); f=pinta(E,c,telonh('n_pis',c,HZ['n_pis'],1.5,6.,.80,cx=.5),n,luz=(-.5,.85,.5),contra=(.9,.35,-.35),centro=(0,.1,0),radio=.8)
    p=Papel(); c2=p.c; x,y,_=pantalla(c,(bx,.24,0)); rotulo(c2,'Ahorrábamos todo\nel año para la playa.',540,215,98,t,-.05,9); rotulo(c2,'Y siempre se\nrompía algo.',540,1500,118,t,T1+.05,9,col='#ffcf4a')
    if k and t<T1: chispas(c2,x,y,60,120,8,k,'#ffe08a',8,u=cl((t-CA[k-1]-.22)/.25))
    if t>T2+.12: u=t-T2-.12; polilla(c2,x+70*math.sin(u*4.2)+90*u,y-40-330*u+30*math.sin(u*9),t)
    f=p.sobre(f); return final(sale(entra(f,t),t,e06.dur),i)
e06.dur=3.0
# --- 7. la playa en casa
def rayat(c): [c.drawRect(skia.Rect.MakeXYWH(0,k*60,512,30),pin('#cf4a32')) for k in range(5)]
def toalla(E,x,z,an=.36,la=.80,ry=0,col='#f3e6c8'): h=E.hueso(T(x,.006,z)@RY(ry)); [E.caja(E.grupo(),pasta(E,'toa%d'%(k%2),(col,CORAL)[k%2],tex=.12),h,(0,0,(k-3)*la/3.5),(an,.006,la/7),.003,capa=1) for k in range(7)]
def playeros(E,q,ry1=8,ry2=-8,x1=-.40,x2=.36,ris=0.,aire=.0,cie=1.,r1=None,r2=None): # los dos sentados en la toalla
    toalla(E,x1,.28,.27,.62); toalla(E,x2,.28,.27,.62,0,'#f3e6c8')
    L=dict(raiz=v3(0,.145,0),incl=-20,espalda=2,pieI=v3(.13,.09,.86),pieD=v3(-.13,.09,.86),rodI=v3(.17,.40,.45),piI=(10.,-62.),piD=(-10.,-62.),mundo=1,manoI=v3(x1+.27,.03,-.22),manoD=v3(x1-.27,.03,-.22),codoI=v3(x1+.5,.3,-.5),codoD=v3(x1-.5,.3,-.5),punI='abierta',punD='abierta',cab=(-2,8,0),boca='sonrisa',cejas=(.6,-.1),parp=.3); w=leo(E,L,r1 or LEOP,sitio=(x1,0,0),rumbo=ry1); gafasol(E,w['cab'])
    S=dict(raiz=v3(0,.145,0),incl=-16,espalda=2,pieI=v3(.10,.09,.84),pieD=v3(-.10,.09,.84),rodD=v3(-.12,.5,.45),piI=(8.,-62.),piD=(-8.,-62.),mundo=1,manoI=v3(x2+.25,.03,-.22),codoI=v3(x2+.5,.3,-.5),manoD=v3(x2-.17,.60+.01*math.sin(q*2),.30),codoD=v3(x2-.5,.35,.05),punI='abierta',punD='agarra',cab=(-4+3*math.sin(q*2.2),-8,0),boca='sonrisa',cejas=(.6,-.2),parp=.3,aire=(.5*aire+.5*aire*math.sin(q*7),0.)); v=sara(E,S,r2 or SARAP,sitio=(x2,0,0),rumbo=ry2); gafasol(E,v['cab']); zumo(E,T(*(v['manoD']@np.r_[0,.05,.035,1])[:3])@T(0,-.045,0)); return w,v
def fplaya():
    if 'pla' not in _co: a=cv2.imread(FG+'n_pla.png'); a=np.full((300,512,3),(200,180,120),np.uint8) if a is None else a; h,w=a.shape[:2]; k=int(w*342/512); y0=int(h*.335); a=cv2.resize(a[y0:y0+k],(512,300),interpolation=cv2.INTER_AREA); _co['pla']=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
    return _co['pla']
def e07(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); w,v=playeros(E,q,aire=-.6); cartel(E,'pla',fplaya(),T(0,1.52,-.92),(.60,.3516)); [E.caja(E.grupo(),pasta(E,'celo','#e6d7a8'),0,(s*.56,1.86,-.905),(.07,.025,.004),.002,rot=RZ(s*-38),capa=1) for s in(1,-1)]
    sombrilla(E,.02,-.42,1.86,.66,-5); cajac(E,T(.60,0,-.36)@RY(-8),(.15,.16,.14)); ventilador(E,.63,-.30,t,.325); lampara(E,T(-.80,.0,.30),1.,1.5); z=sm(t/3.6)
    c=camx(v3(.0,1.02,3.35-.30*z)+tem(t,.002),(0,.86,0),40); f=pinta(E,c,telonh('n_pis',c,HZ['n_pis'],1.12,3.,.92,cx=.5),n,luz=(-.45,.85,.55),contra=(.9,.35,-.35),centro=(0,.7,.2),radio=1.3)
    p=Papel(); c2=p.c; rotulo(c2,'Así que la playa',540,1500,118,t,.05,9); rotulo(c2,'venía a casa.',540,1630,140,t,.75,9,col='#ffcf4a'); [c2.drawPath(o_,pin('#eafcff',190,6)) for o_ in [_soplo(c2,t,k) for k in range(4)]]
    f=p.sobre(f); return final(sale(entra(f,t),t,e07.dur),i,tono=(.97,1.,1.04))
def _soplo(c2,t,k): o=skia.Path(); u=((t*1.3+k*.27)%1); x=930-420*u; y=905+50*k; o.moveTo(x,y); o.quadTo(x-40,y-16,x-80,y); o.quadTo(x-110,y+14,x-140,y); return o
e07.dur=3.6
# --- 8. el apagón
def papelluz(c): c.drawRect(skia.Rect.MakeWH(384,512),pin('#f4ecda')); a=fuente('londrina',76); [c.drawString(s,192-a.measureText(s)/2,y,a,pin('#c8261e')) for s,y in(('AVISO DE',120),('CORTE',210))]; [c.drawLine(46,270+36*k,(330,290,320,250,300)[k],270+36*k,pin('#8a8a92',255,6)) for k in range(5)]
def e08(t,i):
    q=dos(t); n=int(t*15); T1,T2=.95,3.35; E=Escena(); suelo(E,solo=1); on=q>=T2; os_=T1<=t<T2; r=q-T2; mi=sm((r-1.25)/.3)
    L=dict(raiz=v3(0,.150,0),espalda=18-10*mi,pieI=v3(.17,.075,.44),pieD=v3(-.15,.075,.40),rodI=v3(.24,.62,.32),rodD=v3(-.24,.62,.30),mundo=1,manoI=v3(-.10,.50,.42),manoD=v3(-.52,.50,.40),codoI=v3(.05,.45,.15),codoD=v3(-.72,.45,.15),punI='puno',punD='puno',cab=(14,2,0) if not on else (mix(12,2,mi),mix(18,26,mi),0),boca='seria' if q<T1 else ('triste' if r<1.0 else 'sonrisita'),cejas=(.5+.3*mi,-.7+.5*mi),parp=.36 if not on else .22,mira=(0,-.5) if q<T1 else (.6*on,-.1))
    if q<T1+.0: L.update(manoI=v3(-.15,.53,.46),manoD=v3(-.43,.53,.46))
    wL=leo(E,L,dict(LEO,sc=1),sitio=(-.30,0,0),rumbo=10,parpadeo=(4.5,),t=q)
    if q<T1: hp=E.hueso(T(-.29,.60,.49)@RX(-30)); g=E.grupo(); E.caja(g,E.nm['blanco'],hp,(0,0,0),(.125,.167,.003),.002,capa=3); E.calco(g,hp,(0,0,.003),(.121,.161,.01),E.textura('luz',papelito('luz',papelluz)),cara=.6)
    lp=v3(.115,.50,.42); S=dict(raiz=v3(0,.150,0),espalda=10,pieI=v3(.14,.075,.44),pieD=v3(-.17,.075,.42),rodI=v3(.22,.62,.30),rodD=v3(-.22,.62,.32),mundo=1,manoD=lp+v3(-.055,.02,.02),manoI=lp+v3(.075,.02,.0),codoD=v3(.02,.42,.1),codoI=v3(.62,.42,.1),punD='abierta',punI='abierta',giD=(40,-30,0),giI=(40,-30,0),cab=(4,-22,4) if on else (8,-20,2),boca='sonrisita' if not on or int(r*8)%2==0 or r>1.35 else 'abierta',cejas=(.6,-.4),parp=.22,mira=(-.5,.0)); wS=sara(E,S,dict(SARA,sc=1),sitio=(.32,0,0),rumbo=-10,parpadeo=(5.0,),t=q)
    LP=lampara(E,T(*lp),1. if on else 0.,.92); cajac(E,T(-.70,0,-.46)@RY(14),(.18,.15,.16)); cajac(E,T(.70,0,-.44)@RY(-16),(.18,.15,.16)); cajac(E,T(.70,.302,-.45)@RY(-6),(.15,.12,.14))
    z=sm((t-T2)/1.8); c=camx(v3(.0,1.02,2.62-.42*z)+tem(t,.002),(.0,.70+.03*z,0),40); f=pinta(E,c,telonh('n_pis',c,HZ['n_pis'],1.2,3.,.86,cx=.5),n,luz=(-.40,.85,.55) if not on else (.10,.25,.95),contra=(.9,.35,-.35),centro=(0,.6,.1),radio=1.2)
    p=Papel(); c2=p.c
    if t<T1: ti=1. if t<.62 or .70<t<.80 or .86<t else .45; f=np.clip(f.astype(np.float32)*ti,0,255).astype(np.uint8)
    elif os_:
        f=penumbra(f,c,None,0,am=(.105,.07,.055)); Hh=((-.30,-.0),(.32,.0))
        for k,(x0,dx) in enumerate(((-.30,0),(.32,0))): x,y,_=pantalla(c,((wL,wS)[k]['cab']@np.r_[0,.119,.125,1])[:3]); pb=.95*math.exp(-((t-(1.75 if k==0 else 2.25))/.055)**2); ojosn(c2,x,y,1.08 if k==0 else 1.0,(.9 if t>1.5 else 0) if k==0 else (-.9 if t>1.3 else 0),-.35 if k==0 else 0.,pb+(.22 if k==0 else .08))
        onom(c2,'¡CLAC!',540,1330,230,esc=reb((t-T1)/.12)*(1-ent((t-T1-.55)/.1)),n=n,rot=-6); dice(c2,'Igual tenían\nrazón.',385,330,104,(-20,180),t,1.95,3.15,n)
    else:
        v=t-T2; fl=(.35 if v<.05 else .8 if v<.10 else 1.); f=penumbra(f,c,LP,fl,900); f=halo(f,c,LP,380,.62*fl); dice(c2,'Pues yo lo veo\nclarísimo.',640,300,108,(60,190),t,T2+.55,9,n); x,y,_=pantalla(c,LP); amores(c2,t,T2+1.5,x-60,y-130,5,8,420,34)
        if v<.35: chispas(c2,x,y,150,300,14,3,'#ffe08a',12,u=cl(v/.35))
    f=p.sobre(f); return final(sale(entra(f,t),t,e08.dur),i)
e08.dur=6.3
# --- 9. el primer pedido
def aviso(c2,x,y,s1,s2,esc=1.,rot=0.): # aviso de móvil dibujado
    if esc<=.01: return
    c2.save(); c2.translate(x,y); c2.rotate(rot); c2.scale(esc,esc); r=skia.Rect.MakeXYWH(-400,-105,800,210); c2.drawRoundRect(skia.Rect.MakeXYWH(-392,-93,800,210),44,44,pin(TINTA,150)); c2.drawRoundRect(r,44,44,pin('#f7ecd4')); c2.drawRoundRect(r,44,44,pin(TINTA,255,11)); q=skia.Rect.MakeXYWH(-365,-70,140,140); c2.drawRoundRect(q,34,34,pin(PETR)); c2.drawRoundRect(q,34,34,pin(TINTA,255,7)); chis(c2,-295,-6,27,'#ffcf4a'); a=fuente('londrina',62); b=fuente('londrina',92); c2.drawString(s1,-196,-22,a,pin('#2a6a68')); c2.drawString(s2,-196,64,b,pin('#1a1112')); c2.restore()
def salta(q,f,h=.26,ph=0.): u=(q*f+ph)%1; return h*4*u*(1-u),u
def e09(t,i):
    q=dos(t); n=int(t*15); T1,T2=.95,2.15; E=Escena(); p=Papel(); c2=p.c
    if t<T2:
        r=q-T1; o_=sm(r/.12); gr=r>.62; mesa(E,.80); cr=.05*sm((r-.55)/.2)
        L=sent(-.21,z=-.10,espalda=14*(1-o_)-6*o_*gr,cab=(8-10*o_,8,0) if not gr else (-8,0,4*math.sin(q*30)),mira=(.25,-.35) if not gr else (0,0),boca='seria' if r<.05 else ('o' if not gr else 'grita'),cejas=(.2,-.3) if r<0 else (1.1,-.1),parp=.48 if r<0 else .02,ojos=1.+.28*o_,manoI=v3(-.10,.87,.22),manoD=v3(-.36,.87,.24)); 
        if r<0: L.update(manoD=v3(-.33,1.03,.12),codoD=v3(-.42,.82,.26),punD='puno',cab=(10,8,-10))
        if gr: L.update(manoI=v3(-.065,1.165,.06),manoD=v3(-.355,1.165,.06),codoI=v3(.06,.85,.1),codoD=v3(-.62,.85,.1),punI='abierta',punD='abierta')
        leo(E,L,sitio=(-.21,0,-.10)); S=sent(.23,z=-.10,espalda=12*(1-o_),cab=(6-8*o_,-10,3) if not gr else (-8,0,-4*math.sin(q*30)),mira=(-.25,-.35) if not gr else (0,0),boca='seria' if r<.05 else ('o' if not gr else 'grita'),cejas=(.2,-.3) if r<0 else (1.1,-.1),parp=.45 if r<0 else .02,ojos=1.+.25*o_,manoI=v3(.38,.87,.24),manoD=v3(.12,.87,.22))
        if gr: S.update(manoI=v3(.375,1.165,.06),manoD=v3(.085,1.165,.06),codoI=v3(.62,.85,.1),codoD=v3(.04,.85,.1),punI='abierta',punD='abierta')
        sara(E,S,sitio=(.23,0,-.10)); tapaport(E,T(.01,.80,.34),capa=1); LP=v3(.01,.95,.26)
        z=sm(r/.25); z2=sm((r-.60)/.16); c=camx(v3(.01,1.40,2.35-.35*z-.42*z2)+tem(t,.002+.012*gr),(.01,1.16+.06*z2,0),40); f=pinta(E,c,telonh('n_cua',c,HZ['n_cua'],1.16+.06*z2,3.,.70,cx=.5),n,luz=(.0,.10,1.),contra=(.9,.5,-.45),centro=(0,1.1,.1),radio=1.2); f=penumbra(f,c,v3(.01,1.12,.2),1.,760,am=(.46,.32,.25),lu=(1.22,1.05,.86) if r<0 else (.80,1.02,1.15))
        rotulo(c2,'DÍA 214',540,250,170,t,-.05,T1-.02,col='#ffcf4a'); aviso(c2,540,330,'CHISPA','1 pedido nuevo',reb((t-T1)/.18)*(1-ent((t-T2+.1)/.1)),-3+2.5*math.sin(t*38)*math.exp(-(t-T1)*4)) if t>T1 else None
        f=p.sobre(f); f=impacto(f) if T1+.60<=t<T1+.67 else f; f=entra(f,t)
    else:
        v=t-T2; r=q-T2; suelo(E,solo=1); cam_=pasta(E,'colcha','#3f7f86',tex=.12); E.caja(E.grupo(),cam_,0,(0,.19,-.05),(.92,.13,.52),.06,capa=3); E.caja(E.grupo(),E.nm['blanco'],0,(-.62,.35,-.30),(.22,.06,.15),.05,capa=3)
        for quien,x,ph,ru_ in((leo,-.35,0.,12),(sara,.36,.5,-12)):
            h,u=salta(r,1.75,.27,ph); aire_=sm(h/.12); a=math.sin(r*11+ph*6); L=dict(raiz=v3(0,.98+.32+h-.06*(1-aire_),0),pieI=v3(.15,.395+h*.95+.13*aire_,-.10*aire_),pieD=v3(-.15,.395+h*1.02+.05*aire_,.05*aire_),brI=((166+8*a) if quien is leo else (150+14*a),6,0,18),brD=((150-14*a) if quien is leo else (166-8*a),6,0,18),punI='abierta',punD='abierta',cab=(-10,0,8*a),boca='grita' if int(q*7+ph*3)%3 else 'sonrisa',cejas=(1.,-.2),parp=.05 if int(q*6+ph*4)%4 else .85,ojos=1.1); w=quien(E,L,sitio=(x,0,-.05),rumbo=ru_+16*a)
        sh=.012*abs(math.sin(r*11)); c=camx(v3(0,1.50,4.50-.18*v)+tem(t,.002)+v3(0,sh,0),(0,1.50,0),40); f=pinta(E,c,telonh('n_pis',c,HZ['n_pis'],1.12,3.,.95,cx=.5),n,luz=(-.45,.85,.55),contra=(.9,.35,-.35),centro=(0,1.1,.1),radio=1.4)
        onom(c2,'¡¡UN PEDIDO!!',540,190,158,esc=reb(v/.15)*(1+.03*math.sin(t*24)),n=n,rot=-4)
        if v>1.05: [onom(c2,'¡POM!',290+470*k,1560+20*k,150,esc=reb((v-1.05-.22*k)/.1),n=n,rot=(-9,8)[k],cols=('#d9ecea','#7fb7c0')) for k in(0,1) if v>1.05+.22*k]
        if v>1.5: dice(c2,'¡Que son las tres!',540,1720,84,(-40,120),t,T2+1.5,9,n)
        f=p.sobre(f); f=entra(f,v)
        if 1.05<v<1.45: f=sacude(f,0,7*math.sin(v*70)*Q)
    return final(sale(f,t,e09.dur),i,tono=(1.,1.01,1.03) if t>=T2 else None)
e09.dur=4.9
# --- 10. las cajas
def e10(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); TT=(0.,.85,1.6,2.35); NN=('1','10','100','1.000'); k=sum(t>=x for x in TT)-1; u=q-TT[k]; R=random.Random(4); mu=(1,9,26,60)[k]
    ga=t>=2.75; f1=q*(3.2+1.6*k)
    # las pilas: de atrás a los lados y luego delante
    P=[]
    for fila,(z0,ys) in enumerate(((-.62,5),(-.30,4),(.12,2),(.42,2))):
        for col in range(6):
            x=-.86+.345*col+(.05 if fila%2 else 0)
            if fila>=1 and abs(x)<(.50 if fila<3 else .0) and fila!=3: continue
            for y in range(ys if fila!=3 else (2 if abs(x)>.30 else 1)): P.append((fila*10+y*3+R.random()*2,x+R.uniform(-.02,.02),y*.262,z0+R.uniform(-.02,.02),R.uniform(-7,7)))
    P.sort(); lim=(1,7,24,len(P))[k]; ant=(0,1,7,24)[k]
    for j,(_,x,y,z0,ro) in enumerate(P[:lim]):
        cae=0 if j<ant else max(0.,1-(u-.022*(j-ant))/.22); 
        if cae>=1 and j>=ant and u<.022*(j-ant): continue
        cajac(E,T(x,y+1.9*cae*cae,z0)@RY(ro),(.165,.128,.135),logo=1 if z0>-.5 or y>.5 else 0)
    if not ga:
        a=math.sin(f1*6.28); L=dict(raiz=v3(0,.96+.012*abs(a),0),espalda=12,mundo=1,manoI=v3(-.10+.10*a,1.02+.03*a,.36),manoD=v3(-.42,1.0,.34),codoI=v3(.1,.85,0),codoD=v3(-.7,.85,0),punI='agarra',punD='abierta',cab=(12,10*a,0),boca='aprieta' if k>1 else 'sonrisa',cejas=(.6,-.2) if k<2 else (1.,-.6),parp=.2,mira=(.1,-.4)); leo(E,L,sitio=(-.27,0,.02),rumbo=8); cajac(E,T(-.27,.86,.36)@RY(8),(.15,.10,.11))
        b=math.sin(f1*6.28+1.7); S=dict(raiz=v3(0,.96+.012*abs(b),0),espalda=10,mundo=1,manoI=v3(.44,1.0,.34),manoD=v3(.14+.10*b,1.02-.03*b,.36),codoI=v3(.75,.85,0),codoD=v3(-.05,.85,0),punI='abierta',punD='agarra',cab=(10,-10*b,0),boca='sonrisa' if k<2 else 'aprieta',cejas=(.6,-.2) if k<2 else (1.,-.6),parp=.2,mira=(-.1,-.4)); sara(E,S,sitio=(.29,0,.02),rumbo=-8); cajac(E,T(.29,.86,.36)@RY(-8),(.15,.10,.11))
    else:
        r=q-2.75; su=reb(r/.25); [cajac(E,T(x,y,.52)@RY(ro),(.165,.128,.135)) for x,y,ro in((-.50,.52,5),(-.16,.52,-4),(.18,.52,3),(.52,.52,-5),(-.34,.78,-3),(.36,.78,4))]
        S=dict(raiz=v3(0,.98-.34*(1-su),0),cab=(-6,4*math.sin(q*9),6),boca='grita' if int(q*8)%2 or r<.3 else 'sonrisa',cejas=(1.,-.5),parp=.05,ojos=1.1,mundo=1,manoD=v3(-.13,1.72-.34*(1-su),.17),codoD=v3(-.42,1.35,0),punD='abierta',manoI=v3(.30,1.06,.40),codoI=v3(.6,1.0,.1),punI='abierta'); w=sara(E,S,sitio=(.02,0,.10))
        hz=reb((r-.45)/.2)
        if r>.45: L=dict(raiz=v3(0,.98-.75,0),mundo=1,manoI=v3(-.52,1.02+.22*hz+.03*math.sin(q*16),.36),codoI=v3(-.52,.7,.2),punI='abierta',manoD=v3(-.9,.4,0),boca=''); leo(E,L,sitio=(-.50,0,.20))
    c=camx(v3(0,1.50,3.25-.12*sm(t/4.4))+tem(t,.003+.010*math.exp(-u*9)*(k>0)),(0,1.38,0),40); f=pinta(E,c,telonh('n_pis',c,HZ['n_pis'],1.12,3.,.95,cx=.5),n,luz=(-.45,.85,.55),contra=(.9,.35,-.35),centro=(0,.9,.1),radio=1.4)
    p=Papel(); c2=p.c; es=reb((t-TT[k])/.14); letras(c2,NN[k],540,265,(230,240,250,250)[k],esc=es*(1-ent((t-2.68)/.08)) if k==3 else es,rot=-4,col='#ffcf4a'); letras(c2,'PEDIDO' if k==0 else 'PEDIDOS',540,410,104,rot=-3,esc=1. if k<3 else 1-ent((t-2.68)/.08)); dice(c2,'¡Necesitamos\ngente!',545,262,98,(30,150),t,2.95,9,n,pinchos=1)
    f=p.sobre(f); return final(sale(entra(f,t),t,e10.dur),i)
e10.dur=4.4
