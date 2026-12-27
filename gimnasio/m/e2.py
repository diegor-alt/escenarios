# e2.py: despertador, día 1, los días sin notar nada y el día que se nota
from e1 import *
def tx(w,h,f): # textura dibujada con skia (BGRA sin premultiplicar)
    a=np.zeros((h,w,4),np.uint8); s=skia.Surface(a,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType); f(s.getCanvas()); del s; al=a[...,3:].astype(np.float32); b=a.astype(np.float32); b[...,:3]=np.where(al>0,b[...,:3]*255/np.maximum(al,1),0); return np.clip(b,0,255).astype(np.uint8)
def aleta(c,x,y,r,col=CREMA,letra=True,cl_=None): # marca inventada: aleta de tiburón
    p=skia.Path(); p.moveTo(x-r*.95,y+r*.45); p.cubicTo(x-r*.45,y+r*.30,x-r*.05,y-r*.45,x+r*.42,y-r*.85); p.cubicTo(x+r*.30,y-r*.25,x+r*.45,y+r*.20,x+r*.95,y+r*.45); p.quadTo(x,y+r*.22,x-r*.95,y+r*.45); p.close(); c.drawPath(p,pin(col))
    if letra: f=fuente('bangers',r*.62); s='TIBU'; c.drawString(s,x-f.measureText(s)/2,y+r*1.08,f,pin(col))
_lg={}
def logo(col=CREMA):
    if col not in _lg: _lg[col]=tx(256,256,lambda c:aleta(c,128,112,104,col))
    return _lg[col]
_dt={}
def digitos(s,on=1):
    k=(s,on)
    if k not in _dt:
        def f(c):
            c.drawRoundRect(skia.Rect.MakeWH(1024,460),60,60,pin('#1c0a0c')); fo=fuente('londrina',430); g=pin('#ff4a36' if on else '#5a1a18'); w=fo.measureText(s); h=pin('#ff3a2a',150 if on else 0); h.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26)); c.drawString(s,512-w/2,378,fo,h); c.drawString(s,512-w/2,378,fo,g)
        _dt[k]=tx(1024,460,f)
    return _dt[k]
