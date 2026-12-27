# h2.py: historia, parte 2 «Te elijo a ti»
from h1 import *
F120=dict(F2,gordo=.06,mus=.74,defi=.5); FM=dict(gordo=.05,mus=1.05,defi=.75)
def camtapa(E,w,sub=0.): # la camiseta a medio meter, tapando la cabeza
    mt=tela(E.material,ONIX); cb=w['cab']; g=E.grupo(); A=dict(capa=3); C0=(cb@np.r_[0,.10-sub,0,1])[:3]
    for s,l in((1,'I'),(-1,'D')): m_=w['mano'+l][:3,3]; E.cono(g,mt,0,C0+v3(s*.05,-.02,0),C0*.35+m_*.65,.150,.085,.06,mus=430+s,de=.6,**A)
    E.elip(g,mt,0,C0+v3(0,.02,.015),(.165,.175,.165),.05,**A); E.tubo(g,mt,0,C0+v3(0,-.22,.01),C0+v3(0,.0,.0),.205,.160,.012,.05,ez=.9,**A); E.calco(g,E.hueso(T(*(C0+v3(0,-.02,.15)))),(0,0,0),(.070,.070,.12),E.textura('gs'+AZGS,gs(AZGS)),cara=.1)
def amor(c2,x,y,r,op=1.,rot=0.): # corazón entero
    c2.save(); c2.translate(x,y); c2.rotate(rot); pa=skia.Path(); pa.moveTo(0,r*.95)
    pa.cubicTo(r*1.35,r*.10,r*1.10,-r*.95,r*.48,-r*.88); pa.cubicTo(r*.18,-r*.86,r*.04,-r*.62,0,-r*.42); pa.cubicTo(-r*.04,-r*.62,-r*.18,-r*.86,-r*.48,-r*.88); pa.cubicTo(-r*1.10,-r*.95,-r*1.35,r*.10,0,r*.95); pa.close()
    c2.drawPath(pa,pin('#e0332d',255*op)); c2.drawPath(pa,pin(TINTA,255*op,max(5,r*.13))); q_=skia.Path(); q_.moveTo(r*.42,-r*.62); q_.quadTo(r*.80,-r*.58,r*.80,-r*.18); c2.drawPath(q_,pin('#ffb0a0',235*op,r*.12)); c2.restore()
def amores(c2,t,t0,x,y,n=5,sem=0,alto=330,tam=34): # corazones que suben
    R=random.Random(sem)
    for j in range(n):
        a,b,g,v=t0+j*.16+R.random()*.08,R.uniform(-1,1),R.uniform(.7,1.25),R.uniform(.8,1.2); u=(t-a)/1.25
        if 0<u<1: amor(c2,x+b*110+18*math.sin(t*5+j),y-alto*v*sal(u,2),tam*g*reb(u*5),1-ent((u-.72)/.28),14*math.sin(t*4+j*2))
