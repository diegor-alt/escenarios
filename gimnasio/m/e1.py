# e1.py: gancho, hace un año, el saludo que nadie devuelve y el espejo de casa
from estudio import *
TIT=True # rótulo «HACE UN AÑO» del primer vídeo
def refleja(d): # la misma postura vista en un espejo
    o={}
    for k,v in d.items():
        if k in('gira','lado','torsion','ladeo'): o[k]=-v
        elif k=='cab': o[k]=(v[0],-v[1],-v[2])
        elif k=='cue': o[k]=(v[0],-v[1])
        elif k=='mira': o[k]=(-v[0],v[1])
        elif k in('raiz','tripa'): o[k]=(-v[0],v[1],v[2])
        elif k=='flex': o[k]=(v[1],v[0])
        elif k in('piI','piD'): o['pi'+('D' if k=='piI' else 'I')]=(-v[0],v[1])
        elif k[:-1] in('mano','codo','pie','rod') and v is not None: o[k[:-1]+('D' if k[-1]=='I' else 'I')]=(-v[0],v[1],v[2])
        elif k[-1] in 'ID' and k[:-1] in('mano','codo','pie','rod','br','hom','pun','gi'): o[k[:-1]+('D' if k[-1]=='I' else 'I')]=v
        else: o[k]=v
    return o
def mascara(cam,pts): m=np.zeros((H,W),np.uint8); q=[pantalla(cam,p)[:2] for p in pts]; cv2.fillPoly(m,[np.int32(np.array(q)*Q*16)],255,cv2.LINE_AA,4); return m
def marco(E,x,y0,y1,z,an,gr=.045,m='madera',capa=1): # marco de espejo en el plano z
    mats(E); g=E.grupo(); M=E.nm[m]; [E.caja(g,M,0,(x+s*(an/2+gr/2),(y0+y1)/2,z),(gr/2,(y1-y0)/2+gr,.030),.012,.004,capa=capa) for s in(1,-1)]; [E.caja(g,M,0,(x,y,z),(an/2+gr,gr/2,.030),.012,.004,capa=capa) for y in(y0-gr/2,y1+gr/2)]
def donut(E,h,c,R_=.052,cara=None,capa=3,rot=None): # rosquilla con glaseado
    a=E.material('masa',luz='#d99a4e',medio='#b87634',sombra='#6e3f1a',hondo='#3a1f0c',brillo='#ffd79a',plumas=.3,tex=.12,bri=.4,brt=.95,rim=.6,clase=820); b=E.material('glas',luz='#f08bb0',medio='#cf5f8b',sombra='#8a3560',hondo='#4a1a34',brillo='#ffe0ee',plumas=.2,tex=.05,bri=.9,brt=.93,rim=.7,clase=821); q=T(*c) if rot is None else T(*c)@rot
    E.prim(4,E.grupo(),a,h,q,(R_,.026,math.sin(math.pi),math.cos(math.pi),1.),0,capa=capa); E.prim(4,E.grupo(),b,h,q@T(0,0,.0065),(R_,.0245,math.sin(math.pi),math.cos(math.pi),1.),0,capa=capa)
    R=random.Random(3)
    for i in range(16): an=R.uniform(0,2*math.pi); rr=R_+R.uniform(-.013,.013); mc=E.material('chis%d'%(i%3),luz=('#ffd23f','#5ec2e8','#f7ecd4')[i%3],medio=('#e0a52a','#3f94c0','#d9c9a6')[i%3],sombra='#5a3a2a',hondo='#2a1a14',plumas=0,tex=0,rim=0,clase=822); E.cono(E.grupo(),mc,h,(q@np.r_[rr*math.cos(an),rr*math.sin(an),.030,1])[:3],(q@np.r_[rr*math.cos(an)+.008*math.cos(i),rr*math.sin(an)+.008*math.sin(i),.030,1])[:3],.0026,.0026,0,capa=1)