# --- 5. las 5:30 y el puñetazo al despertador
def s05(t,i,hora='5:30',corto=False,pul=.72,dia=None):
    q=dos(t) if t<pul-.06 or t>pul+.25 else t; n=int(t*15); E=Escena(); S=mats(E); M=E.nm; go=q>=pul; u=q-pul; vib=(0 if go else 1)*(1. if (q%.36)<.24 else .15)
    E.caja(E.grupo(),M['madera'],0,(0,-.06,0),(.60,.06,.42),.012,capa=3); E.caja(E.grupo(),M['madera'],0,(0,-.62,-.02),(.54,.50,.38),.01,capa=3)
    sq=0 if not go else .30*math.exp(-u*9)*math.cos(u*30); dx=vib*.012*(1 if int(q*30)%2 else -1); h=E.hueso(T(dx,.112*(1-sq)+(.012*vib*(int(q*30)%3==0)),.02)@RZ(vib*2.6*(1 if int(q*30)%2 else -1)+(0 if not go else 5*math.exp(-u*5)*math.sin(u*28))))
    cr=S('reloj',luz='#d8352c',medio='#a8241f',sombra='#560f12',hondo='#2a070a',brillo='#ffb09a',plumas=.5,tex=.09,texf=20,bri=.9,brt=.94,rim=.9,clase=830); g=E.grupo(); E.caja(g,cr,h,(0,0,0),(.205*(1+sq*.5),.100*(1-sq),.085),.034,capa=3)
    gp=E.grupo(); E.caja(gp,M['negro'],h,(0,.002,.080),(.165*(1+sq*.4),.070*(1-sq),.012),.016,capa=3); E.calco(gp,h,(0,.002,.09),(.150*(1+sq*.4),.0675*(1-sq),.03),E.textura(('dig',hora,not go or int(u*12)%2),digitos(hora,not go)),cara=.6)
    E.caja(E.grupo(),M['blanco'],h,(0,.104*(1-sq)-(.012 if go else 0),-.005),(.075,.013,.032),.010,capa=3); [E.elip(E.grupo(),M['negro'],h,(s*.145,-.100,.03),(.026,.018,.026),0,capa=3) for s in(1,-1)]
    # vaso de agua
    if not corto: v=S('vaso',luz='#bfe3e6',medio='#8fbcc4',sombra='#4d7680',hondo='#243c46',brillo='#ffffff',plumas=.1,tex=.03,bri=1.2,brt=.92,rim=1.,clase=831); jy=.028*math.exp(-u*6)*abs(math.sin(u*20)) if go else 0; E.cil(E.grupo(),v,0,(.36,.085+jy,-.10),.052,.085,.008,capa=3)
    # brazo: tantea y golpea
    if q>pul-.44:
        a=sal((q-(pul-.44))/.22); b=ent((q-(pul-.13))/.13,2); y=mix(mix(1.0,.60,a),.205,b); 
        if go: y=.205-.02*math.exp(-u*10)+.05*sm((u-.3)/.3)
        pu=v3(-.02,y,.0); pg=v3(-.42,y+.62+.25*(1-b),.34); L=dict(F1 if not corto else F2); L.update(raiz=v3(-.62,.40,.55),mundo=1,manoD=v3(*(pu+v3(-.02,.085,.02))),codoD=v3(-.95,y+.45,.5),punD='puno',giD=np.array(RY(90)@RX(180)),boca=None)
        A=dict(capa=3); mp=S('hpiel',**PIEL,plumas=.42,tex=.085,bri=.45,brt=.98,rim=.95); mpc=S('hpielc',**PIEL,plumas=.34,tex=.075,bri=.30,brt=.984,rim=.95,clase=900); mu=pu+v3(-.02,.075,.03); co=mu+v3(-.20,.42,.30); gb=E.grupo(); E.cono(gb,mp,0,mu,co,.030,.052,.02,**A); E.elip(gb,mp,0,mu*.45+co*.55,(.058,.13,.056),.03,rot=np.block([[eje(mu,co)[0][:3,:3],np.zeros((3,1))],[np.zeros((1,3)),1]]),mus=104,de=.2,**A); Mm=np.eye(4); Mm[:3,:3]=(RY(35)@RX(180))[:3,:3]; Mm[:3,3]=mu; hm=E.hueso(Mm); mano(E,E.grupo(),mpc,hm,1,'puno',1.35,A)
        if 0<b<1 or 0<=u<.07: estela(E,mu*.2+co*.8+v3(.04,.10,0),pu+v3(-.01,.08,.03),.095,['hpielc','hpiel','hpielc','negro'],26,int(q*60),gr=(.003,.010))
    im=math.exp(-u*7) if go else 0; z=sm(t/pul); c=camx(v3(.10,.34,1.42-.14*z)+tem(t,.018*im),v3(0,.225,0)+tem(t,.02*im,3),39,giro=-4+3*im*ru(t*40)); f=pinta(E,c,telon('b2',.32,.36,1.7,6,.46,tinte=(1.12,1.,.86)),n,luz=(-.5,.8,.55),contra=(.85,.35,-.3),centro=(0,.2,0),radio=1.1)
    p=Papel(); c2=p.c
    if not go: e=.92+.13*(int(q*30)%2) if vib>.5 else .0; onom(c2,'¡BIP!',(360 if int(q/.36)%2 else 700),(470 if int(q/.36)%2 else 560),290,esc=e,n=int(t*30),rot=-12 if int(q/.36)%2 else 8,cols=('#ffd23f','#e8442c'))
    elif u<.34:
        if u<.10: f=golpetazo(f,int(u*20))
        else: f=rayos(f,n,540,960,480,90,op=.9)
        chispas(c2,540,930,240,900,18,2,u=u/.34,w=26)
    elif corto is False and u>.3: pass
    if go and u>.03: onom(c2,'¡PUM!',560,430,330,esc=reb((u-.03)/.10)*(1-ent((u-.5)/.1)),n=n,rot=-8)
    if dia: letras(c2,dia,540,1500,150,esc=1.)
    return final(p.sobre(f),i,tono=(1.10,1.,.90) if not go else None)