CAD=lambda s,y=1.02,z=.05:v3(s*.285,y,z)
JAR=dict(manoI=CAD(1),manoD=CAD(-1),codoI=v3(.85,1.12,-.12),codoD=v3(-.85,1.12,-.12),punI='puno',punD='puno') # brazos en jarras
def q1(t,i):
    q=dos(t); n=int(t*15); E=Escena(); mats(E)
    if t<1.0:
        ti=.5+.5*math.sin(q*17); L=dict(F120); L.update(raiz=v3(0,.98,0)+tem(q,.005),espalda=-3+3*math.sin(q*17),ladeo=6*math.sin(q*8.5),brI=(158-6*ti,10,0,34+18*ti),brD=(158+6*ti,10,0,52-18*ti),punI='abierta',punD='abierta',cab=(10,0,8*math.sin(q*8.5)),boca='aprieta',parp=.9); w=el(E,L,dict(VIEJA,sup=None),F120); camtapa(E,w)
        c=camx(v3(0,1.62,2.25-.20*t)+tem(t,.007),(0,1.66,0),40); f=pinta(E,c,degr('#7a2f22','#24100f'),n,luz=(-.45,.8,.6),contra=(.9,.35,-.35)); p=Papel(); c2=p.c; suda(c2,c,w['cab'],t,2,.12,.45,17); rotulo(c2,'PARTE 2',540,150,84,t,-.2,.95,col='#ffcf4a'); rotulo(c2,'¿Me cabe?',540,310,170,t,-.1,.95); return final(p.sobre(f),i)
    r=q-1.0; k=r>=1.55
    if not k: # ¡me cabe!
        u=reb(r/.28); L=dict(F120); L.update(raiz=v3(0,.98-.02*(1-u),0),cab=(mix(16,-5,u),0,0),boca='sonrisa' if r>.1 else 'aprieta',cejas=(.9,.1),parp=.10,ojos=1.08); a=sm(r/.30); L.update({k_:v for k_,v in JAR.items()} if r>.30 else dict(brI=(mix(140,40,a),10,0,mix(30,70,a)),brD=(mix(140,40,a),10,0,mix(30,70,a)),punI='puno',punD='puno')); w=el(E,L,VENG,F120,cinta=ROJO,parpadeo=(1.1,),t=r); c=camx(v3(0,1.42,2.75-.25*sm(r/1.5))+tem(t,.02*math.exp(-r*8)),(0,1.34,0),40,giro=-3*math.exp(-r*5)); f=pinta(E,c,degr('#e88a2c','#7a2a12'),n,luz=(-.45,.8,.6),contra=(.9,.35,-.35)); f0=rayos(degr('#e88a2c','#7a2a12'),n//2,540,980,300,60,op=.30); f=pinta(E,c,f0,n,luz=(-.45,.8,.6),contra=(.9,.35,-.35)); p=Papel(); c2=p.c
        x,y,_=pantalla(c,(0,1.33,.2)); [destello(c2,x+dx,y+dy,sz*math.sin(math.pi*cl((r-t0)/.5)),rot=r*60) for dx,dy,sz,t0 in((-280,-190,95,.25),(300,-120,80,.45),(-200,210,60,.70),(230,190,70,.90))]; onom(c2,'¡ME CABE!',540,1470,240,esc=reb((r-.16)/.14),n=n,rot=-5); f=p.sobre(f)
        if r<.12: f=golpetazo(f,int(r*15+.5))
        return final(f,i)
    v=r-1.55; L=dict(F120,mus=.95,defi=.7); L.update(raiz=v3(0,.98+.003*math.sin(v*3),0),cab=(9-4*sm(v/1.2),mix(-14,-4,sm(v/1.5)),0),boca='seria' if v<1.1 else 'sonrisita',cejas=(.1,.75),parp=.28,mira=(.1,.15),**JAR); w=el(E,L,VENGX,dict(F120,mus=.95,defi=.7),parpadeo=(.8,),t=v); suelo(E,solo=1)
    z=sm(v/2.); c=camx(v3(-.10+.12*z,1.36+.05*z,3.15-.42*z)+tem(t,.002),(0,1.36+.06*z,0),39); f=pinta(E,c,telonh('b6',c,.60,1.18+.05*z,3.,.58,tinte=(1.12,.98,.92)),n,luz=(.55,.8,.45),contra=(-.85,.4,-.3)); f=foco(f,540,900,520,.16); p=Papel(); c2=p.c; rotulo(c2,'Y ya no paré.',540,255,140,v,.25); f=p.sobre(f)
    if v<.13: f=latigo(f,520*(1-v/.13)+3,0)
    return final(sale(f,t,q1.dur),i)
q1.dur=4.75
# --- 5. entra ella
def haces(f,n,cx=540,cy=520,op=.34,t=0.): # haces de luz y polvo dorado
    m=np.zeros((H,W),np.float32)
    for k in range(9): a=math.radians(20+k*17.5+4*math.sin(t*.8+k*1.9)); g=.030+.022*((k*7)%5)/4; po=[(cx,cy)]+[(cx+math.cos(a+s*g)*2200,cy+math.sin(a+s*g)*2200) for s in(-1,1)]; q_=np.zeros_like(m); cv2.fillPoly(q_,[np.int32(np.array(po)*Q*16)],1.,cv2.LINE_AA,4); m+=q_*(.5+.5*math.sin(t*1.3+k*2.1)**2)
    m=cv2.GaussianBlur(m,(0,0),13*Q); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.exp(-(np.hypot(xx/Q-cx,yy/Q-cy)/1150)**2); m=np.clip(m*d+.85*np.exp(-(np.hypot(xx/Q-cx,(yy/Q-cy)*.7)/300)**2),0,1.2)[...,None]*op
    f=np.clip(f.astype(np.float32)*(1-.25*m)+m*np.float32([120,205,255]),0,255); R=random.Random(5)
    p=Papel(); [p.c.drawCircle((R.uniform(0,1080)+40*math.sin(t*.7+j))%1080,(R.uniform(200,1700)-46*t*(1+R.random()))%1700+100,R.uniform(2.5,7),pin('#fff0b8',int(60+150*(.5+.5*math.sin(t*2.4+j))))) for j in range(46)]; return p.sobre(f.astype(np.uint8))
def q5(t,i):
    n=int(t*15); q=dos(t)
    if t<1.25: # a cámara lenta, contra la luz
        E=Escena(); suelo(E,solo=1); f_=.12+q*.62; A=anda(f_,A=.24,alto=.07,br=20,codo=22,ancho=.055,abre=7); lat=.032*math.sin(2*math.pi*f_); A.update(boca='seria',cejas=(.35,0),parp=.26,cab=(-3,8*math.sin(q*1.4),3*math.sin(q*2.2)),lado=5.*math.sin(2*math.pi*f_),aire=(.10*math.sin(q*2.6+.5)+.05,-.10),punI='abierta',punD='abierta'); A['raiz']=np.asarray(A['raiz'])+v3(lat,0,0); ella(E,A,sitio=(.0,0,mix(-1.25,-.35,q/1.25)))
        c=camx(v3(0,1.30,3.35-.1*t)+tem(t,.002),(0,1.26,0),39); f=contraluz(E,c,telonh('h_gyp',c,.46,1.08+.03*t,2.0,1.0),n,luz=(-.35,.55,.85),contra=(.75,.55,-.55),sol=(.03,.62,-1.),op=.55); f=haces(f,n,540,640,.42,t); p=Papel(); c2=p.c; rotulo(c2,'Y entonces…',540,300,150,t,.02); f=p.sobre(f); return final(entra(f,t),i,tono=(.95,1.02,1.08))
    if t<2.55: # la cara
        r=q-1.25; E=Escena(); gu=sm((r-.15)/.55); A=dict(raiz=v3(0,.98,0),cab=(-4+3*gu,-34*(1-gu)+4,-7*(1-gu)+3),mira=(-.5*(1-gu),.05),boca='sonrisita',cejas=(.62,-.02),parp=.31,ojos=1.10,aire=(.16*math.sin(r*3.4+.4)-.05,.06*math.sin(r*2.7)),brI=(14,8,0,20),brD=(14,8,0,20),espalda=-3); ella(E,A,parpadeo=(.72,),t=r)
        c=camx(v3(.06-.05*r,1.66,1.60-.10*r)+tem(t,.0015),(0,1.585,0),36,giro=2-2*r); f=pinta(E,c,telon('h_gyp',.5,.36,1.75+.05*r,8,1.05,tinte=(.80,1.,1.18)),n,luz=(-.45,.40,.85),contra=(.80,.55,-.45)); f=haces(f,n,820,330,.40,t); p=Papel(); c2=p.c; [destello(c2,x,y,z*math.sin(math.pi*cl((r-a)/.5)),rot=r*70) for x,y,z,a in((250,560,90,.25),(860,820,70,.5),(300,1130,60,.75))]; rotulo(c2,'entró ella.',540,1552,176,t,1.42,col='#ffcf4a'); f=p.sobre(f); f=latigo(f,460*(1-r/.1)+3,90) if r<.1 else f; return final(f,i,tono=(.93,1.01,1.09))
    r=q-2.55; E=Escena(); suelo(E,solo=1); TG=.95; ca=max(0,r-.62); y0=1.14; yy=y0-4.9*ca*ca; im=r>=TG; yf=.17; bo=sm((r-.10)/.2); ho=r-TG-.10
    L=dict(FM); L.update(raiz=v3(0,.98,0),cab=(0,34*sm(r/.18),0),mira=(.6*sm(r/.18),.05),boca='aprieta' if r<.12 else ('o' if r<TG else 'grita'),cejas=(1.*bo,-.5*bo+.4*(1-bo)),parp=.18-.14*bo,ojos=1.+.35*bo*(1-im)+.15*im,manoD=v3(-.30,y0+.02*math.sin(r*8)*(r<.6),.32),codoD=v3(-.55,1.0,-.2),punD='agarra' if r<.62 else 'abierta',brI=(12,8,0,40),punI='puno' if r<.3 else 'abierta')
    if ho>0: h_=abs(math.sin(ho*8.5)); L.update(raiz=v3(.03*math.sin(ho*8),.965+.10*h_,0),pieD=v3(-.16,.40+.10*h_,.26),rodD=v3(-.3,.9,.8),piD=(-6.,20.),pieI=v3(.10,.075+.085*h_,.02),manoD=v3(-.20,.56+.10*h_,.34),manoI=v3(.02,.56+.10*h_,.36),codoD=v3(-.8,.8,.2),codoI=v3(.7,.8,.2),espalda=20.,cab=(-20,10,8*math.sin(ho*17)),rojo=.8,punD='agarra',punI='agarra',cejas=(1.2,-.6),parp=.05)
    w=el(E,L,VENG,FM,cinta=ROJO,sitio=(-.20,0,.1))
    if r<.62: m=w['manoD'][:3,3]+v3(0,.05,.04)
    else: m=v3(-.46,max(yf,yy),.45) if not im else v3(-.46+.06*cl((r-TG)/.3),.085+.20*max(0,math.sin((r-TG)*9))*math.exp(-(r-TG)*4)*(r-TG<.7),.45+.12*cl((r-TG)/.3))
    mancuerna(E,T(*m)@RY(12)@RZ(0 if r<.62 else 30*ca),'hierro',.080)
    A=dict(raiz=v3(0,.98,0),boca='sonrisita' if r<TG+.25 else 'abierta',cejas=(.5+.5*(r>TG),-.3),parp=.2,cab=(0,-10,5),mira=(-.5,0),brI=(12,10,0,30),aire=(.05*math.sin(q*3),0),punI='abierta',punD='abierta')
    if r>TG+.2: A.update(manoD=v3(-.05,1.44,.18),codoD=v3(-.45,1.10,.35),ojos=1.12)
    ella(E,A,sitio=(.62,0,-.85),rumbo=-24,capa=3)
    e=math.exp(-max(0,r-TG)*9)*(r>=TG); z=sm(r/.5); c=camx(v3(0,1.30,4.15-.2*z)+tem(t,.045*e),(.05,1.15,0),40,giro=2.*e*ru(t*40)); f=contraluz(E,c,telonh('h_gyp',c,.46,1.10,2.4,.88),n,luz=(-.45,.85,.55),contra=(.9,.4,-.4),sol=(.03,.72,-1.),op=.55); p=Papel(); c2=p.c
    if TG<=r<TG+.62: x,y,_=pantalla(c,(-.46,.12,.45)); u=r-TG; estrella(c2,x,y,230*reb(u*6+.3)*(1-ent((u-.35)/.27)),n,puntas=12); onom(c2,'¡PLOF!',x+270,y-150,220,esc=reb(u/.1)*(1-ent((u-.5)/.12)),n=n,rot=8)
    if ho>.05: onom(c2,'¡AAAY!',500,270,290,esc=reb((ho-.05)/.12),n=int(t*30),rot=-6); suda(c2,c,w['cab'],t,3,.08,.45,20,2.55+TG)
    f=p.sobre(f)
    if 0<=r-TG<.10: f=golpetazo(f,int((r-TG)*20))
    if r<.1: f=latigo(f,460*(1-r/.1)+3,0)
    return final(sale(f,t,q5.dur),i)
q5.dur=5.05
# --- 6. ¿te queda mucho?
def q6(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); T1,T2,T3=1.35,2.55,3.30; em=sm((q-T1+.1)/.2); pa=q>=T2; ri=sm((q-T3-.15)/.2)
    L=dict(FM); L.update(raiz=v3(0,.98,0),mundo=1,cab=(-2+4*pa-3*ri,-2,8*em*(1-pa)),mira=(.45,0),boca=('sonrisita' if q<T1 else 'abierta' if (int(q*8)%2 and q<T1+.6) else 'sonrisa') if not pa else ('o' if q<T2+.5 else ('grita' if int(q*9)%2 and q<T3+.4 else 'aprieta')),cejas=(.5+.4*em+.4*pa,-.3-.4*em-.3*pa),parp=.30*em*(1-pa)+.08,ojos=1.+.28*pa*(q<T3),rojo=.15+.65*sm((q-T1)/.5),manoI=v3(-.10,1.08,.40),codoI=v3(.1,.8,-.1),manoD=v3(-.62+.10*math.sin(q*1.7),1.0,.16),codoD=v3(-.9,.9,-.3),punI='agarra',punD='puno')
    if q>T3: L.update(manoI=v3(.02,1.34,.44),punI='abierta',codoI=v3(-.05,.95,.55),manoD=v3(-.60,1.34,.36),codoD=v3(-.85,.95,.2),punD='abierta')
    w=el(E,L,VENG,FM,cinta=ROJO,sitio=(-.36,0,0),rumbo=36,parpadeo=(.7,2.3),t=q)
    if q<=T3: mancuerna(E,T(*(w['manoI'][:3,3]+v3(.01,.05,.04)))@RY(20),'hierro',.076)
    A=dict(raiz=v3(0,.98,0),mundo=1,boca=('abierta' if int(q*8)%2 else 'sonrisita') if q<1.0 else ('sonrisita' if q<T3+.2 else 'abierta'),cejas=(.5+.5*em,-.2-.3*ri),parp=.20+.62*ri,cab=(2-13*ri,-4,mix(6,-8,ri)+2.5*math.sin(q*18)*ri),mira=(-.45,0),manoI=v3(.60,1.02,.04),codoI=v3(1.05,1.1,-.1),punI='puno',manoD=v3(.12,1.02+.02*math.sin(q*2),.26),codoD=v3(.1,.8,-.1),punD='abierta',aire=(.02*math.sin(q*2),0))
    if ri>.3: A.update(manoD=v3(.23,1.50,.20),codoD=v3(.02,1.1,.40),espalda=-4+3*math.sin(q*18))
    ella(E,A,sitio=(.40,0,-.02),rumbo=-36,parpadeo=(1.6,),t=q)
    z=sm(t/4.6); c=camx(v3(0,1.42,3.0-.25*z)+tem(t,.003),(.02,1.40,0),40); f=pinta(E,c,telon('b1',.56,.565,1.20+.04*z,2.8,.88),n,luz=(-.45,.85,.55),contra=(.9,.35,-.4)); p=Papel(); c2=p.c
    dice(c2,'¿Te queda\nmucho?',760,310,92,(30,210),t,.18,T1-.05,n); dice(c2,'Toda la vida…',395,300,100,(-55,220),t,T1,T2+.02,n); dice(c2,'¡Digo, dos series!',520,300,90,(-180,215),t,T3,9,n,pinchos=1)
    if T1<t<T2+.15: amores(c2,t,T1+.12,330,640,5,3,250,30)
    if T2+.12<t<T3: letras(c2,'…',540,300,240,esc=reb((t-T2-.12)/.15)*(1-ent((t-T3+.1)/.1)))
    f=p.sobre(f); return final(sale(entra(f,t),t,q6.dur),i,tono=(1.-.03*em*(1-pa),1.,1.+.04*em*(1-pa)))
q6.dur=4.7
# --- 7. por parejas: por primera vez, el primero
KP=dict(cab=(14,0,0),mira=(0,-.65),cejas=(1.1,-1.1),boca='triste',parp=.42,espalda=11.,punD='abierta',punI='abierta')
def q7(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); TB,TC,TD=1.0,3.0,3.75
    if t<TB: # la palmada del viejo
        g=min(abs(q-.33),abs(q-.60)); ju=cl(g/.12); V=dict(raiz=v3(0,.98,0),cab=(-4,0,4*math.sin(q*9)),boca='abierta' if int(q*8)%2 else 'grita',cejas=(.7,.2),parp=.12,manoI=v3(.045+.16*ju,1.36,.40),manoD=v3(-.045-.16*ju,1.36,.40),codoI=v3(.6,1.05,.1),codoD=v3(-.6,1.05,.1),punI='abierta',punD='abierta',giI=(0,-60,0),giD=(0,60,0)); viejo(E,V)
        c=camx(v3(.05,1.45,2.75-.2*t)+tem(t,.012*math.exp(-abs(q-.33)*20)),(0,1.47,0),39,giro=-3); f=pinta(E,c,telonh('h_cla',c,.48,1.22,2.6,.92),n,luz=(-.45,.85,.55),contra=(.9,.35,-.4)); p=Papel(); c2=p.c
        dice(c2,'¡Por parejas!',540,270,120,(30,170),t,.36,9,n,f='knewave',pinchos=1)
        for a in(.33,.60):
            if 0<=t-a<.2: x,y,_=pantalla(c,(0,1.36,.42)); chispas(c2,x,y,70,300,14,int(a*20),u=(t-a)/.2,w=15)
        f=p.sobre(f); return final(entra(f,t),i)
    if t<TC: # todos encuentran pareja
        r=q-TB; X=(-.86,-.47,.50,.88); ZZ=(-.20,-.80,-.82,-.22); TE=(.32,.32,.86,.86); DR=(-1,-1,1,1)
        for j in range(4):
            u=r-TE[j]; s=1 if X[j]>0 else -1; den=1 if j in(0,2) else -1 # hacia dentro de la pareja
            if u<0: L=dict(raiz=v3(0,.98+.012*abs(math.sin(r*7+j)),0),boca='sonrisita',cejas=(.6,0),parp=.12,cab=(-3,(20 if j%2==0 else -20)*sm(r/.3),0),mira=(.5*den,0),brI=(12,6,0,26),brD=(12,6,0,26)); gente(E,j,L,sitio=(X[j],0,ZZ[j]),rumbo=0,capa=3)
            elif u<.42: # chocan
                xm=(X[0]+X[1])/2 if j<2 else (X[2]+X[3])/2; zm=(ZZ[0]+ZZ[1])/2; k=reb(u/.16); l='I' if den>0 else 'D'; L=dict(raiz=v3(0,.98+.05*abs(math.sin(u*14)),0),boca='sonrisa',cejas=(.9,0),parp=.05,mundo=1,brI=(14,0,0,40),brD=(14,0,0,40)); L['mano'+l]=v3(xm-.03*den,1.20+.42*k,zm+.16); L['codo'+l]=v3(X[j],1.0,ZZ[j]+.5); L['pun'+l]='abierta'; gente(E,j,L,sitio=(X[j],0,ZZ[j]),rumbo=52*den,capa=3)
            elif u<1.35: L=corre(u*2.6+.2*j,A=.36,alto=.26); L.update(boca='sonrisa',cejas=(.7,.2)); gente(E,j,L,sitio=(X[j]+DR[j]*(u-.42)*3.4,0,ZZ[j]),rumbo=90*DR[j],capa=3)
        mir=-1.*math.exp(-((r-.62)/.28)**2)+1.*math.exp(-((r-1.16)/.26)**2); de=.45*sm((r-.45)/.4)+.55*sm((r-1.35)/.4); L=dict(FM); L.update(raiz=v3(0,.98-.022*de,0),cab=(-4+18*de,26*mir,0),mira=(.7*mir,-.65*de),cejas=(.5+.6*de,-.1-1.*de),boca='sonrisita' if de<.5 else 'triste',parp=.12+.30*de,espalda=11.*de,brD=(12,6,0,26),brI=(12,8,0,30),punD='abierta',punI='abierta',homI=(-.45*de,.3*de),homD=(-.45*de,.3*de)); el(E,L,VENG,FM,cinta=ROJO,parpadeo=(.9,),t=r)
        z=sm((r-1.0)/1.0); c=camx(v3(0,1.58-.06*z,5.0-1.25*z)+tem(t,.003),(0,1.18+.12*z,0),39-1.5*z); f=pinta(E,c,telonh('h_cla',c,.48,1.05+.08*z,1.9,.95),n,luz=(-.45,.85,.55),contra=(.9,.3,-.4)); p=Papel(); c2=p.c
        dice(c2,'¡Contigo!',322,330,104,(-52,190),r,.34,1.0,n,rot=-5); dice(c2,'¡Vamos!',800,330,104,(20,190),r,.88,1.55,n,rot=5); f=p.sobre(f)
        return final(entra(f,r),i,tono=(1.+.05*z,1.,1.-.05*z))
    if t<TD: # el mismo niño, en el mismo sitio
        r=q-TC; L=dict(KP); L.update(raiz=v3(0,.958,0),brD=(12,6,0,26),brI=(12,8,0,30),homI=(-.45,.3),homD=(-.45,.3)); el_nino(E,L,(.0,0,.0),0); c=camx(v3(0,.97,2.40)+tem(t,.002),(0,.83,0),37.5); f=pinta(E,c,telonh('h_col',c,.505,1.12,2.4,.80,tinte=(1.12,1.,.86),cx=.45),n,luz=(-.45,.85,.55),contra=(.9,.3,-.4)); fl=1-cl((t-TC)/.12); f=np.clip(f.astype(np.float32)*(1-.75*fl)+190*fl,0,255).astype(np.uint8); return final(f,i,vi=1.6,tono=(1.14,1.,.84))
    r=q-TD; vi=sm((r-.10)/.45); ag=sm((r-.50)/.22); al=sm((r-1.05)/.25); fe=sm((r-1.75)/.25); xa=mix(1.35,.40,vi) # y ella le coge la mano
    L=dict(FM); L.update(KP); L.update(raiz=v3(-.0*ag,.958+.022*al,0),espalda=11*(1-al),cab=(mix(14,-3,al),30*al,4*fe),mira=(.55*al,mix(-.65,.05,al)),cejas=(1.1,mix(-1.1,-.25,al)),boca='triste' if al<.5 else ('o' if fe<.5 else 'sonrisa'),parp=mix(.42,.02,al)+.10*fe,ojos=1.+.30*al*(1-fe),brD=(12,6,0,26),brI=(12,8,0,30),homI=(-.45*(1-al),.3*(1-al)),homD=(-.45*(1-al),.3*(1-al)),rojo=.6*al)
    MA=v3(.115,.90,.13)
    if ag>0: L.update(manoI=mix(v3(.30,.86,.10),MA+v3(-.02,0,0),ag),codoI=v3(.55,1.05,-.25),punI='agarra' if ag>.6 else 'abierta')
    el(E,L,VENG,FM,cinta=ROJO,sitio=(-.16,0,0),parpadeo=(1.55,),t=r) if False else el(E,dict(L,**({'manoI':np.asarray(L['manoI'])+v3(.16,0,0),'codoI':v3(.60,1.05,-.25)} if ag>0 else {})),VENG,FM,cinta=ROJO,sitio=(-.16,0,0))
    if r>.08:
        A=anda(vi*1.2,A=.22,alto=.07,br=20,codo=22,ancho=.055,abre=7) if vi<1 else dict(raiz=v3(0,.98,0),brI=(12,8,0,28)); A.update(boca='sonrisita' if not(.55<r<1.25 and int(q*8)%2) else 'abierta',cejas=(.6,-.1),parp=.18,cab=(-2,-26*vi,-5*fe),mira=(-.5,0),punI='abierta',aire=(.10*(1-vi)+.03*math.sin(r*3),0))
        A['manoD']=mix(v3(-.24,.92,.06),MA-v3(xa,0,0)+v3(.02,0,.03),ag); A['codoD']=v3(-.45,1.05,-.15); A['punD']='agarra' if ag>.6 else 'abierta'; ella(E,A,sitio=(xa,0,.02),rumbo=mix(-62,-8,vi),capa=3)
    z=sm(r/3.2); zz=sm((r-1.4)/.8); c=camx(v3(.06*zz,1.52-.02*zz,3.75-.62*zz)+tem(t,.003),(.10*zz,1.30-.0*zz,0),37.5); f=telonh('h_cla',c,.48,1.12+.06*z,2.2,.94,tinte=(1.-.14*fe,1.,1.+.12*fe)); f=pinta(E,c,f,n,luz=(-.45,.80,.60),contra=(.9,.35,-.4)); f=foco(f,560,800,560,.18*fe) if fe>0 else f; p=Papel(); c2=p.c
    dice(c2,'Te elijo a ti.',660,300,124,(110,190),r,.58,1.95,n); amores(c2,r,1.75,520,560,9,5,380,40); rotulo(c2,'Por primera vez,',540,1205,100,r,2.0,9,rot=-4); rotulo(c2,'EL PRIMERO',540,1392,168,r,2.18,9,rot=-4,col='#ffcf4a'); f=p.sobre(f)
    if r<.1: f=np.clip(f.astype(np.float32)*(.3+7*r)+120*(1-r/.1),0,255).astype(np.uint8)
    return final(sale(f,t,q7.dur),i,tono=(1.05-.12*fe,1.,.95+.12*fe))
q7.dur=7.25
# --- 8. y ya nunca entrenó solo
def q8(t,i):
    q=t; n=int(t*15); DA,DB=1.45,3.05; p=Papel(); c2=p.c
    if t<DA: # corriendo: ella le adelanta
        E=Escena(); suelo(E,solo=1); f_=q*1.45; a=sm((q-.55)/.6); L=dict(FM); L.update(corre(f_)); L.update(boca='sonrisa' if q<.6 else 'o',cejas=(.4,.2) if q<.6 else (1.1,-.4),parp=.12,cab=(-8,18*a,0),mira=(.5*a,0),flex=(.2,.2),ojos=1+.2*a); w=el(E,L,STRI,FM,cinta=ROJO,sitio=(-.34,0,-.10*a))
        A=corre(f_+.31+.35*a,A=.38,br=42); A.update(boca='sonrisa',cejas=(.7,.1),parp=.14,cab=(-6,-26*sm((q-.75)/.2)*(1-sm((q-1.15)/.2)),0),mira=(-.5*a,0),aire=(.10*math.sin(q*9),-.16)); ella(E,A,sitio=(.36,0,.80*a),parpadeo=(.98,),t=q)
        c=camx(v3(.30,.70,4.45)+tem(t,.008),(.02,1.24,0),42,giro=-3); f=telonh('b4',c,.70,1.20,2.4,1.02,cx=.5+.03*math.sin(t*2)); f=pinta(E,c,f,i//2,luz=(-.45,.85,.55),contra=(.9,.35,-.4),rimc='#ffd08a'); f=rayas(f,i//2,0,26,op=.45,largo=(200,800),gr=(3,9)); suda(c2,c,w['cab'],t+.4,3,.09,.4,18)
        rotulo(c2,'Y ya nunca',540,215,130,t,.0); rotulo(c2,'entrené solo.',540,350,130,t,.30,col='#ffcf4a'); f=p.sobre(f); return final(sale(entra(f,t),t,DA),i)
    if t<DB: # sentadillas con ella a hombros
        r=t-DA; P=.78; u=.5+.5*math.cos(2*math.pi*r/P); y=mix(.62,.965,u); E=Escena(); suelo(E,solo=1); L=dict(FM); L.update(raiz=v3(0,y,-.09*(1-u)),incl=15*(1-u),manoI=v3(.185,y+.34,.24),manoD=v3(-.185,y+.34,.24),codoI=v3(.62,y+.15,-.05),codoD=v3(-.62,y+.15,-.05),pieI=v3(.23,.075,.05),pieD=v3(-.23,.075,.05),piI=(24,0),piD=(-24,0),rodI=v3(.6,.5,.9),rodD=v3(-.6,.5,.9),cab=(-8-6*(1-u),0,0),boca='aprieta',cejas=(-.1,1.1),parp=.2,rojo=.55,punI='agarra',punD='agarra'); w=el(E,L,STRI,FM,cinta=ROJO)
        Y=y+.665; Z=-.13-.02*(1-u); b=.5+.5*math.cos(2*math.pi*r/P-.5); A=dict(raiz=v3(0,Y,Z),pieI=v3(.165,Y-.34,.235),pieD=v3(-.165,Y-.34,.235),rodI=v3(.17,Y+.10,1.),rodD=v3(-.17,Y+.10,1.),piI=(6,34),piD=(-6,34),brI=(150+10*b,4,0,24),brD=(150+10*b,4,0,24),punI='abierta',punD='abierta',boca='sonrisa',cejas=(.8,0),parp=.1,cab=(8,6*math.sin(r*5),5*math.sin(r*7)),aire=(.03*math.sin(r*8),.10*math.sin(2*math.pi*r/P-1.2))); ella(E,A,capa=3)
        c=camx(v3(.55,1.05,5.35)+tem(t,.004),(.0,1.34,0),40,giro=2); f=pinta(E,c,rayos(degr('#2f8f8a','#0f3338'),n,540,1000,520,70,op=.4),i//2,luz=(-.45,.85,.55),contra=(.9,.35,-.4)); suda(c2,c,w['cab'],t,4,.07,.45,18,DA); k=int(r/P+.35); onom(c2,('¡98!','¡99!','¡100!')[min(2,k)],(245,812,560)[min(2,k)],(560,520,300)[min(2,k)],210,esc=reb(((r/P+.35)%1)*P/.12),n=n,rot=(-10,9,-4)[min(2,k)]); f=p.sobre(f); return final(sale(entra(f,r),t,DB),i)
    r=dos(t-DB); im=r>=.72; te=sm(r/.15)*(not im); E=Escena(); mats(E); mesa(E,.80); k=ent((r-.55)/.17,2) if r<.72 else 1.; T1=lambda s:te*(math.sin(r*61+s)+.6*math.sin(r*97+s*2)); HM=v3(.012*T1(1)+.02*math.sin(r*11)*(1-k),mix(1.045,.87,k),mix(.20,.46,k)) # pulso
    ga=sm((r-.80)/.18); L=dict(FM); L.update(raiz=v3(0,.62,0),espalda=14,mundo=1,manoD=HM+v3(-.045,0,0),codoD=v3(-.30,.60,.62),manoI=v3(-.10,.83,-.02),codoI=v3(-.05,.8,-.5),punD='agarra',punI='puno',boca='aprieta' if not im else 'o',cejas=(-.2,1.2) if not im else (1.3,-.5),parp=.18 if not im else .0,ojos=1.+.35*im,rojo=.7*te,mira=(.4,0) if not im else (.2,-.6),cab=(2+10*im,0,2.5*T1(3)),flex=(0,.9)); w=el(E,L,STRI,FM,cinta=ROJO,sitio=(-.50,0,-.12),rumbo=48)
    A=dict(raiz=v3(0,.62,0),espalda=10-14*ga,mundo=1,manoI=HM+v3(.045,0,.01),codoI=v3(.30,.60,.62),manoD=mix(v3(.14,.83,-.05),v3(.26,1.92,.06),ga),codoD=mix(v3(.1,.8,-.5),v3(.05,1.55,.1),ga),punI='agarra',punD='puno',boca='aprieta' if not im else 'sonrisa',cejas=(-.1,.9) if not im else (.9,0),parp=.2 if not im else .1,mira=(-.4,0),cab=(-6*ga,0,-2.*T1(5)),aire=(.05*math.sin(r*9),0)); ella(E,A,sitio=(.50,0,-.12),rumbo=-48)
    e=math.exp(-max(0,r-.72)*8)*im; c=camx(v3(0,1.45,3.05)+tem(t,.05*e),(0,1.12,0),40,giro=2.5*e*ru(t*37)); f=pinta(E,c,telon('b1',.5,.565,1.2,2.8,.84),n,luz=(-.45,.85,.55),contra=(.9,.35,-.4)); f=rayos(f,n,540,900,520,70,op=.6) if not im else f
    if im: x,y,_=pantalla(c,HM); u=t-DB-.72; estrella(c2,x,y+30,250*reb(u*6+.3)*(1-ent((u-.32)/.2)),n,puntas=13) if u<.52 else None; onom(c2,'¡PUM!',362,1330,290,esc=reb(u/.1),n=n,rot=-8); rotulo(c2,'(y me ganaba)',540,300,120,u,.42)
    suda(c2,c,w['cab'],t,6,.07,.45,18,DB); f=p.sobre(f); f=golpetazo(f,int((t-DB-.72)*20)) if 0<=t-DB-.72<.09 else f; return final(sale(entra(f,t-DB),t,q8.dur),i)
q8.dur=4.95
# --- 9. la cita: dos tuppers
PIELES_=None
CITA=dict(sup='ajustada',csup='#eae6da',larga='#eae6da',manga=.6,inf=None,pantalon='#2b3040',zap='#5a3a2c',suela='#2a1c16',acento='#5a3a2c'); ROJV=dict(sup='sujeta',csup='#b52a33',falda='#b52a33',faldal=-.42,faldav=.20,inf=None,bajo=.30,zap='#7a1c22',suela='#2a1a18',acento='#7a1c22',marca=0); CAMA=dict(sup='camiseta',csup='#17181d',larga='#17181d',manga=.45,inf=None,pantalon='#17181d',zap='#17181d')
def vela(E,x,y,z,t):
    E.cil(E.grupo(),pasta(E,'cera','#f1e6cc'),0,(x,y+.055,z),.014,.055,.003,capa=3); E.cil(E.grupo(),pasta(E,'laton','#c99a3c',bri=1.),0,(x,y+.006,z),.045,.006,.003,capa=3); f=.9+.18*math.sin(t*19)+.1*math.sin(t*31); ll=E.material('llama',luz='#ffd94a',medio='#ffb62e',sombra='#ff8a1e',hondo='#e8542c',brillo='#fff6c8',plumas=0,tex=0,rim=0,emite=1.,clase=931); E.elip(E.grupo(),ll,0,(x+.003*math.sin(t*13),y+.140+.006*f,z),(.012,.027*f,.012),0,capa=3)
def tupper(E,M4,ab=0.): # fiambrera con arroz y pollo; ab: la tapa fuera
    comida(E); M=E.nm; h=E.hueso(M4); az=pasta(E,'tuper','#8fc3d8',bri=1.,brt=.95); g=E.grupo(); E.caja(g,az,h,(0,.030,0),(.105,.030,.075),.012,capa=3)
    if ab<.05: E.caja(E.grupo(),pasta(E,'tapa','#2f6f9e'),h,(0,.066,0),(.110,.007,.080),.006,capa=3); return
    g=E.grupo(); E.elip(g,M['arroz'],h,(-.03,.058,0),(.062,.030,.056),.004,capa=3); [E.elip(g,M['arroz'],h,(-.03+.055*math.cos(k*2.4),.066+.010*math.sin(k*1.7),.045*math.sin(k*2.4)),(.012,.008,.010),.003,mus=20+k,de=.8,capa=3) for k in range(9)]; muslo(E,M4@T(.045,.078,.012)@RZ(62)@RX(20),.72); muslo(E,M4@T(.052,.074,-.030)@RZ(75)@RX(-20),.66)
def mantel(E,y=.765,z=.16,R_=.44): mats(E); w=pasta(E,'mantel','#efe6d4'); g=E.grupo(); E.cil(g,w,0,(0,y-.010,z),R_,.010,.008,capa=3); E.cil(g,w,0,(0,y-.13,z),R_*.985,.12,.02,.02,capa=3); E.cil(E.grupo(),E.nm['madera'],0,(0,.32,z),.05,.32,.01,capa=3)
def q9(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); mantel(E); vela(E,0,.765,.0,q); TM,TU,TA=1.75,2.35,2.85; mi_=sm((q-TM)/.2); ri=sm((q-3.4)/.25); sb=sm((q-TU+.22)/.20); cae=q>=TU; ab=q>=TA; Y=mix(.42,.80,sb)
    for s,F_,ro_,nm in((-1,FM,CITA,'el'),(1,None,ROJV,'ella')):
        x=s*.50; h1,h2=('I','D') if s<0 else ('D','I') # mano de dentro y de fuera
        L=dict(raiz=v3(0,.57,-.02),espalda=5,mundo=1,cab=(-2+3*(q<TM),4*s*-1+0*mi_,-s*3*ri),mira=(-s*.55*mi_+(0 if q>=TM else -s*.35),.35*(q<TM)),boca='sonrisita' if q<3.3 else 'sonrisa',cejas=(.4+.6*mi_*(q<TU)+.4*ri,-.05),parp=.20+.12*ri,ojos=1.05,rojo=.30*ri)
        L['pie'+h1]=v3(x-s*.10,.075,.28); L['pie'+h2]=v3(x+s*.10,.075,.28); L['rod'+h1]=v3(x-s*.12,.7,1.); L['rod'+h2]=v3(x+s*.14,.7,1.)
        a=v3(x-s*.17,.835,.26); b=v3(x+s*.02,.835,.30); tx_=x-s*.245
        if q>=TU-.22: a=v3(tx_-s*.085,Y+.035,.27); b=v3(tx_+s*.105,Y+.035,.30)
        if q>=TA: a=mix(a,v3(-s*.050,.830+.022*(s>0),.44),ri); b=v3(tx_+s*.12,.835,.31)
        L['mano'+h1]=a; L['mano'+h2]=b; L['codo'+h1]=v3(x-s*.02,.70,.05); L['codo'+h2]=v3(x+s*.35,.72,.05); L['pun'+h1]='abierta'; L['pun'+h2]='abierta' if q<TA else 'puno'
        if s<0: el(E,L,ro_,FM,sitio=(x,0,-.02),rumbo=34,parpadeo=(.8,4.3),t=q)
        else: ella(E,L,ro_,sitio=(x,0,-.02),rumbo=-34,parpadeo=(1.2,4.6),t=q)
        if q>=TU-.22: tupper(E,T(tx_,Y-.035-.008*math.exp(-max(0,q-TU)*12)*(q>=TU),.285)@RY(s*8),1. if ab else 0.)
    W_=dict(raiz=v3(0,.98,0),cab=(8-14*sm((q-TU)/.1),0,4*math.sin(q*3)*(q<TU)),mira=(0,-.5),boca=('abierta' if int(q*8)%2 and .3<q<1.4 else 'sonrisita') if q<TU else 'o',cejas=(.5+.8*sm((q-TU)/.1),-.1),parp=.24*(q<TU),ojos=1.+.3*sm((q-TU)/.1),manoI=v3(.13,1.24,.26),manoD=v3(-.06,1.18,.28),codoI=v3(.5,1.0,.05),codoD=v3(-.5,1.0,.05),punI='agarra',punD='agarra'); q_=dict(gordo=0.,mus=.2,defi=.1); q_.update(W_); actor(E,q_,CAMA,piel='oliva',pelo='cepillo',cpelo='#1a1212',nombre='cama',sitio=(0,0,-.66),parpadeo=(.6,3.1,3.3,4.4),t=q); nota(E,T(.03,1.26,-.36)@RX(-24)@RZ(-6),'',(.075,.10),'#f4ecd8')
    z=sm(t/5.4); e=math.exp(-max(0,t-TU)*10)*(t>=TU); c=camx(v3(.0,1.52,3.25-.35*z)+tem(t,.002+.02*e),(0,1.17-.02*z,0),40); f=pinta(E,c,telonh('h_res',c,.44,1.10+.05*z,2.4,.90),n,luz=(-.45,.65,.65),contra=(.9,.4,-.35),rimc='#ffcf8a'); f=foco(f,540,1050,640,.20); p=Papel(); c2=p.c
    dice(c2,'¿Qué van a tomar?',540,250,100,(20,190),t,.25,TM-.05,n)
    if 0<=t-TU<.6: u=t-TU; [onom(c2,'¡CLAC!',x,1340,170,esc=reb(u/.1)*(1-ent((u-.48)/.12)),n=n,rot=r_) for x,r_ in((290,-8),(800,8))]
    if TA<t<3.45: letras(c2,'…',540,150,230,esc=reb((t-TA)/.15)*(1-ent((t-3.35)/.1)))
    amores(c2,t,3.45,210,560,6,8,330,34); amores(c2,t,3.60,880,560,6,9,330,34); rotulo(c2,'Ahí lo supe.',540,1488,150,t,3.6,9,col='#ffcf4a'); f=p.sobre(f); return final(sale(entra(f,t),t,q9.dur),i,tono=(.90,1.,1.07))
q9.dur=5.4
# --- 11. día 366, de la mano
def q11(t,i):
    q=dos(t,24); n=int(t*12); E=Escena(); suelo(E,solo=1); v=.84; f_=q*v; vel=4*.25*v
    L=anda(f_,A=.25,br=18,codo=30,abre=18,ancho=.075); L.update(FM); L.update(cab=(-5,(-10*sm((q-.7)/.2)*(1-sm((q-1.5)/.2)))+(20*sm((q-1.9)/.2)*(1-sm((q-2.9)/.2))),2*math.sin(2*math.pi*f_)),boca='sonrisa',cejas=(.5,.35),parp=.30,mira=(.3*sm((q-1.9)/.2)*(1-sm((q-2.9)/.2)),0),espalda=-3.,manoI=v3(.285,.93+.012*math.cos(4*math.pi*f_),.06+.05*math.sin(2*math.pi*f_)),codoI=v3(.55,1.05,-.3),punI='agarra'); w=el(E,L,STRI,FM,cinta=ROJO,sitio=(-.27,0,0))
    A=anda(f_+.5,A=.25,alto=.07,br=20,codo=24,ancho=.055,abre=7); A.update(cab=(-3,-22*sm((q-1.9)/.2)*(1-sm((q-2.9)/.2))+6*math.sin(q*2),-3),boca='sonrisa' if 1.6<q<3.2 else 'sonrisita',cejas=(.6,-.05),parp=.22,mira=(-.35*sm((q-1.9)/.2)*(1-sm((q-2.9)/.2)),0),aire=(.05*math.sin(q*4),-.08),manoD=v3(-.315,.95+.012*math.cos(4*math.pi*f_),.06+.05*math.sin(2*math.pi*f_)),codoD=v3(-.42,1.05,-.3),punD='agarra',punI='abierta'); ella(E,A,sitio=(.33,0,.0),parpadeo=(1.2,3.3),t=q)
    for j,x,z0 in((0,-1.02,.40),(1,1.06,-.10),(2,-1.05,-1.50),(3,1.02,1.70)):
        z=z0-vel*q
        if z<-6 or z>1.6: continue
        s=1 if x<0 else -1; g=sm((.9-z)/.5); pas=sm((.45-z)/.9); o=dict(ojos=1.+.6*g,parp=.03,boca='abierta' if g>.5 else 'o',cejas=(.6+.9*g,-.2),cab=(-4,s*mix(0,26,pas),0),mira=(s*.5*pas,0),raiz=v3(0,.98,0))
        if j in(0,3): o.update(manoI=v3(.09+.05*abs(math.sin(q*13+j)),1.34,.36),manoD=v3(-.09-.05*abs(math.sin(q*13+j)),1.34,.36),codoI=v3(.6,1.,.1),codoD=v3(-.6,1.,.1),punI='abierta',punD='abierta')
        elif j==1: o.update(manoI=v3(.20,1.28,.36),manoD=v3(.02,1.26,.38),codoI=v3(.6,1.,.1),codoD=v3(-.5,1.,.1),punI='abierta',punD='abierta')
        else: o.update(manoI=v3(.36,1.66,.12),codoI=v3(.8,1.3,.1),punI='puno')
        gente(E,j,o,sitio=(x,0,z),rumbo=mix(s*38,s*90,g),capa=3)
    z=sm(t/4.2); bo=.012*math.cos(4*math.pi*t*v-.5); c=camx(v3(.10*math.sin(t*.8),.66-.05*z,3.95-.45*z)+v3(0,bo,0),(.03,1.26+.03*z+bo,0),44,giro=-2+3*z); f=pinta(E,c,telonh('b5',c,.76,1.36-.20*z,2.2,.98,cx=.5+.02*math.sin(t)),n,luz=(-.42,.85,.6),contra=(.9,.35,-.4),rimc='#ffd08a'); p=Papel(); c2=p.c
    rotulo(c2,'DÍA 366',540,235,200,t,-.05,1.15,col='#ffcf4a'); dice(c2,'¡Estás enorme!',385,290,88,(-90,180),t,1.35,2.65,n,rot=-4); dice(c2,'¿Cuánto llevas?',680,270,88,(115,190),t,2.75,9,n,rot=4); f=p.sobre(f); return final(sale(entra(f,t),t,q11.dur),i,tono=(.96,1.,1.05))
q11.dur=4.1
# --- 12. ahora le toca a él: la camiseta pasa a otro
NOV=dict(ropa=dict(sup='camiseta',csup='#5a8f5e',manga=.52,inf='#4a4038',zap='#8a8f97'),piel='clara',pelo='tupe',cpelo='#7a3b1c',nombre='novato')
def novato(E,d,**k): q=dict(gordo=.95,mus=.1,defi=0.); q.update(d); a=NOV; return actor(E,q,a['ropa'],piel=a['piel'],pelo=a['pelo'],cpelo=a['cpelo'],nombre=a['nombre'],**k)
def q12(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); banquillo(E,-.02,.46); vi=sm((q-1.05)/.55); si=sm((q-1.55)/.38); da=sm((q-2.15)/.40); mi=sm((q-2.05)/.3); so=sm((q-4.15)/.3)
    TX=lambda X,Y,Z,r=0.,e=.66:camiseta(E,T(X,Y,Z)@RZ(r),z=e,percha=False)
    L=dict(raiz=v3(0,.555,-.02),espalda=mix(26,8,mi),cab=(mix(24,mix(16,-2,so),da)*(1-.0*mi),mix(0,34,mi)*(1-.75*da)+30*so,mix(4,0,mi)),mira=(.4*so,mix(-.8,-.55,mi)*(1-so)),boca='triste' if q<2.4 else ('o' if q<3.1 else ('sonrisita' if q<4.3 else 'sonrisa')),cejas=(1.,mix(-1.1,-.3,da)),parp=mix(.48,.16,mi),mundo=1,manoI=mix(v3(-.22,.66,.42),v3(-.195,.905,.455),da),manoD=mix(v3(-.42,.66,.42),v3(-.445,.905,.455),da),codoI=v3(.10,.70,.05),codoD=v3(-.80,.70,.05),punI='abierta' if da<.6 else 'agarra',punD='abierta' if da<.6 else 'agarra',pieI=v3(-.12,.075,.36),pieD=v3(-.52,.075,.36),rodI=v3(-.10,.6,1.),rodD=v3(-.55,.6,1.),rojo=.12)
    novato(E,L,sitio=(-.32,0,0),parpadeo=(.7,2.7,4.9),t=q)
    if vi>0: # él entra con la camiseta y se sienta a su lado
        x=mix(1.45,.43,vi); y=mix(.98,.555,si); ha=2.75<q<4.0 or 4.35<q<5.3; V=dict(FM); V.update(raiz=v3(0,y,-.02*si),espalda=8*si,cab=(4,-30*mi+3*math.sin(q*2.2)*ha,0),mira=(-.5*mi,0),boca='sonrisita' if not ha else ('abierta' if int(q*8)%2 else 'sonrisita'),cejas=(.4,.1),parp=.26,brI=(10,12,0,34),punI='puno')
        MD=mix(v3(x-.36,y+.42,.36),v3(-.135,.955,.40),da); po=sm((q-4.05)/.35); MD=mix(MD,v3(-.05,1.035+.012*math.sin(q*14)*(q<5.),-.03),po)
        if si<.05: A=anda(vi*1.3,A=.26); V.update({k:v_ for k,v_ in A.items() if k!='raiz'}); V.update(mundo=1); [V.__setitem__(k,(RY(-90)@np.r_[V[k],1])[:3]+v3(x,0,-.02)) for k in('pieI','pieD')]
        else: V.update(mundo=1,pieI=v3(x+.20,.075,mix(.05,.36,si)),pieD=v3(x-.16,.075,mix(.05,.36,si)),rodI=v3(x+.26,.6,1.),rodD=v3(x-.2,.6,1.),manoI=v3(x+.22,mix(.9,.62,si),mix(.1,.30,si)),codoI=v3(x+.7,.8,-.1))
        MD=MD if da>=1 or da<=0 else MD; V.update(manoD=MD,codoD=v3(x-.35,.85,.45),punD='agarra' if da<.8 else 'abierta'); el(E,V,VENG,FM,cinta=ROJO,sitio=(x,0,-.02),rumbo=mix(-90,-8,sm((vi-.80)/.2)) if vi<1 else -8,capa=3)
        if da<1: X,Y,Z=mix(v3(x-.36,y+.26,.42),v3(-.32,.775,.475),da); TX(X,Y,Z,8*math.sin(q*7)*(1-da))
        else: TX(-.32,.775,.475,1.5*math.sin(q*3))
    if q>.0: V2=dict(raiz=v3(0,.98,0),cab=(4+9*math.exp(-((q-4.9)/.18)**2),0,0),mira=(0,-.3),boca='sonrisita',cejas=(.3,.2),parp=.30,manoI=v3(-.13,1.20,.26),manoD=v3(.13,1.16,.28),codoI=v3(.50,1.02,.12),codoD=v3(-.50,1.02,.12),punI='puno',punD='puno'); viejo(E,V2,sitio=(.07,0,-1.95),capa=3) if q>2.0 else None
    z=sm(t/6.); c=camx(v3(.05,1.10,3.45-.35*z)+tem(t,.003),(.05,.98+.03*z,0),40); f=pinta(E,c,telonh('h_ves',c,.44,1.12+.06*z,2.2,.86,cx=.52),n,luz=(-.42,.85,.55),contra=(.9,.35,-.35),centro=(0,.8,0)); p=Papel(); c2=p.c
    rotulo(c2,'Ahora',540,190,130,t,.0,1.55); rotulo(c2,'me toca a mí.',540,325,140,t,.28,1.55,col='#ffcf4a'); dice(c2,'Para cuando te quepa.',540,270,88,(190,190),t,2.75,4.12,n); dice(c2,'Vuelve mañana.',585,270,102,(185,190),t,4.32,9,n)
    if q>2.6: x_,y_,_=pantalla(c,(-.32,.80,.47)); [destello(c2,x_+dx,y_+dy,s_*math.sin(math.pi*cl((t-a)/.5)),rot=t*60) for dx,dy,s_,a in((-150,-90,70,2.6),(150,60,60,2.9),(-60,140,50,3.3))]
    f=p.sobre(f); return final(sale(entra(f,t),t,q12.dur),i,tono=(.97,1.,1.04))
q12.dur=5.7
# --- 13. gracias por empezar
def q13(t,i):
    import parche; f=parche.s16(t,i); return sale(f,t,q13.dur)
q13.dur=4.0
# --- 14. el paseo
def q14(t,i):
    q=dos(t,24); n=int(t*12); E=Escena(); suelo(E,solo=1); v=.60; f_=q*v; dz=-4*.23*v*q*.55; ap=sm((q-3.6)/.6)
    L=anda(f_,A=.23,br=14,codo=24,abre=14,ancho=.075); L.update(FM); L.update(cab=(-2,-(16*sm((q-2.7)/.3)),-7*ap),manoD=v3(-.255,.93+.010*math.cos(4*math.pi*f_),.05*math.sin(2*math.pi*f_)),codoD=v3(-.5,1.05,-.3),punD='agarra',punI='abierta'); el(E,L,VENG,FM,cinta=ROJO,sitio=(-.25,0,dz),rumbo=180)
    A=anda(f_+.5,A=.23,alto=.06,br=16,codo=20,ancho=.055,abre=7); A.update(cab=(-2,14*sm((q-2.9)/.3)*(1-ap),18*ap),lado=2.*math.sin(2*math.pi*f_)+3.*ap,manoI=v3(.265,.95+.010*math.cos(4*math.pi*f_),.05*math.sin(2*math.pi*f_)),codoI=v3(.42,1.05,-.3),punI='agarra',punD='abierta',aire=(.09*math.sin(q*2.2)+.05,.03)); ella(E,A,sitio=(.27-.06*ap,0,dz),rumbo=180)
    z=sm(t/5.6); c=camx(v3(.0,1.28+.05*z,3.7+.35*z)+tem(t,.002),(0,1.42-.02*z,-.6),40); f=contraluz(E,c,telonh('h_pas',c,.5245,1.18-.10*z,1.0,1.02),n,luz=(-.25,.65,.35),contra=(.15,.55,-.85),sol=(.02,.36,-1.),gan=(.80,.86,.96),rimc='#ffb45a'); p=Papel(); c2=p.c
    rotulo(c2,'Siempre me elegían',540,225,116,t,.25,2.45); rotulo(c2,'el último.',540,360,130,t,.75,2.45); rotulo(c2,'Hasta que',540,225,120,t,2.6,9); rotulo(c2,'me elegí yo.',540,370,165,t,3.0,9,col='#ffcf4a'); letras(c2,'FIN',540,585,120,esc=reb((t-4.5)/.2),rot=-3) if t>4.5 else None
    f=p.sobre(f); f=entra(f,t); ne=ent((t-q14.dur+.35)/.35); f=(f.astype(np.float32)*(1-ne)).astype(np.uint8); return final(f,i,tono=(.94,1.,1.06))
q14.dur=6.0