# gente de alrededor
AM=[dict(ropa=dict(sup='ajustada',csup='#2f6f6a',manga=.35,inf='#23262e',zap='#d8d2c4'),piel='oscura',pelo='cepillo',cpelo='#120e10',nombre='a1'),
    dict(ropa=dict(sup='tirantes',csup='#d8a23a',inf='#2a2d36',zap='#c9c4b8'),piel='clara',pelo='mono',cpelo='#7a3b1c',nombre='a2'),
    dict(ropa=dict(sup='camiseta',csup='#c7bfae',manga=.45,inf='#4a3a30',zap='#8a5a3a'),piel='oliva',pelo='tupe',cpelo='#2a1a12',nombre='a3'),
    dict(ropa=dict(sup='camiseta',csup='#7a3f52',manga=.5,inf='#2c3440',zap='#c9c4b8'),piel='clara',pelo='largo',cpelo='#c98a3a',nombre='a4')]
FA=[dict(gordo=.0,mus=.55,defi=.3),dict(gordo=0.,mus=.18,defi=.15,cuello=1.1),dict(gordo=.10,mus=.30,defi=.1),dict(gordo=.0,mus=.10,defi=.05,cuello=1.08)]
def amigo(E,i,d,barba=None,**k): a=AM[i]; c=dict(d); c.setdefault('boca','sonrisita'); 
def gente(E,i,d,**k):
    a=AM[i]; q=dict(FA[i]); q.update(d); 
    if i==0: q.setdefault('barba',1.)
    return actor(E,q,a['ropa'],piel=a['piel'],pelo=a['pelo'],cpelo=a['cpelo'],nombre=a['nombre'],**k)