s05.dur=1.5
# --- 6. día 1: la barra vacía
def s06(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E); te=sm(q/.5)*(1.+.5*sm((q-1.3)/.6)); T1=lambda s,a=1.:a*te*(math.sin(q*47+s)+.6*math.sin(q*71+s*2))
    L=pista([(0,dict(y=1.345,raiz=v3(0,.955,0),cab=(-4,0,0),boca='aprieta',cejas=(.1,1.),parp=.2,espalda=-4.,mira=(0,.4))),(.25,dict(y=1.31,raiz=v3(0,.90,0)),'ss'),(1.15,dict(y=1.93,raiz=v3(0,.965,0),cab=(-12,0,0),espalda=-7.),'ss'),(1.6,dict(y=1.97)),(2.0,dict(y=1.99,cab=(-14,0,0),boca='grita',cejas=(.6,.5),parp=.05)),(2.6,dict(y=1.97))])(q)
    y=L.pop('y'); x=.028*T1(0,.5); ro_=2.4*T1(3,.7); L['raiz']=L['raiz']+v3(.010*T1(1),.004*T1(2),0); an=.30
    for s,l in((1,'I'),(-1,'D')): L['mano'+l]=v3(s*an+x,y+s*an*math.sin(math.radians(ro_)),.10); L['codo'+l]=v3(s*.75,.9,.35); L['gi'+l]=(0,-14,0); L['pie'+l]=v3(s*.19,.075,.02); L['pi'+l]=(s*18.,0.); L['rod'+l]=v3(s*(.26-.13*abs(math.sin(q*21+s))*te),.5,.7)
    L.update(F1); L.update(rojo=.25+.65*sm(q/1.5),gordo=1.-0,tripa=(.006*T1(5),.004*T1(6),0),ladeo=1.5*T1(7,.8)); w=actor(E,L,R1,cinta=ROJO); cb,rb=en_punos(w,F1['mus']); barra(E,cb,(),rot=rb)
    # la abuela del fondo, tan tranquila
    v=.5-.5*math.cos(q*5.2); G=dict(gordo=.12,mus=.10,defi=0,cuello=.8,raiz=v3(0,.96,0),manoD=v3(-.34,1.42+.62*v,.08),codoD=v3(-.7,1.1,.1),brI=(22,-22,0,96),boca='mastica' if int(q*6)%2 else 'sonrisita',parp=.45,cejas=(.7,-.3),mira=(.7,0),cab=(0,24,0),punD='agarra'); gw=actor(E,G,dict(sup='camiseta',csup='#8d6fa0',manga=.5,inf='#4a4560',largo=.9,zap='#d8d2c4'),piel='clara',pelo='mono',cpelo='#c9c6c0',nombre='ab',sitio=(-.80,0,-1.25),rumbo=16,capa=1)
    m=gw['manoD'][:3,3]+v3(0,.05,.03); mancuerna(E,T(*m)@RY(8),'hierro',.13,capa=1)
    z=sm(t/2.6); c=camx(v3(.55-.10*z,.62,3.45-.35*z)+tem(t,.004+.006*te),(-.03,1.33,0),44,giro=2+1.2*math.sin(t*3)); f=pinta(E,c,telon('b1',.52,.47,1.12+.04*z,3.5,.84),n,luz=(-.45,.85,.5),contra=(.9,.3,-.4)); p=Papel(); c2=p.c; suda(c2,c,w['cab'],t,1,.075,.5,19,.25)
    if t>.55: x_,y_,_=pantalla(c,(0,1.72,.1)); onom(c2,'ÑÑÑGH…',760,1130,130,esc=reb((t-.55)/.15)*(1+.03*math.sin(t*50)),n=int(t*30),rot=-10,cols=('#f7ecd4','#f2b632'))
    letras(c2,'DÍA 1',540,265,200,esc=reb(t/.15),rot=-4)
    f=p.sobre(f)
    if t<.13: f=latigo(f,500*(1-t/.13)+3,90)
    return final(f,i)