# --- 1. gancho: dominada de espaldas, todos miran, se gira y sonríe
def s01(t,i):
    q=dos(t); n=int(t*15); B=2.50; E=Escena(); suelo(E); S=E.material
    L=pista([(0,dict(raiz=v3(0,1.60,-.02),espalda=-4.,cab=(-6,0,0),gira=0.,torsion=0.,mz=0.,boca='aprieta',homI=(1,0),homD=(1,0),flex=(.5,.5))),(.05,{}),(.42,dict(raiz=v3(0,1.93,-.07),espalda=-13.,cab=(-16,0,0),homI=(-.5,-.7),homD=(-.5,-.7),flex=(1,1)),'reb'),(1.02,dict(raiz=v3(0,1.915,-.07),espalda=-12.,cab=(-14,0,0)),'lin'),(1.24,dict(raiz=v3(0,.99,0),espalda=0.,cab=(4,0,0),homI=(0,0),homD=(0,0)),'ent'),(1.34,dict(raiz=v3(0,.80,0),espalda=16.,cab=(14,0,0)),'sal'),(1.62,dict(raiz=v3(0,.985,0),espalda=-2.,cab=(0,0,0),torsion=0.,gira=0.,boca='sonrisita'),'reb'),(1.70,dict(torsion=0.,gira=0.)),(1.98,dict(torsion=-34.,gira=-26.,cab=(-3,-72,0),boca='sonrisa'),'reb'),(3.2,dict(torsion=-36.,gira=-28.,cab=(-3,-74,0)))])(q)
    L.pop('mz'); aire=q<1.12; te=tem(q,.006) if .42<q<1.02 else 0; L['raiz']=np.asarray(L['raiz'])+te; r=L['raiz']
    if aire:
        for s,l in((1,'I'),(-1,'D')): L['mano'+l]=v3(s*.44,B-.075,.0); L['codo'+l]=v3(s*1.1,1.5,-.12); L['pie'+l]=v3(s*.055,r[1]-.80,-.24-.03*s); L['rod'+l]=v3(s*.12,r[1]-.4,.6); L['pi'+l]=(0.,48.); L['gi'+l]=(0,-28,0)
    else:
        u=reb((q-1.30)/.3); ab=mix(34,17,u)
        for s,l in((1,'I'),(-1,'D')): L['br'+l]=(ab,mix(20,-6,u),8,mix(48,30,u)); L['pie'+l]=v3(s*.155,.075,.0); L['pi'+l]=(s*16.,0.)
        if q<1.24: v=ent((q-1.0)/.24); [L.__setitem__('pie'+l,v3(s*.10,max(.075,r[1]-.88),-.03)) for s,l in((1,'I'),(-1,'D'))]; [L.__setitem__('br'+l,(120-60*v,10,0,30)) for l in 'ID']
    L.update(F4); L.update(cejas=(.25,.55),parp=.36,mira=(-.35,.05)); w=actor(E,L,R4,cinta=ROJO,rumbo=180)
    S=mats(E); M=E.nm; E.cono(E.grupo(),M['acero'],0,(-1.5,B,0),(1.5,B,0),.019,.019,0,capa=3); [E.caja(E.grupo(),M['hierro'],0,(s*.98,1.3,-.02),(.045,1.32,.045),.008,capa=3) for s in(1,-1)]
    a=sm((q-.30)/.25); b=sm((q-1.3)/.2)
    for j,(x,z,ru_) in enumerate(((-.66,-1.55,16),(.70,-1.75,-18),(-.05,-2.6,0))):
        o=dict(ojos=1.+.75*a,cejas=(1.*a,-.3),boca='o' if q<.55 else 'abierta',mira=((.35 if x<0 else -.35)*(x!=0),mix(.5,-.1,b)),parp=.02,cab=(mix(-16,-2,b),0,4*math.sin(q*3+j)),brI=(12,20+60*a*(j==1),0,40+70*a*(j==1)),brD=(12,20+60*a*(j==0),0,40+75*a*(j==0)),punI='abierta',punD='abierta',raiz=v3(0,.98+.012*math.sin(q*5+j),0)); gente(E,(0,1,2)[j],o,sitio=(x,0,z),rumbo=ru_,capa=1)
    k=sm((t-1.0)/.34); g=ent(max(0,t-2.45)/.35,2); ojo=v3(.42-.2*k,1.42+.10*k,2.55-.45*k-.10*t); mir=v3(0,mix(2.02,1.46,k)+.05*(1-k)*math.sin(t*2),0); tr=max(0,1-(t-1.24)/.35)*(t>1.24); fz=max(0,1-(t-.3)/.3)*(t>.3)
    c=camx(ojo+tem(t,.018*tr+.012*fz),mir+tem(t,.03*tr+.010*fz,5),47-3*k,giro=-3+3*k+1.2*tr*ru(t*30))
    f=pinta(E,c,telon('b1',.46+.03*k,.40+.05*k,1.22-.05*k,4,.86),n,luz=(-.45,.9,.5),contra=(.9,.35,-.35))
    if t<.42: f=rayas(f,i,90,int(60*(1-t/.42))+10,op=.8,largo=(300,900),gr=(3,12))
    p=Papel(); c2=p.c
    if t>2.02: x,y,_=pantalla(c,(w['cab']@np.r_[-.035,.045,.10,1])[:3]); u=(t-2.02)/.40; destello(c2,x+20,y+24,56*math.sin(math.pi*cl(u)),rot=u*40)
    e=reb(t/.18+.35); e2=reb((t-.30)/.2); letras(c2,'Hace un año',540,1215,128,esc=e,rot=-3,col=CREMA); letras(c2,'nadie me hablaba.',540,1355,108,esc=e2,rot=-2,col='#ffcf4a'); f=p.sobre(f)
    if t>2.45: f=latigo(f,20+520*g,0)
    return final(f,i)
s01.dur=2.8
# --- 2. hace un año: comentarios y dedos en la barriga
def s02(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E); PK=((1.02,-1),(1.72,1),(2.44,-1)); tr=v3(0,0,0); em=0.
    for tp,s in PK:
        if q>=tp-.001: u=q-tp; a=math.exp(-u*4.6)*math.cos(u*25); tr=tr+v3(-s*.050*a,.018*a,-.050*a); em+=-s*7*math.exp(-u*5)*math.cos(u*13)
    L=pista([(0,dict(cab=(4,6,3),boca='llena',cejas=(.5,-.5),mira=(0,0),parp=.45,espalda=2.,brD=(15,45,-35,122),brI=(16,12,0,34))),(.95,dict(cab=(4,2,0),boca='llena',mira=(0,0),cejas=(.5,-.5))),(1.04,dict(cab=(0,-26,-4),boca='o',mira=(-.7,0),cejas=(1.2,-.6),parp=.05),'sal'),(1.70,dict(cab=(2,-20,-4),boca='triste',mira=(-.6,-.1),cejas=(.9,-.9),parp=.25)),(1.80,dict(cab=(0,26,4),mira=(.7,0),cejas=(1.2,-.9),parp=.05),'sal'),(2.42,dict(cab=(6,16,2),mira=(.5,-.3),brD=(15,45,-35,120))),(2.60,dict(cab=(12,-10,-2),boca='triste',mira=(-.3,-.7),cejas=(1.1,-1.1),parp=.40,brD=(15,42,-32,108)),'sal'),(3.05,dict(cab=(20,0,0),mira=(0,-.9),parp=.52,espalda=9.,brD=(14,14,-4,42),homI=(-.4,.4),homD=(-.4,.4))),(3.9,dict(cab=(22,0,0),espalda=10.))])(q)
    L.update(F1); L.update(tripa=tr,ladeo=em,raiz=v3(em*.003,.975+.006*math.sin(q*9)*(q<1),0),punD='agarra',punI='abierta'); w=actor(E,L,R1,parpadeo=(.5,2.2,3.4),t=q)
    hm=E.hueso(w['manoD']); 
    hp_=(w['manoD']@np.r_[0,.085,.030,1])[:3]+v3(.012,.022,.030)
    if q<2.92: donut(E,0,hp_,rot=RY(-14)@RX(12),capa=3)
    else: u=q-2.92; donut(E,0,(-.24-.10*u,max(.03,.95-4.9*u*u) if u<.43 else .03+abs(math.sin((u-.43)*9))*.09*math.exp(-(u-.43)*4),.42+.12*u),rot=RX(-90*cl(u/.4))@RZ(400*u),capa=3)
    for j,(tp,s) in enumerate(PK): # quien señala
        u=q-tp; en=sal((u+.42)/.30)-.0; fu=ent((q-(3.12+.10*j))/.36) if j<3 else 0; x=s*(1.35-.78*en+.95*fu); z=(-.20,-.24,-.12)[j]
        if j==0: x+=s*.95*sm((q-2.02)/.3)
        if u<-.45 or fu>=1: continue
        g=(2,0,3)[j]; pun=v3(s*.215,1.065,.215+.02*(j==2)); at=v3(s*.44,1.16,.32); k=mix(0,1,ent((u+.10)/.10)) if u<0 else 1-.55*sm((u-.06)/.22)+.22*math.sin(u*9)*math.exp(-u*2); d=at+(pun-at)*k
        l='I' if s<0 else 'D'; o=dict(boca='abierta' if int(q*7+j)%2 else 'seria',cejas=(.5,.5),mira=(0,-.3),parp=.25,cab=(6,(-12 if s>0 else 12),(7 if s>0 else -7)*math.sin(q*6)),espalda=10.,torsion=(-10 if s>0 else 10),mundo=1,raiz=v3(0,.98,0)); o['mano'+l]=d-v3(s*-.13,0,0)*1.0; o['codo'+l]=v3(x,.7,z+.1); o['pun'+l]='senala'; o['br'+('D' if l=='I' else 'I')]=(24,-20,0,95)
        gente(E,g,o,sitio=(x,0,z),rumbo=(40 if s<0 else -40),capa=3)
    z=sm(t/3.9); c=camx(v3(0,1.36,3.72-.30*z)+tem(t,.004),(0,1.32-.02*z,0),39-1.5*z); f=pinta(E,c,telon('b4',.5,.56,1.08+.03*z,3.5,.80),n,luz=(-.4,.85,.6),contra=(.9,.3,-.4))
    p=Papel(); c2=p.c
    for j,(tp,s) in enumerate(PK):
        u=t-tp
        if 0<=u<.3: x,y,_=pantalla(c,(s*.24,1.06,.26)); chispas(c2,x,y,30,150,9,j,u=u/.3,w=11)
    B=((.98,2.12,'Deberías ir\nal gym…',290,400,(-20,190)),(1.70,3.0,'¿Otra vez\ncomiendo?',790,400,(20,190)),(2.42,3.50,'Estás más\ngordo, ¿no?',290,400,(-20,190)))
    for tp,tf,s,x,y,co in B:
        if t>=tp: bocata(c2,s,x,y+3*math.sin(t*5),78,co,esc=reb((t-tp)/.16)*(1-ent((t-tf)/.12)),rot=-3+2*(x>540),n=n,sem=x)
    if t<1.2 and TIT: letras(c2,'HACE UN AÑO',540,330,150,esc=reb(t/.16+.2)*(1-ent((t-.82)/.15)),rot=-4)
    f=p.sobre(f)
    if t<.16: f=latigo(f,520*(1-t/.16)**2+3,0)
    return final(f,i)