s06.dur=2.6

# --- 7. los días pasan y el espejo no cambia
def azulejo(t,z=1.): return telon('b7',.5,.42,1.12*z,3.,.92)
def cuadro(f): # marco del espejo alrededor de la imagen
    E=Escena(); mats(E); g=E.grupo(); m=E.nm['madera']; a,b=.5,.8889; w=.058; c=camx((0,0,3.),(0,0,0),2*math.degrees(math.atan(.8889/3.))); [E.caja(g,m,0,(s*(a-w*.42),0,0),(w/2,b+.1,.03),.014,.006,capa=1) for s in(1,-1)]; [E.caja(g,m,0,(0,s*(b-w*.42),0),(a+.1,w/2,.03),.014,.006,capa=1) for s in(1,-1)]; return dibuja(E,c,luz=(-.4,.8,.6),n=0,ss=SS,linea=Q**.85,esc=1.)
_cu=[None]
def pon_marco(f):
    if _cu[0] is None: _cu[0]=cuadro(f)
    im=_cu[0]; return np.clip(f.astype(np.float32)*(1-im[...,3:])+im[...,:3],0,255).astype(np.uint8)
def espejo(t,i,dia,L,forma,ropa,cinta=ROJO,texto=None,tt=.55,fov=36,mira=(0,1.44,0),d=3.05,tono=None,extra=None,fx=None):
    n=int(t*15); E=Escena(); mats(E); L=dict(L); L.update(forma); L.setdefault('raiz',v3(0,.975,0)); w=actor(E,L,ropa,cinta=cinta); 
    if extra: extra(E,w)
    c=camx(v3(0,mira[1]+.03,d)+tem(t,.002),mira,fov); f=pinta(E,c,azulejo(t),n,luz=(-.5,.8,.6),contra=(.85,.3,-.4)); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); br=(np.clip(1-np.abs(((xx+yy*.55)/Q-560-30*t)/80),0,1)+np.clip(1-np.abs(((xx+yy*.55)/Q-770-30*t)/28),0,1))*.085; f=np.clip(f+br[...,None]*np.float32([235,240,225]),0,255).astype(np.uint8); f=pon_marco(f); p=Papel()
    if fx: fx(p.c,c,w)
    letras(p.c,dia,540,275,180,esc=reb(t/.13),rot=-4)
    if texto and t>tt: letras(p.c,texto,540,1390,150,esc=reb((t-tt)/.13),rot=-3,col='#ffcf4a')
    return final(p.sobre(f),i,tono=tono)
FL=lambda u,s=-1,am=1.:dict(m=v3(s*mix(.40,.37,u),mix(.95,1.62,u),mix(.10,.10,u)),c=v3(s*.85,mix(.9,1.34,u),.05))
def e7a(t,i): # día 1: saca bíceps… nada
    q=dos(t); u=reb((q-.08)/.24); g=q>.62; o=FL(u); te=tem(q,.006) if .3<q<.62 else 0
    L=dict(manoD=o['m']+te,codoD=o['c'],brI=(14,4,0,30),flex=(0,.4),cab=((-2,-30,-6) if not g else (10,-20,-4)),mira=(-.7,.1) if not g else (-.6,-.4),boca='aprieta' if .22<q<.62 else ('sonrisita' if not g else 'triste'),cejas=(.6,.4) if not g else (1.,-1.),parp=.2 if not g else .35,punI='abierta')
    return espejo(t,i,'DÍA 1',L,F1,R1,texto='Nada.',tt=.66)