s02.dur=3.7

# --- 3. levanta la mano y nadie se la choca
def s03(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E)
    xa=mix(-1.75,1.06,cl(q/1.42)); xa=xa if q<1.42 else 1.06+.10*(1-math.exp(-(q-1.42)*6)); f=(xa+1.75)/1.08; para=sm((q-1.36)/.12)
    A=anda(f+.1,A=.27*(1-.8*para),br=24); su=sm((q-.55)/.30); g=math.exp(-max(0,q-1.45)*7)*(q>1.45)
    A.update(manoD=v3(mix(xa+.15,1.50,cl((q-1.05)/.38))+.0*g,mix(1.15,1.80,su)-.03*g,.40),codoD=v3(xa-.1,.9,1.2),punD='abierta',mundo=1,boca='sonrisa',cejas=(.8,-.1),mira=(.2,.1),parp=.15,cab=(-4,12*(q>.3),0))
    gente(E,0,A,sitio=(xa,0,.44),rumbo=90,capa=3)
    B=dict(raiz=v3(0,.98-.02*g,0),boca='sonrisa' if q>.7 else 'sonrisita',cejas=(.7,0),parp=.15,cab=(-4,-14,0),manoI=v3(1.56,mix(1.1,1.80,sm((q-.8)/.35))-.03*g,.36),codoI=v3(1.9,.9,1.2),punI='abierta',mundo=1,brD=(10,0,0,24),pieI=v3(.13,.075,.16),pieD=v3(-.13,.075,-.12)); gente(E,2,B,sitio=(1.95,0,.30),rumbo=-90,capa=3)
    L=pista([(0,dict(manoD=v3(-.30,1.05,.20),boca='sonrisita',cejas=(.5,-.2),cab=(0,-22,0),mira=(-.6,0),parp=.2,raiz=v3(0,.975,0),brI=(16,8,0,28),espalda=0.,homD=(0,0))),(.12,dict(manoD=v3(-.32,1.0,.2))),(.42,dict(manoD=v3(-.44,1.62,.24),boca='sonrisa',cejas=(1.,-.2),raiz=v3(0,.985,0),homD=(.6,.2),cab=(-6,-26,-4)),'reb'),(.95,dict(cab=(-6,-20,-4),mira=(-.6,0))),(1.28,dict(cab=(-3,34,4),mira=(.8,0),boca='sonrisita',cejas=(1.2,-.4),parp=.05)),(1.95,dict(cab=(-3,34,4),mira=(.8,0),manoD=v3(-.44,1.62,.24),boca='o',cejas=(1.2,-.6),homD=(.6,.2),parp=.05)),(2.25,dict(cab=(0,-24,-3),mira=(-.7,.2),boca='seria',cejas=(1.,-.7),parp=.20)),(2.50,dict(manoD=v3(-.44,1.60,.24),cab=(2,-20,-3),boca='triste')),(3.05,dict(manoD=v3(-.37,1.02,.16),cab=(18,-4,0),mira=(0,-.8),parp=.5,cejas=(1.,-1.1),espalda=9.,homD=(-.5,.4),raiz=v3(0,.968,0)),'ss'),(3.4,dict(cab=(20,-2,0)))])(q)
    L.update(F1); L.update(punD='abierta',punI='abierta',codoD=v3(-.72,.95,.0),giD=(0,-12,0)); w=actor(E,L,R1,parpadeo=(2.38,),t=q,rumbo=-8,capa=3)
    va=sm((t-.80)/.62)*(1-sal((t-1.88)/.24,2)); vu=sal((t-1.88)/.30,2); x=mix(-.10,1.46,va)*(1-0*vu); d=mix(3.95,2.75,vu)-.10*sm((t-2.1)/1.2); c=camx(v3(x*1.0-.02,1.36+.05*vu,d)+tem(t,.004+.02*g),(x-.04*vu,1.30+.10*vu,0),39,giro=-1.5*va+1.5*vu*0)
    bl=(math.exp(-((t-1.98)/.055)**2)); f=pinta(E,c,telon('b4',.42+.16*va,.56,1.12+.05*vu,3.5,.80),n,luz=(-.4,.85,.6),contra=(.9,.3,-.4)); p=Papel(); c2=p.c
    if 1.45<=t<1.85: u=(t-1.45)/.4; X,Y,_=pantalla(c,(1.53,1.86,.38)); estrella(c2,X,Y,210*reb(u*3.2+.2)*(1-ent((u-.6)/.4)),n,puntas=12) if u<.98 else None
    f=p.sobre(f); p=Papel(); c2=p.c
    if 1.45<=t<1.95: X,Y,_=pantalla(c,(1.53,1.86,.38)); onom(c2,'¡CHOCA!',X,max(330,Y-300),170,esc=reb((t-1.45)/.14),n=n)
    if t>2.45: # hoja seca que cae
        u=(t-2.45); X=860-60*math.sin(u*5)-40*u; Y=330+620*u; c2.save(); c2.translate(X,Y); c2.rotate(50*math.sin(u*5)); q_=skia.Path(); q_.moveTo(0,-34); q_.quadTo(26,-8,0,36); q_.quadTo(-26,-8,0,-34); c2.drawPath(q_,pin('#c0673a')); c2.drawPath(q_,pin(TINTA,255,5)); c2.drawLine(0,-30,0,48,pin(TINTA,255,4)); c2.restore()
    f=p.sobre(f)
    if bl>.04: f=latigo(f,420*bl,0)
    return final(f,i,tono=(1.,1.-.05*vu,1.-.08*vu))