def e7b(t,i): # día 12: se toca el bíceps y baila como un flan
    q=dos(t); a=0
    for tp in(.22,.44): u=q-tp; a+=math.exp(-u*6)*math.sin(u*34) if u>0 else 0
    k=max(math.exp(-((q-tp)/.05)**2) for tp in(.22,.44)); o=FL(1.); L=dict(manoD=o['m']+v3(.010*a,.006*a,0),codoD=o['c']+v3(0,.05*a,0),manoI=v3(-.27+.05*(1-k)+.0,1.24-.02*(1-k),.33),codoI=v3(.55,.95,.5),punI='senala',giI=(-60,10,0),flex=(0,.2+.25*a),cab=(6,-30,-5),mira=(-.7,-.3),boca='seria' if q<.55 else 'triste',cejas=(.9,-.3) if q<.55 else (1.1,-1.),parp=.25)
    return espejo(t,i,'DÍA 12',L,dict(gordo=.90,mus=.18,defi=0.),R1,texto='Nada.',tt=.58)
def e7c(t,i): # día 34: mete tripa… y se le escapa
    q=dos(t); s=sm((q-.05)/.16); r=q-.62; b=0 if r<0 else math.exp(-r*4.5)*math.cos(r*24); g=mix(.80,.30,s) if r<0 else .80+.26*b
    L=dict(gira=-62.,cab=(-4 if r<0 else 10,58,0),raiz=v3(0,.985 if r<0 else .965-.012*b,0),espalda=-7.*s if r<0 else 4.,pecho=-6.*s if r<0 else 2.,homI=(.5*s,-.5*s) if r<0 else (-.4,.3),homD=(.5*s,-.5*s) if r<0 else (-.4,.3),brI=(16,-14,0,44),brD=(16,-14,0,44),boca='llena' if r<0 else 'o',cejas=(1.,.3) if r<0 else (1.,-1.),mira=(.2,0) if r<0 else (.1,-.6),parp=.05 if r<0 else .35,ojos=1.15 if r<0 else 1.,tripa=(0,-.03*b*(r>0),.02*b*(r>0)))
    def fx(c,cam,w):
        if 0<=r<.4: x,y,_=pantalla(cam,(-.20,1.0,.2)); onom(c,'¡PLOF!',310,1130,190,esc=reb(r/.1),n=int(t*15),rot=-10); chispas(c,x-60,y,130,330,9,3,u=r/.4,a0=110,a1=250,w=14)
    return espejo(t,i,'DÍA 34',L,dict(gordo=g,mus=.26,defi=0.,rojo=.7*sm(q/.6) if r<0 else .25),R1,texto='Nada.',tt=.92,fx=fx)
def e7d(t,i): # día 60: ya ni se inmuta
    q=dos(t); L=dict(cab=(6+2*sm(q/.6),0,3),mira=(0,-.05),parp=.50,boca='seria',cejas=(.2,-.5),homI=(-.7,.5),homD=(-.7,.5),espalda=7.,brI=(6,4,0,14),brD=(6,4,0,14),punI='abierta',punD='abierta',ojos=.95); return espejo(t,i,'DÍA 60',L,dict(gordo=.62,mus=.34,defi=.05),R1,texto='NADA.',tt=.28)
def rep(k,t,i,F=None,ropa=None,dur=.3): # repeticiones relámpago sobre color plano
    q=t; n=int(t*30); E=Escena(); mats(E); u=.5-.5*math.cos(math.pi*cl(t/dur)*1.0); F=F or F1; ropa=ropa or R1; d=dict(F); d.update(boca='aprieta',cejas=(-.1,1.2),parp=.22,rojo=.45)
    if k=='curl':
        d.update(raiz=v3(0,.98,0),manoD=v3(-.27,mix(.98,1.44,u),mix(.30,.26,u)),codoD=v3(-.32,1.05,-.4),giD=(0,-20,0),brI=(12,14,0,30),cab=(8,-10,0),flex=(0,u)); w=actor(E,d,ropa,cinta=ROJO); m=w['manoD']; mancuerna(E,T(*(m@np.r_[0,.05,.03,1])[:3])@RZ(6),'hierro',.075); c=camx((-1.35,1.28,1.75),(-.10,1.32,.05),36,giro=-6); bg=degr('#c4432f','#5a1419'); ang=78
    elif k=='flex':
        d.update(raiz=v3(0,mix(.30,.50,u),-.05),incl=mix(84,76,u),manoI=v3(.30,.09,.52),manoD=v3(-.30,.09,.52),codoI=v3(.75,.55,.2),codoD=v3(-.75,.55,.2),punI='abierta',punD='abierta',giI=np.array(RX(90)),giD=np.array(RX(90)),pieI=v3(.09,.10,-.86),pieD=v3(-.09,.10,-.86),piI=(0,70),piD=(0,70),rodI=v3(.1,-.4,-.4),rodD=v3(-.1,-.4,-.4),cab=(-52,0,0)); suelo(E); w=actor(E,d,ropa,cinta=ROJO); c=camx((1.25,.42,2.05),(.02,.42,.32),46,giro=5); bg=degr('#d59a2c','#5e3410'); ang=90
    else:
        y=mix(.56,.95,u); d.update(raiz=v3(0,y,-.10*(1-u)),incl=34*(1-u),espalda=-6,manoI=v3(.34,y+.52,.02),manoD=v3(-.34,y+.52,.02),codoI=v3(.6,y+.1,-.3),codoD=v3(-.6,y+.1,-.3),pieI=v3(.22,.075,.05),pieD=v3(-.22,.075,.05),piI=(24,0),piD=(-24,0),rodI=v3(.6,.5,.9),rodD=v3(-.6,.5,.9),cab=(-16*(1-u),0,0)); suelo(E); w=actor(E,d,ropa,cinta=ROJO); barra(E,(0,y+.545,-.07),(('rojo',.225),)); c=camx((.75,.45,3.1),(0,1.02,0),42,giro=-5); bg=degr('#2f8f8a','#0f3338'); ang=90
    f=pinta(E,c,bg,n,luz=(-.45,.85,.5),contra=(.9,.3,-.35)); f=rayas(f,i,ang,46,op=.75,largo=(260,900),gr=(3,12)); p=Papel(); suda(p.c,c,w['cab'],t+.4,3,.06,.4,22); return final(p.sobre(f),i)
CO7=[(1.12,e7a),(.34,lambda t,i:s05(t+.0,i,'5:30',True,.17)),(.30,lambda t,i:rep('curl',t,i,dict(F1,gordo=.95))),(.98,e7b),(.30,lambda t,i:s05(t,i,'5:30',True,.15)),(.28,lambda t,i:rep('sent',t,i,dict(F1,gordo=.85,mus=.2),dur=.28)),(1.26,e7c),(.27,lambda t,i:s05(t,i,'5:30',True,.12)),(.24,lambda t,i:rep('flex',t,i,dict(F1,gordo=.72,mus=.28),dur=.24)),(.20,lambda t,i:s05(t,i,'5:30',True,.08)),(.20,lambda t,i:rep('curl',t,i,dict(F1,gordo=.66,mus=.3),dur=.2)),(.82,e7d)]
def s07(t,i):
    a=0
    for d,f in CO7:
        if t<a+d or f is CO7[-1][1]: return f(max(0,t-a),i)
        a+=d
s07.dur=sum(d for d,_ in CO7)