s03.dur=3.4
# --- 4. el espejo de casa y la cinta roja
def s04(t,i):
    q=dos(t); n=int(t*15)
    if t<1.75:
        a=0.; 
        for tp in(.55,.98): u=q-tp; a+=math.exp(-u*5.2)*math.sin(u*26) if u>0 else 0
        pe=sm((q-.30)/.2)*(1-0*q); ti=.5+.5*math.sin(min(1,cl((q-.5)/.9))*math.pi*4-1.57)
        L=dict(raiz=v3(0,.972,0),cab=(17,2,0),mira=(0,-.85),parp=.42,boca='triste',cejas=(1.,-1.1),espalda=6.,tripa=(.010*a,.020*a+.012*ti*pe,.020*ti*pe),manoI=v3(mix(.36,.215,pe),mix(.80,1.03,pe)+.016*ti*pe,mix(.05,.215,pe)+.02*ti*pe),manoD=v3(mix(-.36,-.215,pe),mix(.80,1.03,pe)+.016*ti*pe,mix(.05,.215,pe)+.02*ti*pe),codoI=v3(.8,1.0,-.2),codoD=v3(-.8,1.0,-.2),punI='agarra',punD='agarra',giI=(-40,10,0),giD=(-40,10,0)); L.update(F1)
        ro=dict(R1); ro.update(sup=None); sx,sz,mx_=.52,.92,.17; z=sm(t/1.75); c=camx(v3(-.62+.06*z,1.62,2.80-.25*z)+tem(t,.004),(.43-.05*z,1.24,-.1),37,giro=-1.5)
        E=Escena(); mats(E); actor(E,refleja(L),ro,sitio=(sx,0,-sz),rumbo=6,parpadeo=(.85,),t=q); mb=degr('#3f6f70','#142c31','n',.45); m=pinta(E,c,mb,n,luz=(.5,.75,.5),contra=(-.85,.3,-.4),centro=(sx,1,-sz)); m=np.clip(m*np.float32([1.02,.97,.90]),0,255).astype(np.uint8)
        y0,y1,an=.22,2.06,.92; k=mascara(c,[(mx_+s*an/2,y,0) for s,y in((-1,y0),(1,y0),(1,y1),(-1,y1))]).astype(np.float32)[...,None]/255; f=telon('b2',.42,.50,1.15,3.,.62); f=(f*(1-k)+m*k)
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); br=np.clip(1-np.abs(((xx+yy*.55)/Q-820-60*z)/70),0,1)*.10+np.clip(1-np.abs(((xx+yy*.55)/Q-1010-60*z)/26),0,1)*.10; f=np.clip(f+br[...,None]*k*np.float32([235,240,225]),0,255).astype(np.uint8)
        E=Escena(); marco(E,mx_,y0,y1,0,an,.06); actor(E,L,ro,sitio=(sx,0,sz),rumbo=174); f=pinta(E,c,f,n,luz=(-.55,.75,.35),contra=(.85,.35,.1),centro=(sx,1,sz)); p=Papel(); c2=p.c
        for tp in(.55,.98):
            u=(t-tp)/.34
            if 0<=u<1: x,y,_=pantalla(c,(sx,1.0,-sz+.33)); [c2.drawArc(skia.Rect.MakeXYWH(x-s_*(150+70*u)-(90 if s_<0 else 0)*0-60,y-120,120,240),-50 if s_<0 else 130,100,False,pin(CREMA,255*(1-u),9)) for s_ in(1,-1)]
        return final(p.sobre(f),i,tono=(1.04,.98,.93))
    r=q-1.75; E=Escena(); mats(E); ba=q>=2.62; te=.0035 if r>.55 else 0
    L=pista([(0,dict(cab=(16,0,0),mira=(0,-.9),parp=.55,boca='triste',cejas=(1.,-1.1),espalda=5.)),(.36,dict(cab=(15,0,0),mira=(0,-.9),parp=.55,cejas=(1.,-1.1))),(.50,dict(cab=(20,0,0),parp=.97,cejas=(-.2,.6),boca='seria')),(.64,dict(cab=(-1,0,0),parp=.16,mira=(0,.05),cejas=(-.35,1.25),boca='seria',espalda=0.),'reb'),(.86,dict(boca='aprieta')),(1.95,dict(cab=(-3,0,0)))])(r); L['raiz']=v3(0,.985,0)+tem(q,te)
    u=sm((r-.52)/.24); v=reb((r-.86)/.13); s_=1
    for s,l in((1,'I'),(-1,'D')): L['mano'+l]=v3(s*(mix(.42,.155,u) if r<.86 else mix(.155,.30,v)),mix(1.05,1.70,u)+(.0 if r<.86 else .02*v),mix(.2,.13,u)-(0 if r<.86 else .10*v)); L['codo'+l]=v3(s*1.0,1.35,.1); L['pun'+l]='agarra'; L['gi'+l]=(-50,0,0)
    L.update(F1); L['cue']=(-4,0); w=actor(E,L,dict(R1),cinta=ROJO if ba else None)
    if .55<r<.90: # la cinta tensa entre las manos
        S=E.material; mc=S('cintaS',luz=ROJO,medio='#9a2220',sombra='#4e0f14',hondo='#25060a',plumas=.5,tex=.1,clase=906); a_,b_=w['munecaI']+v3(-.02,.05,.045),w['munecaD']+v3(.02,.05,.045); g=E.grupo(); E.caja(g,mc,0,(a_+b_)/2,(np.linalg.norm(a_-b_)/2,.0165,.004),.003,capa=3)
    z=sal(cl((r-.60)/.25)); im=max(0,1-(t-2.62)/.4)*(t>2.62); c=camx(v3(0,1.50-.10*z,2.25-.36*z-.10*sm((r-1)/.9))+tem(t,.012*im),(0,1.555-.01*z,0),30-2*z,giro=-3*z*0+1.4*im*ru(t*33)); f=pinta(E,c,telon('b2',.60,.40,1.5,5.,.60-.10*z),n,luz=(-.45,.8,.55),contra=(.85,.3,-.4))
    if ba and q<2.62+.0667*2: f=golpetazo(f,int((q-2.62)*15+.5))
    elif ba: f=rayos(f,n,540,860,600+120*sm((t-2.7)/.5),110,op=.95,sem=4)
    p=Papel()
    if t>2.80: letras(p.c,'SE ACABÓ.',540,1330,190,esc=reb((t-2.80)/.15),rot=-4,col='#ffcf4a')
    return final(p.sobre(f),i)
s04.dur=3.75
