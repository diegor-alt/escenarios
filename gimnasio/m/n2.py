# n2.py: «Algo estable», segunda mitad
from n1 import *; from reparto import _co; import json
LEOC=dict(LEOE,pantalon='#2c3648'); RIBE=dict(SARA,csup='#efe3cc',larga='#efe3cc',pantalon='#2c3648',logo=ch('#5a3310'),logon='ch#5a3310',logop=(0.,.075,.040))
SARAC=dict(SARA,logo=ch('#5a1a10'),logon='ch#5a1a10',logop=(0.,.075,.040),pantalon='#2c3648')
# --- 11. el primo pide trabajo
def carpeta(E,M4): h=E.hueso(M4); mats(E); E.caja(E.grupo(),pasta(E,'carp','#3f6aa0'),h,(0,0,0),(.11,.15,.008),.004,capa=3); E.caja(E.grupo(),E.nm['blanco'],h,(0,.012,.007),(.098,.138,.003),.002,capa=3)
def e11(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); T1,T2=1.85,2.55; ha=int(q*8)%2; lan=cl((q-T2)/.34); co=q>=T2+.34; me=sm((q-T1)/.18)*(1-sm((q-T2+.12)/.12))
    for x,y,z0,ro in((-.92,0,-.55,8),(-.56,0,-.62,-5),(-.90,.262,-.58,-4),(.95,0,-.60,-9),(.98,.262,-.62,5),(-.90,.524,-.60,6)): cajac(E,T(x,y,z0)@RY(ro),(.165,.128,.135))
    L=dict(raiz=v3(0,.98,0),cab=(-2,mix(20,34,me),0),boca='seria' if q<T1 else 'sonrisita' if q<T2+.4 else ('sonrisa' if not ha else 'abierta') if q<T2+1.1 else 'sonrisa',cejas=(.6,.1),parp=.22,mira=(.7,0),brI=(12,10,0,30),brD=(12,10,0,30),punI='abierta',punD='abierta')
    if q>T2-.12: u=sm((q-T2+.12)/.22); L.update(brD=(20,-20+110*u,0,100-70*u)) if False else L.update(mundo=1,manoI=v3(mix(-.30,.0,u),mix(1.0,1.28,u),mix(.2,.36,u)),codoI=v3(-.2,.9,.3))
    leo(E,L,LEOE,sitio=(-.46,0,.06),rumbo=34); S=dict(raiz=v3(0,.98,0),cab=(-2,mix(18,-44,me),3),boca='seria' if q<T1 else 'sonrisita' if q<T2+.3 else 'sonrisa',cejas=(.7,-.1),parp=.2,mira=(mix(.6,-.7,me),0),brI=(12,10,0,30),brD=(12,10,0,30),punI='abierta',punD='abierta'); sara(E,S,SARAC,sitio=(-.03,0,-.24),rumbo=26)
    G=dict(raiz=v3(.004*math.sin(q*9)*(q<T2),.965,0),espalda=5 if not co else -2,cab=(8 if q<T2 else -2,-16,0),mira=(-.5,.1),mundo=1,manoI=v3(.60,1.09,.20),manoD=v3(.38,1.07,.22),codoI=v3(.86,.9,-.05),codoD=v3(.14,.9,-.05),punI='abierta',punD='abierta',boca=('abierta' if ha and (.35<q<.95 or 1.1<q<1.6) else 'seria') if q<T2 else ('o' if q<T2+.55 else 'sonrisa'),cejas=(1.,-.8) if q<T2+.55 else (.9,-.4),parp=.14,rojo=.35*(q<T2))
    w=primo(E,G,dict(sup='camiseta',csup='#e9e2d2',larga='#e9e2d2',manga=None,inf=None,pantalon='#3a3f4c',zap='#4a2f22',suela='#2a1a12',acento='#4a2f22'),sitio=(.50,0,.10),rumbo=-26); corbata(E,w)
    if q<T2+.30: carpeta(E,T(.49,1.12,.26)@RY(-26)@RX(-12))
    if q>=T2:
        P0=v3(.02,1.30,.42); P1=v3(.49,1.13,.30); pp=P0*(1-lan)+P1*lan+v3(0,.26*math.sin(math.pi*lan),0); camiseta(E,T(*pp)@RY(-24)@RZ(-300*(1-lan)**1.5)@RX(-14),PETR,.62,CREMA,'#f2b632',capa=3,percha=False,lg=('ch'+CREMA,ch(CREMA)))
    z=sm((t-T2)/.5); c=camx(v3(.01+.02*z,1.46,3.66-.16*z)+tem(t,.002),(.01+.02*z,1.31,0),40); f=pinta(E,c,telonh('n_pis',c,HZ['n_pis'],1.16,3.,.95,cx=.5),n,luz=(-.45,.85,.55),contra=(.9,.35,-.35),centro=(0,1.,.1),radio=1.4)
    p=Papel(); c2=p.c; dice(c2,'¿Tenéis algo…',650,300,100,(110,200),t,.30,1.02,n); dice(c2,'…estable?',650,300,122,(110,200),t,1.06,T2-.08,n); rotulo(c2,'El primero en reírse',540,1470,104,t,-.05,9); rotulo(c2,'fue el primero en entrar.',540,1590,81,t,T2+.42,9,col='#ffcf4a'); dice(c2,'Empiezas hoy.',455,300,102,(-125,200),t,T2+.36,9,n)
    f=p.sobre(f); return final(sale(entra(f,t),t,e11.dur),i)
e11.dur=4.5
# --- 12. la nave
POS=[(-.62,-.55),(.62,-.55),(-.22,-.72),(.24,-.72),(-.86,-.98),(.86,-.98),(-.45,-1.18),(.02,-1.25),(.48,-1.18),(-1.02,-1.50),(1.02,-1.50),(-.68,-1.62),(.70,-1.62),(-.24,-1.72),(.26,-1.72)]
def e12(t,i):
    q=dos(t); n=int(t*15); T1=1.75; E=Escena(); p=Papel(); c2=p.c
    if t<T1:
        ab=sm((t-.30)/1.0); mats(E); suelo(E,solo=1)
        A=dict(raiz=v3(0,.98,0),mundo=1,manoI=v3(.0,.86,.0),codoI=v3(-.05,.9,.5),manoD=v3(-.42,.84,.02),codoD=v3(-.6,.9,.3),punI='puno',punD='abierta',cab=(-6*ab,0,0),boca=''); leo(E,dict(A,manoD=v3(.015,.86,.02),codoD=v3(-.05,1.0,.35),manoI=v3(-.44,.86,.0),codoI=v3(-.7,.9,.3)),LEOE,sitio=(-.23,0,0),rumbo=180); sara(E,dict(raiz=v3(0,.98,0),mundo=1,cab=(-6*ab,0,0),boca='',manoI=v3(-.015,.87,.0),codoI=v3(.05,1.0,.35),punI='abierta',manoD=v3(.42,.86,.0),codoD=v3(.7,.9,.3),punD='abierta'),SARAC,sitio=(.23,0,.0),rumbo=180)
        c=camx(v3(0,1.30,3.6-.20*t)+tem(t,.002),(0,1.16,0),40); f=telonh('n_nav',c,HZ['n_nav'],1.16+.05*t,1.6,1.0); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); me=540*Q; d=np.abs(xx-me)/(me*1.06); pu=(d>ab)[...,None]; osc=np.float32([30,26,20])*(1+.5*((xx/Q%150)<9))[...,None]; f=f.astype(np.float32); f=np.where(pu,osc,f*(.7+.5*ab)); g=np.exp(-((d-0)/max(.05,ab*.9))**2)[...,None]*(1-.55*ab)*min(1,ab*6); f=np.clip(f+g*np.float32([170,215,235])*.8,0,255).astype(np.uint8)
        f=contraluz(E,c,f,n,luz=(-.35,.75,.55),contra=(.35,.55,-.80),sol=(.02,.42,-1.),gan=tuple(np.float32([.62,.55,.52])*(.45+.85*ab)),op=.62*ab,centro=(0,1.,0),radio=1.4); f=np.clip(f.astype(np.float32)*(.55+.45*ab),0,255).astype(np.uint8); rotulo(c2,'Del salón de casa…',540,260,108,t,-.05,.95); rotulo(c2,'a la nave.',540,260,150,t,1.0,9,col='#ffcf4a'); f=entra(p.sobre(f),t)
    else:
        r=q-T1; rr=t-T1; suelo(E,solo=1); TT=(.0,.85,1.70); k=sum(rr>=x for x in TT)-1; u=q-T1-TT[k]; lim=(2,7,15)[k]; an=(0,2,7)[k]; fe=k==2 and u>.35
        for j,(x,z0) in enumerate(POS[:lim]):
            e=reb((u-.05*(j-an))/.22) if j>=an else 1.
            if e<=.02: continue
            a=abs(math.sin(q*9+j*1.7)); D=dict(raiz=v3(0,.98-1.0*(1-e)+(.05*a if fe else 0),0),boca='sonrisa' if (j+int(q*5))%3 else ('grita' if fe else 'sonrisa'),cejas=(.7,-.1),parp=.18,cab=(-4,-x*14,0),brI=(12,8,0,28),brD=(12,8,0,28),punI='abierta',punD='abierta')
            if fe: D.update(brI=(150+14*a,6,0,16),punI='puno') if j%2 else D.update(brD=(150+14*a,6,0,16),punD='puno')
            curr(E,j,D,sitio=(x,0,z0),capa=3 if j<9 else 1)
        a=abs(math.sin(q*8)); L=dict(raiz=v3(0,.98,0),boca='sonrisa',cejas=(.8,-.2),parp=.2,cab=(-3,6,0),mundo=1,manoI=v3(-.015,.86,.20),codoI=v3(.02,.95,-.2),punI='puno',manoD=v3(-.46,.86,.12),codoD=v3(-.7,.9,-.1),punD='abierta'); S=dict(raiz=v3(0,.98,0),boca='sonrisa',cejas=(.8,-.3),parp=.24,cab=(-3,-6,0),mundo=1,manoD=v3(.02,.875,.21),codoD=v3(-.02,.95,-.2),punD='abierta',manoI=v3(.46,.86,.12),codoI=v3(.7,.9,-.1),punI='abierta'); leo(E,L,LEOE,sitio=(-.23,0,.14)); sara(E,S,SARAC,sitio=(.23,0,.14))
        z=sm(rr/3.); c=camx(v3(0,1.66+.12*z,3.62+.35*z)+tem(t,.002+.012*math.exp(-u*9)),(0,1.33,0),40); f=pinta(E,c,telonh('n_nav',c,HZ['n_nav'],1.12,2.6,.98,cx=.5),n,luz=(-.35,.95,.55),contra=(.9,.35,-.35),centro=(0,1.,-.4),radio=1.9)
        es=reb((rr-TT[k])/.14); letras(c2,('2','12','48')[k],540,235,240,esc=es,rot=-4,col='#ffcf4a'); letras(c2,'TRABAJADORES',540,372,100,rot=-3); f=entra(p.sobre(f),rr)
    return final(sale(f,t,e12.dur),i)
e12.dur=4.9
# --- 13. el golpe
def luces(f,c,Ps,am=(.40,.26,.19),lu=(.62,.98,1.18),r=620): # varias lámparas a la vez: [(punto, fuerza)]
    g=np.zeros((H,W),np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    for P,k,rr in Ps:
        if k<=0: continue
        x,y,_=pantalla(c,P); d=((xx/Q-x)**2+(yy/Q-y)**2)/(rr*rr); g=np.maximum(g,np.exp(-d*1.5)*k)
    g=g[...,None]; f=np.clip(f.astype(np.float32)*(np.float32(am)*(1-g)+np.float32(lu)*g),0,255)
    for P,k,rr in Ps:
        if k>0: x,y,_=pantalla(c,P); d=((xx/Q-x)**2+(yy/Q-y)**2)/(rr*rr*.12); f=f+np.exp(-d*1.6)[...,None]*np.float32([50,125,205])*.55*k
    return np.clip(f,0,255).astype(np.uint8)
def devuelto(c): c.drawRect(skia.Rect.MakeWH(512,300),pin(CARTON)); c.save(); c.translate(256,150); c.rotate(-9); a=fuente('londrina',112); w=a.measureText('DEVUELTO'); c.drawRect(skia.Rect.MakeXYWH(-w/2-18,-66,w+36,128),pin('#b8261e',255,12)); c.drawString('DEVUELTO',-w/2,40,a,pin('#b8261e')); c.restore()
LUZP=[(-.80,-.75),(.80,-.70),(-.52,-1.35),(.55,-1.40),(-1.02,-1.95),(1.0,-1.95),(.02,-1.75),(-.36,-2.4),(.42,-2.45)]
def e13(t,i):
    q=dos(t); n=int(t*15); T1,T2,T3=2.0,4.05,5.0; E=Escena(); suelo(E,solo=1); lle=sm((q-T1)/.55); se=sm((q-T1-.55)/.35); mi=sm((q-T1-1.0)/.25); on=q>=T3-.45; ha=int(q*8)%2
    B=T(-.30,0,-.34); cajac(E,T(-.36,0,-.36)@RY(5),(.22,.17,.16),0,eti=('dev',devuelto)); cajac(E,T(.18,0,-.40)@RY(-6),(.21,.16,.15),0,eti=('dev',devuelto)); cajac(E,T(-.12,.33,-.40)@RY(3),(.20,.14,.15),0,eti=('dev',devuelto)); cajac(E,T(.74,0,-.30)@RY(-14),(.17,.13,.14),0,eti=('dev',devuelto))
    L=dict(raiz=v3(0,.150,0),espalda=22-12*mi,pieI=v3(.17,.075,.46),pieD=v3(-.15,.075,.42),rodI=v3(.24,.62,.32),rodD=v3(-.24,.62,.30),mundo=1,manoI=v3(-.12,.50,.42),manoD=v3(-.46,.50,.40),codoI=v3(.02,.42,.12),codoD=v3(-.66,.42,.12),punI='abierta',punD='abierta',cab=(24-20*mi,18*mi,0),boca='triste' if q<T1+1.5 else ('sonrisita' if q>T2 else 'seria'),cejas=(.6,-.9+.6*mi),parp=.46-.2*mi,mira=(.5*mi,-.5+.4*mi)); 
    if T1+1.02<q<T1+1.55 and ha: L['boca']='abierta'
    leo(E,L,dict(LEOE,sc=1),sitio=(-.29,0,0),rumbo=8,parpadeo=(1.1,3.4),t=q)
    if q>=T1:
        sx=mix(1.25,.27,lle); w_=anda(lle*1.6,A=.20) if lle<1 else {}; S=dict(raiz=v3(0,mix(.98,.150,se),-.02*se),espalda=8+4*se,cab=(4,mix(-20,-24,se),4),mira=(-.6,-.1),boca='sonrisita',cejas=(.6,-.4),parp=.22,mundo=1,brI=(12,8,0,30)); S.update({k_:v_ for k_,v_ in w_.items() if k_ in('pieI','pieD','piI','piD')})
        if se>.0: S.update(pieI=v3(.14,.075,.44*se+.02),pieD=v3(-.16,.075,.42*se+.02),rodI=v3(.22,.62,.30),rodD=v3(-.20,.62,.32))
        if T2-.02<q<T2+.55 and ha: S['boca']='abierta'
        yl=mix(.98,.46,se); lp=v3(sx-.17,yl,mix(.22,.42,se)); S.update(manoD=lp+v3(-.050,.02,.02),manoI=lp+v3(.075,.02,.0),codoD=v3(sx-.30,yl-.1,.05),codoI=v3(sx+.30,yl-.1,.05),punD='abierta',punI='abierta',giD=(40,-30,0),giI=(40,-30,0)); sara(E,S,dict(SARAC,sc=1),sitio=(sx,0,0),rumbo=mix(-60,-10,se)); LP=lampara(E,T(*lp),1. if on else 0.,.92)
    Ps=[(LP,1.,560)] if on else []; ab=sm((t-T3+.15)/1.1); luz_n=0
    for j,(x,z0) in enumerate(LUZP):
        ta=T3+.28+.20*j
        if q>=ta-.12:
            D=dict(raiz=v3(0,.98,0),boca='sonrisita' if j%3 else 'sonrisa',cejas=(.6,-.2),parp=.2,cab=(2,-x*10,0),mundo=1,manoD=v3(x-.055,1.10,z0+.30),manoI=v3(x+.055,1.10,z0+.30),codoD=v3(x-.4,.95,z0+.05),codoI=v3(x+.4,.95,z0+.05),punD='abierta',punI='abierta',giD=(40,-30,0),giI=(40,-30,0)); curr(E,j,D,sitio=(x,0,z0),capa=1); P=lampara(E,T(x,1.09,z0+.32),1. if q>=ta else 0.,.86,capa=1); u=q-ta; Ps.append((P,(1.25 if 0<=u<.08 else 1.)*(q>=ta),330)); luz_n+=q>=ta
    c=camx(v3(.0,mix(.98,1.50,ab),mix(2.75,4.30,ab)-.10*sm(t/2.))+tem(t,.002),(0,mix(.72,.96,ab),mix(0,-.5,ab)),40); f=pinta(E,c,telonh('n_mue',c,HZ['n_mue'],1.14,3.,.9,cx=.5),n,luz=(-.40,.85,.55) if not on else (.10,.45,.95),contra=(.9,.4,-.4),centro=(0,.8,-.6),radio=2.0); f=luces(f,c,Ps,am=(.62,.44,.34) if not on else (.46,.31,.24))
    p=Papel(); c2=p.c; rotulo(c2,'Y un día',540,250,120,t,-.05,T1-.1); rotulo(c2,'todo se paró.',540,385,150,t,.45,T1-.1,col='#ffcf4a'); dice(c2,'¿Otra vez\ndesde cero?',385,330,102,(-35,190),t,T1+1.0,T2-.06,n); dice(c2,'Otra vez.',690,330,128,(30,190),t,T2,T3+.1,n); rotulo(c2,'No estábamos solos.',540,1500,98,t,T3+.75,9,col='#ffcf4a')
    f=p.sobre(f); return final(sale(entra(f,t),t,e13.dur),i)
e13.dur=7.6
# --- 14. el mundo
TIE=[np.float32(p_) for p_ in json.load(open('/home/user/gimnasio/m/tierra.json'))]
CIU=[(-3.7,40.4),(-9.1,38.7),(2.35,48.85),(12.5,41.9),(-.1,51.5),(13.4,52.5),(4.9,52.4),(-6.3,53.3),(-74.,40.7),(-99.1,19.4),(-74.1,4.7),(-77.,-12.),(-70.7,-33.4),(-58.4,-34.6)]
def esf(lon,lat,l0,b0): a=np.radians(lon)-math.radians(l0); p=np.radians(lat); b=math.radians(b0); return np.cos(p)*np.sin(a),math.cos(b)*np.sin(p)-math.sin(b)*np.cos(p)*np.cos(a),math.sin(b)*np.sin(p)+math.cos(b)*np.cos(p)*np.cos(a)
def globo(c2,X,Y,R,l0,b0,t,luz):
    c2.drawCircle(X,Y,R,pin('#1f6a72')); c2.save(); cl_=skia.Path(); cl_.addCircle(X,Y,R); c2.clipPath(cl_,True)
    for k in range(-60,61,30): x,y,z=esf(np.linspace(-180,180,121),np.full(121,float(k)),l0,b0); trazo(c2,X+R*x,Y-R*y,z>0,'#3f8f93',4)
    for k in range(-180,180,30): x,y,z=esf(np.full(61,float(k)),np.linspace(-85,85,61),l0,b0); trazo(c2,X+R*x,Y-R*y,z>0,'#3f8f93',4)
    for q_ in TIE:
        x,y,z=esf(q_[:,0],q_[:,1],l0,b0)
        if z.max()<=0: continue
        r_=np.hypot(x,y)+1e-6; at=z<0; x=np.where(at,x/r_,x); y=np.where(at,y/r_,y); P=np.stack([X+R*x,Y-R*y],1); d=np.hypot(*(P.max(0)-P.min(0)))
        if d<7: continue
        p=skia.Path(); p.addPoly([skia.Point(float(a),float(b)) for a,b in P],True); c2.drawPath(p,pin('#e9c36a')); c2.drawPath(p,pin(TINTA,255,5 if d>60 else 3))
    so=skia.Path(); so.addCircle(X,Y,R*1.02); lu=skia.Path(); lu.addCircle(X-R*.20,Y-R*.16,R*1.0); c2.drawPath(skia.Op(so,lu,skia.PathOp.kDifference_PathOp),pin('#0c1a20',120)); c2.restore(); c2.drawCircle(X,Y,R,pin(TINTA,255,15))
    ax,ay,az=[float(v_) for v_ in esf(np.float32(CIU[0][0]),np.float32(CIU[0][1]),0,0)]
    pr=lambda v_: v_ # puntos 3D fijos: se giran con la misma base
    for k,(lo,la) in enumerate(CIU):
        u=cl((t-luz(k)+.28)/.28)
        if u<=0: continue
        if k:
            a=np.float64([math.cos(math.radians(CIU[0][1]))*math.cos(math.radians(CIU[0][0])),math.cos(math.radians(CIU[0][1]))*math.sin(math.radians(CIU[0][0])),math.sin(math.radians(CIU[0][1]))]); b=np.float64([math.cos(math.radians(la))*math.cos(math.radians(lo)),math.cos(math.radians(la))*math.sin(math.radians(lo)),math.sin(math.radians(la))]); w=math.acos(np.clip(a@b,-1,1)); s_=np.linspace(0,u,40)[:,None]; g=(np.sin((1-s_)*w)*a+np.sin(s_*w)*b)/math.sin(w); al=1+.30*min(1,w)*np.sin(np.pi*s_[:,0]); x,y,z=esf(np.degrees(np.arctan2(g[:,1],g[:,0])),np.degrees(np.arcsin(np.clip(g[:,2],-1,1))),l0,b0); x=x*al; y=y*al; vis=(z>0)|(np.hypot(x,y)>1); trazo(c2,X+R*x,Y-R*y,vis,TINTA,13); trazo(c2,X+R*x,Y-R*y,vis,'#ffcf4a',7)
        x,y,z=[float(v_) for v_ in esf(np.float32(lo),np.float32(la),l0,b0)]; e=reb((t-luz(k))/.16)
        if z>0 and e>.02:
            px,py=X+R*x,Y-R*y; r_=(21 if k else 27)*e; q_=pin('#ffd45e',150); q_.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,24*Q)); c2.drawCircle(px,py,r_*2.4,q_); c2.drawCircle(px,py,r_,pin('#fff0b0')); c2.drawCircle(px,py,r_,pin(TINTA,255,6))
            for j in range(8): a_=j*math.pi/4+.2; c2.drawLine(px+math.cos(a_)*r_*1.45,py+math.sin(a_)*r_*1.45,px+math.cos(a_)*r_*2.0,py+math.sin(a_)*r_*2.0,pin('#ffcf4a',255,6))
def trazo(c2,x,y,vis,col,w):
    p=skia.Path(); ab=False
    for a,b,v in zip(x,y,vis):
        if not v: ab=False; continue
        (p.lineTo if ab else p.moveTo)(float(a),float(b)); ab=True
    c2.drawPath(p,pin(col,255,w))
RCA=[(458,774,72),(1636,774,72)] # llantas del camión
def e14(t,i):
    n=int(t*15); T1=1.35; z=sm(t/3.2); luz=lambda k: .25 if k==0 else T1+.05+.115*(k-1); l0=mix(2,-44,sm((t-.7)/2.3)); b0=mix(40,12,sm((t-.7)/2.3)); f=degr('#173a44','#0a1116'); p=Papel(); c2=p.c; R_=random.Random(5)
    for k in range(70): a=R_.random()*6.28; x_,y_=R_.uniform(0,1080),R_.uniform(0,1500); c2.drawCircle(x_,y_,R_.uniform(1.5,4.5)*(.7+.3*math.sin(t*6+a)),pin('#e9f3ee',170))
    globo(c2,540,mix(1010,960,z),mix(760,450,z),l0,b0,t,luz)
    c2.drawRect(skia.Rect.MakeXYWH(-20,1700,1120,260),pin('#2a2d34')); c2.drawRect(skia.Rect.MakeXYWH(-20,1700,1120,260),pin(TINTA,255,14)); [c2.drawRoundRect(skia.Rect.MakeXYWH(-160+((k*220-t*0)%1320),1812,120,16),6,6,pin('#e9c36a')) for k in range(6)]
    f=p.sobre(f)
    for k in range(4): x=-420+(t-.15-.86*k)*1150; f=pega(sombra(f,x,1766,300,22,.6),'camion',x,1782+3*math.sin(t*40+k),620,giro=.4*math.sin(t*22+k),des=12,rueda=(-t*900,RCA)) if -400<x<1500 else f
    p=Papel(); c2=p.c; k=sum(t>=luz(j) for j in range(14))
    if t<T1: letras(c2,'120',540,215,220,esc=reb(t/.16)*(1-ent((t-T1+.09)/.09)),rot=-4,col='#ffcf4a'); letras(c2,'TRABAJADORES',540,345,96,rot=-3,esc=1-ent((t-T1+.09)/.09))
    else: letras(c2,str(k),540,215,230,esc=(1+.18*math.exp(-max(0,t-luz(max(0,k-1)))*16))*reb((t-T1)/.12),rot=-4,col='#ffcf4a'); letras(c2,'PAÍSES' if k>1 else 'PAÍS',540,350,104,rot=-3)
    f=p.sobre(f); return final(sale(entra(f,t),t,e14.dur),i)
e14.dur=3.9
# --- 15. mi padre
def lagrima(c2,c,M4,u,s=1): x,y,_=pantalla(c,(M4@np.r_[s*.040,.105-.085*u,.118,1])[:3]); gota(c2,x,y,15,0,1.) if 0<u<1 else None
AB_=[(1.30,.0,.11),(1.15,.20,.10),(0,60,0),(-40,0,0)] # manos del padre en el abrazo: altura, lado, fondo y giros
def e15(t,i):
    q=dos(t); n=int(t*15); T1,T2,T3=1.35,2.75,3.05; E=Escena(); suelo(E,solo=1); ha=int(q*8)%2; ab=sm((q-T2)/.30); rs=q-T2
    if q<T3-.0:
        an=anda((q-T2)*1.6,A=.18) if q>T2 else {}
        F=dict(raiz=v3(0,.98,0),espalda=7,cab=(20 if q<T1 else 6,12,0),mira=(.2,-.7) if q<T1 else (.6,.1),boca='triste' if q<T1 else ('abierta' if ha and q<T1+.85 else 'triste'),cejas=(.7,-1.),parp=.40 if q<T1 else .22,mundo=1,manoI=v3(-.22,.92,.24),manoD=v3(-.38,.92,.20),codoI=v3(-.02,.9,-.02),codoD=v3(-.72,.9,-.02),punI='puno',punD='abierta',barba=1.)
        padre(E,F,sitio=(-.34,0,0),rumbo=42); L=dict(raiz=v3(0,.98,0),cab=(2,-10,0),mira=(-.6,.1),boca='seria' if q<T1+.55 else 'o' if q<T2-.1 else 'sonrisita',cejas=(.6,-.2) if q<T1+.5 else (1.1,-.6),parp=.24 if q<T1+.5 else .06,brI=(10,10,0,22),brD=(10,10,0,22),punI='abierta',punD='abierta'); L.update({k_:v_ for k_,v_ in an.items() if k_ in('pieI','pieD','piI','piD')})
        if q>T2-.05: L.update(brI=(40*ab,35*ab,0,30),brD=(40*ab,35*ab,0,30))
        leo(E,L,LEOB,sitio=(mix(.36,.16,ab),0,.06*ab),rumbo=-48)
        z=sm(t/2.8); c=camx(v3(.0,1.50,2.95-.25*z)+tem(t,.002),(0,1.36,0),40); wf=None
    else:
        r=q-T3; ap=reb(r/.22); a_=48; d=v3(math.sin(math.radians(a_)),0,math.cos(math.radians(a_))); e_=v3(-d[2],0,d[0]); Pf=v3(-.13,0,-.10)+e_*.075; Pl=Pf+d*.335-e_*.15; nf=v3(0,1,0); me2=lambda P,y,l,o: P+d*o+e_*l+nf*y; me=lambda P,dd,y,l: P+dd*(-.128)+e_*l+nf*y
        wf=padre(E,dict(raiz=v3(0,.98,0),espalda=10,ladeo=0,cab=(4,-6,-9),boca='sonrisita' if r>.5 else 'triste',cejas=(.9,-1.),parp=.93,barba=1.,mundo=1,manoI=me2(Pl,*AB_[0])+v3(0,.012*math.sin(q*9)*(r>.6),0),manoD=me2(Pl,*AB_[1]),giI=AB_[2],giD=AB_[3],codoI=Pf+d*.16-e_*.36+nf*1.05,codoD=Pf+d*.16+e_*.38+nf*.95,punI='abierta',punD='abierta'),sitio=tuple(Pf),rumbo=a_)
        leo(E,dict(raiz=v3(0,.98,0),espalda=9,cab=(8,0,10),boca='sonrisita',parp=.95,cejas=(.7,-.6),mundo=1,manoI=me(Pf,d,1.22,-.05),manoD=me(Pf,d,1.02,-.0),codoI=Pl-d*.16+e_*.40+nf*1.15,codoD=Pl-d*.16-e_*.36+nf*1.0,punI='abierta',punD='abierta'),LEOB,sitio=tuple(Pl),rumbo=a_+180)
        z=sm(r/1.8); c=camx(v3(-.02,1.55,2.25-.28*z)+tem(t,.002+.006*math.exp(-r*8)),(-.02,1.40,0),40)
    f=pinta(E,c,telonh('n_edi2',c,HZ['n_edi2'],1.10+.10*sm(t/5.),3.,.95,cx=.5),n,luz=(-.45,.85,.55),contra=(.95,.45,-.30),centro=(0,1.1,0),radio=1.3); f=np.clip(f.astype(np.float32)*np.float32([.90,1.0,1.06]),0,255).astype(np.uint8)
    p=Papel(); c2=p.c; rotulo(c2,'Un día vino\nmi padre.',540,1500,124,t,-.05,T1-.1); dice(c2,'Me equivoqué,\nhijo.',440,280,108,(-110,200),t,T1,T2+.05,n)
    if wf is not None: rotulo(c2,'No hizo falta\ndecir nada más.',540,1490,116,t,T3+.55,9,col='#ffcf4a'); lagrima(c2,c,wf['cab'],(r-.75)/.7,1)
    f=p.sobre(f); return final(sale(entra(f,t),t,e15.dur),i)
e15.dur=5.3
# --- 16. la casa
def llave(E,M4,k=1.7): h=E.hueso(M4); m=pasta(E,'laton','#c9963e',bri=.9,brt=.92); E.toro(E.grupo(),m,h,(0,-.030*k,0),.026*k,.0055*k,180,0,RX(90),ez=1.,capa=3); [(E.caja(E.grupo(),m,h,(s*.018*k,-.105*k,.004*s),(.0075*k,.050*k,.004*k),.002,rot=RZ(s*12),capa=3),E.cil(E.grupo(),m,h,(s*.008*k,-.066*k,.004*s),.020*k,.005*k,.002,rot=RX(90),capa=3)) for s in(1,-1)]
def porcion(E,M4,k=1.): h=E.hueso(M4); E.cono(E.grupo(),pasta(E,'queso','#f2c24e'),h,(0,-.085*k,0),(0,.055,0),.008,.052,0,ez=.18,capa=3); E.cap(E.grupo(),pasta(E,'masa','#d99a4a'),h,(-.050,.062,0),(.050,.062,0),.016,capa=3) if hasattr(E,'cap') else E.cono(E.grupo(),pasta(E,'masa','#d99a4a'),h,(-.050,.062,0),(.050,.062,0),.016,.016,0,capa=3); [E.cil(E.grupo(),pasta(E,'pepe','#c2382a'),h,(x,y,.010),.014,.003,.001,rot=RX(90),capa=3) for x,y in((-.016,.026),(.018,-.004))]
def e16(t,i):
    q=dos(t); n=int(t*15); T1=1.75; E=Escena(); p=Papel(); c2=p.c
    if t<T1:
        suelo(E,m='suelo',solo=1); sac=math.sin(q*26)*(q>.45); A=dict(raiz=v3(0,.98,0),cab=(-8,-6,0),boca='',mundo=1,manoD=v3(-.015,.86,.02),codoD=v3(.06,1.0,-.30)); leo(E,dict(raiz=v3(0,.98,0),cab=(-6,14,0),boca='sonrisa',mundo=1,manoD=v3(.02,.865,.0),codoD=v3(.02,1.,.32),manoI=v3(-.50,mix(.95,1.86,reb((q-.25)/.22)),.02),codoI=v3(-.66,1.45,.10),punI='puno',punD='puno'),LEOB,sitio=(-.23,0,0),rumbo=184); mk=v3(-.50,mix(.95,1.86,reb((q-.25)/.22)),.02); llave(E,T(*(mk+v3(.062,-.030,.10)))@RZ(16*sac),2.0); sara(E,dict(raiz=v3(0,.98+.03*abs(math.sin(q*9))*(q>.6),0),cab=(-6,-16,6),boca='sonrisa',mundo=1,manoI=v3(-.01,.87,.02),codoI=v3(.02,1.,.32),punI='abierta',brD=(10,10,0,18),punD='abierta'),SARAB,sitio=(.23,0,.02),rumbo=176)
        z=sm(t/1.8); c=camx(v3(0,1.30,3.75-.25*z)+tem(t,.002),(0,1.24,0),40); f=pinta(E,c,telonh('n_cas',c,HZ['n_cas'],1.06+.06*z,1.6,1.,cx=.5),n,luz=(.45,.85,.45),contra=(-.6,.6,-.8),centro=(0,1.,0),radio=1.3); rotulo(c2,'Nos compramos\nuna casa.',540,215,126,t,-.05,9); x,y,_=pantalla(c,mk)
        if q>.5: destello(c2,x+52,y+92,64*abs(math.sin((q-.5)*5)),1.,20); onom(c2,'¡CLIN CLIN!',262,790,84,sep=1.30,esc=reb((t-.5)/.12)*(1-ent((t-1.3)/.1)),n=n,rot=-12)
        f=entra(p.sobre(f),t)
    else:
        r=q-T1; rr=t-T1; suelo(E,solo=1); mor=int(q*3)%2; T2=1.75
        L=dict(raiz=v3(0,.155,0),espalda=8,rodI=v3(.33,.18,.26),rodD=v3(-.33,.18,.26),pieI=v3(-.11,.075,.36),pieD=v3(.12,.075,.28),cab=(4,mix(4,24,sm((r-T2)/.2)),0),mira=(mix(0,.6,sm((r-T2)/.2)),-.1),boca='mastica' if r<T2 and not mor else ('sonrisita' if r<T2 else 'sonrisa'),cejas=(.6,-.2),parp=.24,mundo=1,manoD=v3(-.42,.52,.30),codoD=v3(-.64,.38,.02),punD='agarra',manoI=v3(-.06,.24,.34),codoI=v3(.0,.42,.02),punI='abierta'); w=leo(E,L,dict(LEOB,sc=1),sitio=(-.33,0,0),rumbo=12)
        S=dict(raiz=v3(0,.155,0),espalda=6,rodI=v3(.32,.18,.26),rodD=v3(-.32,.18,.26),pieI=v3(-.11,.075,.25),pieD=v3(.12,.075,.34),cab=(2+3*math.sin(q*3),mix(-6,-26,sm((r-T2+.1)/.2)),4),mira=(mix(0,-.6,sm((r-T2+.1)/.2)),-.1),boca=('abierta' if int(q*8)%2 else 'sonrisa') if T2+.05<r<T2+.55 else 'sonrisa',cejas=(.8,-.4),parp=.26 if r<T2+.5 else .5,mundo=1,manoI=v3(.52,.60,.28),codoI=v3(.68,.40,.02),punI='agarra',manoD=v3(.14,.24,.34),codoD=v3(.04,.42,.02),punD='abierta'); v=sara(E,S,dict(SARA,csup='#f3ead8',larga='#f3ead8',sc=1),sitio=(.35,0,0),rumbo=-12)
        pizza(E,.0,.0,.555); porcion(E,w['manoD']@T(0,.075,.05)@RX(-18)@RZ(180),1.); porcion(E,v['manoI']@T(0,.075,.05)@RX(-18)@RZ(180),1.); cajac(E,T(.0,0,-.50)@RY(4),(.23,.18,.17)); cajac(E,T(.02,.362,-.50)@RY(-7),(.18,.13,.15)); LP=lampara(E,T(.01,.624,-.48),1.,1.25); cajac(E,T(.92,0,-.62)@RY(-14),(.20,.16,.15)); cajac(E,T(-.95,0,-.60)@RY(12),(.19,.15,.15))
        z=sm(rr/3.); c=camx(v3(.0,.96,2.72-.20*z)+tem(t,.002),(0,.58,0),40); f=contraluz(E,c,telonh('n_vac',c,HZ['n_vac'],1.10,2.0,.96,cx=.5),n,luz=(.55,.75,.45),contra=(-.8,.45,-.45),sol=(.10,.62,-1.),op=.50,centro=(0,.5,.1),radio=1.2); f=halo(f,c,LP,430,.34)
        rotulo(c2,'Sin sofá, sin mesa,\nsin nada.',540,205,108,t,T1+.10,T1+T2-.05); dice(c2,'Con todo.',650,330,138,(40,190),t,T1+T2,9,n); x,y,_=pantalla(c,v3(.02,.78,.1)); amores(c2,t,T1+T2+.55,x,y,5,4,420,36); f=entra(p.sobre(f),rr)
    return final(sale(f,t,e16.dur),i,tono=(.96,1.,1.05) if t>=T1 else None)
e16.dur=4.9
# --- 19. la playa de verdad
HPL=705/1420. # horizonte de n_pla2 (672x1420)
_pm={}
def playa(t,c,z=1.06,cx=.5,osc=1.,tinte=None,am=7.,des=0.): # la playa con el mar respirando y las palmeras meciéndose; devuelve también los puntos de agua para los brillos
    d=c['R'][2]; Yh=proy(c,c['o']+np.array([d[0],0.,d[2]]))[1]; a=fondo('n_pla2',des); m=fondo('n_plam',0.); ah,aw=a.shape[:2]; e0=max(W/aw,H/ah); e=max(e0*z,Yh/(HPL*ah),(H-Yh)/((1-HPL)*ah)); mm=W/(2*e*aw); cx=min(max(cx,mm),1-mm); cy=HPL-(Yh-H/2)/(e*ah)
    f=encuadra(a,cx,cy,e/e0,W,H); k=encuadra(m,cx,cy,e/e0,W,H)[...,0].astype(np.float32)/255; k=np.minimum(k,cv2.GaussianBlur(k,(0,0),7*Q)); k=np.clip(k*1.6-.6,0,1)
    s=1300/672.*e; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); U=(xx-W/2)/s+cx*672; V=(yy-H/2)/s+cy*1420; Y=(yy-Yh)/Q; pe=np.clip(Y/330,0,1)
    dx=Q*am*k*(.35+pe)*np.sin(Y/(8+24*pe)+t*2.4+np.sin(U/95)*.8); dy=Q*am*.5*k*(.30+pe)*np.sin(U/(36+44*pe)+t*1.7+Y/40)
    for cu,cv_,R_,A,w_,fa in((180,190,250,.017,1.25,0.),(215,432,185,.021,1.5,1.3)):
        r=np.sqrt((U-cu)**2+(V-cv_)**2)/R_; g=np.exp(-r**5); th=A*(math.sin(t*w_+fa)+.35*math.sin(t*w_*2.3+fa*2)); dx+=s*g*th*-(V-cv_); dy+=s*g*(th*(U-cu)+1.5*np.clip(r,0,1)*np.sin(t*3.0+U/24+fa))
    f=cv2.remap(f,np.float32(xx+dx),np.float32(yy+dy),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if osc!=1 or tinte: f=np.clip(f.astype(np.float32)*osc*(np.float32(tinte) if tinte else 1),0,255).astype(np.uint8)
    if 'p' not in _pm: q_=cv2.imread(FG+'n_plam.png')[...,0]; ys,xs=np.where(q_>250); o_=(ys>714); _pm['p']=np.stack([xs[o_],ys[o_]],1).astype(np.float32)
    return f,(lambda u,v: (((u-cx*672)*s+W/2)/Q,((v-cy*1420)*s+H/2)/Q))
def brillos(c2,t,pro,n=26,sem=2,op=.9): # destellos del sol sobre el agua
    R=random.Random(sem); P=_pm['p']
    for k in range(n):
        u,v=P[R.randrange(len(P))]; f_=R.uniform(3,7); ta=R.uniform(10,24); x,y=pro(u,v); g=max(0,math.sin(t*f_+k*1.7))
        if -30<x<1110 and g>.05: destello(c2,x,y,ta*g*(.55+.6*min(1,(v-705)/150)),op,0)
def e19(t,i):
    q=dos(t); n=int(t*15); T1=1.25; E=Escena(); p=Papel(); c2=p.c
    if t<T1:
        u=ent(cl((t-.45)/(T1-.45)),2); suelo(E,solo=1); playeros(E,q,aire=-.6); cartel(E,'pla',fplaya(),T(0,1.52,-.92),(.60,.3516)); [E.caja(E.grupo(),pasta(E,'celo','#e6d7a8'),0,(s*.56,1.86,-.905),(.07,.025,.004),.002,rot=RZ(s*-38),capa=1) for s in(1,-1)]; cajac(E,T(.60,0,-.36)@RY(-8),(.15,.16,.14)); ventilador(E,.63,-.30,t,.325); lampara(E,T(-.80,.0,.30),1.,1.5)
        c=camx(v3(.0,mix(1.02,1.52,u),mix(3.2,-.10,u))+tem(t,.002),(0,mix(.86,1.52,u),mix(0,-.92,u)),40); f=pinta(E,c,telonh('n_pis',c,HZ['n_pis'],1.12,3.,.92,cx=.5),n,luz=(-.45,.85,.55),contra=(.9,.35,-.35),centro=(0,.9,.0),radio=1.5); f=np.clip(f.astype(np.float32)*(1+1.2*u**4),0,255).astype(np.uint8); rotulo(c2,'Y la playa…',540,1530,132,t,-.05,T1-.05); f=entra(p.sobre(f),t)
    else:
        rr=t-T1; suelo(E,solo=1); w,v=playeros(E,q,aire=-.55); sombrilla(E,.02,-.42,1.86,.66,-5); z=sm(rr/3.); c=camx(v3(.0,1.02,3.05+.35*z)+tem(t,.002),(0,.86+.04*z,0),40); f,pro=playa(t,c,1.10-.05*z,cx=.42); pb=Papel(); brillos(pb.c,t,pro,30)
        for k,(x0,y0,f_) in enumerate(((150,250,1.),(560,120,.7),(800,205,.8))): x=x0+rr*46*f_; a=math.sin(t*7*f_+k); g=skia.Path(); g.moveTo(x-46*f_,y0-22*a*f_); g.quadTo(x-20*f_,y0-26*f_,x,y0); g.quadTo(x+20*f_,y0-26*f_,x+46*f_,y0-22*a*f_); pb.c.drawPath(g,pin(TINTA,255,9*f_))
        f=pb.sobre(f); f=pinta(E,c,f,n,luz=(.35,.95,.40),contra=(-.8,.5,-.5),centro=(0,.7,.2),radio=1.3); rotulo(c2,'…dejó de ser\nun póster.',540,1500,128,t,T1+.55,9,col='#ffcf4a')
        f=p.sobre(f); f=np.clip(f.astype(np.float32)*(1+1.3*(1-sm(rr/.28)))+70*(1-sm(rr/.28)),0,255).astype(np.uint8)
    return final(sale(f,t,e19.dur),i,tono=(1.0,1.02,1.03) if t>=T1 else None)
e19.dur=4.2
# --- 20. la caja número uno
def e20(t,i):
    q=dos(t); n=int(t*15); T1,T2,T3=1.35,3.15,4.45; E=Escena(); ha=int(q*8)%2; p=Papel(); c2=p.c; et=('ped1',etiq('PEDIDO Nº 1','Para: Sara')); mats(E); JE=dict(SARA,csup='#f3ead8',larga='#f3ead8')
    if t<T1 or t>=T2:
        suelo(E,solo=1); [cajac(E,T(x,y,z0)@RY(ro),d) for x,y,z0,ro,d in((-.95,0,-.55,10,(.21,.17,.16)),(-.93,.342,-.56,-5,(.18,.14,.15)),(-.52,0,-.72,-6,(.20,.16,.15)),(.98,0,-.62,-12,(.21,.17,.16)),(.98,.342,-.62,4,(.17,.13,.14)))]
    if t<T1:
        su=reb((q-.25)/.35); cajac(E,T(-.16,0,.30)@RY(6),(.30,.21,.21),abre=1.,logo=1); h_=mix(.62,1.06,su); L=dict(raiz=v3(0,.98-.10*(1-su),-.06),espalda=30*(1-su)+6,cab=(mix(22,14,su),4,0),boca='seria' if su<.6 else 'o',cejas=(.5,-.1) if su<.6 else (1.,-.4),parp=.2,mira=(0,-.5),mundo=1,manoI=v3(.005,h_,.30),manoD=v3(-.325,h_,.30),codoI=v3(.24,.95,.0),codoD=v3(-.56,.95,.0),punI='abierta',punD='abierta',giI=(0,40,0),giD=(0,-40,0)); leo(E,L,LEOB,sitio=(-.16,0,-.02),rumbo=4); cajac(E,T(-.16,h_-.10,.33)@RY(4),(.145,.095,.10),0,eti=et)
        S=dict(raiz=v3(0,.98,0),cab=(4,26,0),boca='sonrisita',cejas=(.5,-.2),parp=.25,mira=(.3,0),mundo=1,manoI=v3(.74,.98,.12),manoD=v3(.42,.98,.12),codoI=v3(.95,.95,-.1),codoD=v3(.26,.95,-.1),punI='abierta',punD='abierta'); sara(E,S,JE,sitio=(.58,0,-.20),rumbo=20); cajac(E,T(.58,.88,.10)@RY(6),(.15,.10,.11))
        z=sm(t/1.4); c=camx(v3(.15,1.46,3.34-.20*z)+tem(t,.002),(.15,1.20,0),40); f=contraluz(E,c,telonh('n_vac',c,HZ['n_vac'],1.12,2.2,.98,cx=.5),n,luz=(.55,.8,.45),contra=(-.8,.45,-.45),sol=(.10,.62,-1.),op=.50,centro=(0,.9,.1),radio=1.4); rotulo(c2,'Y deshaciendo cajas',540,225,100,t,-.05,9); f=entra(p.sobre(f),t)
    elif t<T2:
        r=q-T1; rr=t-T1; E.caja(E.grupo(),E.nm['madera'],0,(0,-.045,.10),(2.,.03,.36),.01,capa=3); M_=T(0,0,0)@RY(-3+2*sm(rr/1.8))@RX(-6); cajac(E,M_,(.20,.125,.13),0,eti=et); la=.012*math.sin(q*3); leo(E,dict(raiz=v3(0,.0,0),cab=(0,0,0),boca='',mundo=1,manoI=v3(.215,.10+la,.08),manoD=v3(-.215,.10+la,.08),codoI=v3(.46,.20,-.25),codoD=v3(-.46,.20,-.25),punI='abierta',punD='abierta',giI=(0,40,0),giD=(0,-40,0)),LEOB,sitio=(0,-.86,-.34),rumbo=0)
        z=sm(rr/1.9); c=camx(v3(.0,.33,.98-.12*z)+tem(t,.0015),(0,.12,0),40); f=pinta(E,c,telonh('n_vac',c,HZ['n_vac'],1.6,7.,.62,cx=.5),n,luz=(.35,.75,.65),contra=(-.8,.45,-.45),centro=(0,.1,0),radio=.7); R=random.Random(3)
        for k in range(26): u=cl(rr/1.7-R.random()*.25); x_=R.uniform(180,900)+R.uniform(-60,60)*u; y_=R.uniform(820,1250)-R.uniform(60,260)*u; c2.drawCircle(x_,y_,R.uniform(3,9),pin('#efe0bd',int(190*math.sin(math.pi*cl(u)))))
        rotulo(c2,'encontré el primer\npedido.',540,210,106,t,T1+.05,9); rotulo(c2,'Sin abrir.',540,1560,140,t,T1+.85,9,col='#ffcf4a'); f=entra(p.sobre(f),rr)
    else:
        r=q-T2; rr=t-T2; k=sm((q-T3+.05)/.22); L=dict(raiz=v3(0,.98,0),cab=(mix(14,2,sm((r-.35)/.2)),mix(4,30,sm((r-.35)/.2)),0),boca='o' if r<.7 else ('abierta' if ha and r<1.15 else ('o' if q<T3+1.0 else 'sonrisa')),cejas=(1.2,-.7),parp=.04 if q<T3+1.2 else .3,ojos=1.05,mira=(mix(0,.6,sm((r-.35)/.2)),mix(-.6,0,sm((r-.35)/.2))),mundo=1,manoI=v3(-.075,1.05,.30),manoD=v3(-.405,1.05,.30),codoI=v3(.14,.95,.0),codoD=v3(-.64,.95,.0),punI='abierta',punD='abierta',giI=(0,40,0),giD=(0,-40,0)); leo(E,L,LEOB,sitio=(-.24,0,-.02),rumbo=10); cajac(E,T(-.24,.95,.33)@RY(8),(.145,.095,.10),0,eti=et)
        S=dict(raiz=v3(0,.98+.012*k*math.sin(q*5),0),ladeo=-3*k,cab=(mix(6,2,k),mix(4,-32,k),mix(0,9,k)),boca='seria' if q<T3-.1 else ('abierta' if ha and q<T3+.95 else 'sonrisa'),cejas=(.4,-.1) if q<T3-.1 else (1.,-.4),parp=.25 if q<T3 or q>T3+.35 else .0,ojos=1.,mira=(mix(.2,-.7,k),-.05),mundo=1,manoI=v3(mix(.60,.70,k),mix(.98,1.12,k),mix(.14,.16,k)),manoD=v3(mix(.30,.22,k),mix(.98,1.12,k),mix(.14,.16,k)),codoI=v3(.86,.92,-.05),codoD=v3(.10,.92,-.05),punI='abierta',punD='abierta'); sara(E,S,JE,sitio=(.46,0,-.04),rumbo=-4)
        z=sm((q-T3)/.5); c=camx(v3(.10,1.50,2.98-.36*z)+tem(t,.002),(.10+.01*z,1.31+.03*z,0),40); f=contraluz(E,c,telonh('n_vac',c,HZ['n_vac'],1.12,2.4,.98,cx=.5),n,luz=(.55,.8,.45),contra=(-.8,.45,-.45),sol=(.10,.62,-1.),op=.50,centro=(0,1.1,.1),radio=1.2); dice(c2,'¿Eras… tú?',400,300,112,(-60,200),t,T2+.62,T3-.02,n); dice(c2,'Alguien tenía\nque ser la primera.',545,295,94,(145,190),t,T3+.05,9,n); x,y,_=pantalla(c,v3(.12,1.45,.2)); amores(c2,t,T3+1.0,x,y+330,6,9,260,38); f=entra(p.sobre(f),rr)
    return final(sale(f,t,e20.dur),i,tono=(.97,1.,1.04))
e20.dur=7.0
# --- 21. algo estable
def e21(t,i):
    q=dos(t); n=int(t*15); T1=2.75; E=Escena(); p=Papel(); c2=p.c
    if t<T1:
        suelo(E,solo=1); a=sm((q-.25)/.45); manos(E,q,a,LEOB,dict(SARA,csup='#f3ead8',larga='#f3ead8'),ab=1. if q>1.0 else 0.); cajac(E,T(.0,.0,-.62),(.26,.25,.17)); LP=lampara(E,T(.0,.505,-.58),1.,1.15)
        z=sm(t/2.8); c=camx(v3(.0,1.02,1.24-.14*z)+tem(t,.002),(.0,.62,.02),40); f=pinta(E,c,telonh('n_vac',c,HZ['n_vac'],1.5,8.,.55,cx=.5),n,luz=(.55,.6,.35),contra=(-.9,.35,-.35),centro=(0,.6,0),radio=1.2); f=penumbra(f,c,LP,1.,900,am=(.62,.50,.44)); f=halo(f,c,LP,420,.30); rotulo(c2,'Me dijeron:\n«Búscate algo estable»',540,210,84,t,-.05,9); f=entra(p.sobre(f),t)
    else:
        r=q-T1; rr=t-T1; suelo(E,solo=1); ap=sm((r-.35)/.5); 
        for quien,x,s,ro in((leo,-.21,1,0),(sara,.21,-1,0)):
            D=dict(raiz=v3(0,.145,0),espalda=6,ladeo=s*(-5*ap if s<0 else 3*ap),pieI=v3(.12,.09,.80),pieD=v3(-.12,.09,.80),rodI=v3(.16,.42,.42),rodD=v3(-.16,.42,.42),mundo=1,cab=(-2,0,(13*ap if s<0 else -6*ap)),boca=''); 
            if s>0: D.update(manoI=v3(x-.36,.05,.12),codoI=v3(x-.5,.35,.2),manoD=v3(.0,.06,.10),codoD=v3(.03,.34,.20),punI='abierta',punD='abierta')
            else: D.update(manoD=v3(x+.34,.05,.12),codoD=v3(x+.48,.35,.2),manoI=v3(.015,.085,.10),codoI=v3(-.03,.36,.2),punI='abierta',punD='abierta')
            quien(E,D,LEOB if s>0 else dict(SARA,csup='#f3ead8',larga='#f3ead8'),sitio=(x,0,0),rumbo=180)
        LP=lampara(E,T(-.60,.0,.20),1.,1.35); z=sm(rr/3.4); c=camx(v3(-.04,1.06,3.95-.34*z)+tem(t,.002),(-.04,.86,0),40); f,pro=playa(t,c,1.10+.05*z,cx=.46,tinte=(.62,.72,1.02),am=6.); pb=Papel(); brillos(pb.c,t,pro,26,6); f=pb.sobre(f); f=pinta(E,c,f,n,luz=(-.30,.55,-.75),contra=(.8,.5,.4),centro=(0,.6,0),radio=1.2); f=penumbra(f,c,LP,.9,820,am=(.66,.60,.72)); f=halo(f,c,LP,470,.55);  rotulo(c2,'Ya lo tenía.',540,300,176,t,T1+.45,9,col='#ffcf4a')
        fi=reb((t-T1-2.0)/.18)
        if fi>.02: letras(c2,'FIN',540,1620,200,esc=fi,rot=-4,col='#f4e6c8')
        f=p.sobre(f); f=entra(f,rr); k=cl((t-e21.dur+.55)/.5); f=np.clip(f.astype(np.float32)*(1-k),0,255).astype(np.uint8)
        return final(f,i,tono=(.96,.99,1.05))
    return final(f,i,tono=(.94,.99,1.05))
e21.dur=6.6
# --- 17. adiós al Clio, hola al sueño
_pf={}
def perfil(n,an): # contorno de arriba del recorte, a tamaño de pantalla
    k=(n,int(an))
    if k not in _pf:
        a=recorte(n); 
        if a is None: a=np.zeros((60,100,4),np.uint8); a[...,3]=255
        h,w=a.shape[:2]; m=a[...,3]>128; c_=np.where(m.any(0))[0]; top=np.where(m.any(0),m.argmax(0),h).astype(np.float32); X=np.linspace(c_[0],c_[-1],44); y=np.interp(X,np.arange(w),top); y=np.minimum.reduce([np.roll(y,j) if 0 else np.interp(np.arange(44)+j,np.arange(44),y) for j in(-1,0,1)]); y=np.convolve(np.pad(y,3,mode='edge'),np.ones(7)/7,'valid'); e=an/w; _pf[k]=((X-w/2)*e,(h-y)*e)
    return _pf[k]
def funda(c2,n,x,y,an,u,t,col='#b8322c'): # la tela que tapa el coche; u: 0 puesta, 1 fuera
    X,A=perfil(n,an); g=ent(cl(u),2); dx,dy=1750*g,-420*g; on=lambda a,k: math.sin(a*3.+t*16+k)*(6+90*cl(u*2.2)); P=[(x+a*(1-.25*g)+dx+on(a/190,0)*.3,y-(b+24)*(1-.30*g)+dy+on(a/170,1.)-60*g) for a,b in zip(X,A)]; x0,x1=P[0][0]-34,P[-1][0]+34; yb=y+6+dy*1.15; p=skia.Path(); p.moveTo(x0-10,yb); p.quadTo(x0,(yb+P[0][1])/2,P[0][0]-6,P[0][1]+34)
    for a,b in P: p.lineTo(a,b)
    p.quadTo(x1,(yb+P[-1][1])/2,x1+12,yb); n_=9
    for k in range(n_): a=x1+12-(x1-x0+22)*(k+.5)/n_; b=x1+12-(x1-x0+22)*(k+1)/n_; p.quadTo(a,yb+(34 if k%2 else -16)+on(k,2)*.4,b,yb)
    p.close(); c2.drawPath(p,pin(col)); c2.save(); c2.clipPath(p,True)
    for k in range(2,42,4): a,b=P[k]; q_=skia.Path(); q_.moveTo(a,b+16); q_.quadTo(a+26*math.sin(k)+on(k,3)*.3,(b+yb)/2,a-18+34*math.sin(k*2.1),yb+30); c2.drawPath(q_,pin('#7d1c1a',200,16 if k%8==2 else 9)); q2=skia.Path(); q2.moveTo(a+20,b+20); q2.quadTo(a+48*math.sin(k)+24,(b+yb)/2,a+6+34*math.sin(k*2.1),yb+30); c2.drawPath(q2,pin('#d95a4a',170,8))
    c2.restore(); c2.drawPath(p,pin(TINTA,255,13))
def vinetas(f1,f2,ya=1165,yb=1075): # dos viñetas separadas por una línea en diagonal
    p=Papel(); c2=p.c; q_=skia.Path(); q_.moveTo(-20,ya); q_.lineTo(1100,yb); q_.lineTo(1100,1960); q_.lineTo(-20,1960); q_.close(); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); m=np.clip(yy-(ya+(yb-ya)*xx/W)*Q+.5,0,1)[...,None]; f=np.uint8(f1*(1-m)+f2*m); c2.drawLine(-20,ya,1100,yb,pin(TINTA,255,46)); c2.drawLine(-20,ya,1100,yb,pin('#f1e4c6',255,20)); return p.sobre(f)
SGLE=[(-.57,.082),(-.42,.040),(-.12,.012),(.05,-.016),(.13,-.004),(.47,.132),(.475,.16),(.20,.18),(-.30,.17),(-.54,.118)] # huella de la sombra del GLE, en anchos de coche
def e17(t,i):
    q=dos(t); n=int(t*15); T1=2.45; TA=1.15; E=Escena(); p=Papel(); c2=p.c
    if t<T1:
        su=q>=TA; ha=int(q*8)%2; tb=(7*math.sin(t*88)*math.exp(-max(0,t-TA)*1.2) if su else 0); sal_=.05*math.exp(-(q-TA)*9) if su else 0; an=1640; x0,y0=560,1600
        L=dict(raiz=v3(0,.98+sal_,0),espalda=10,cab=(10 if not su else 22,14,0),boca='triste' if not su else ('grita' if q<TA+.5 or ha else 'o'),cejas=(.7,-.9) if not su else (1.2,-.3),parp=.42 if not su else .0,ojos=1.+.2*su,mira=(.2,-.5),mundo=1,manoI=v3(-.10,1.17+.05*abs(math.sin(q*7))*(not su)+sal_*3,.30),manoD=v3(-.46,1.17+sal_*3,.30),codoI=v3(.04,1.12,.05),codoD=v3(-.66,1.12,.05),punI='abierta',punD='abierta'); leo(E,L,LEOB,sitio=(-.30,0,-.10),rumbo=6)
        S=dict(raiz=v3(0,.98+sal_,0),espalda=8,cab=(8 if not su else 20,-16,8 if not su else 0),boca='triste' if not su else 'o' if ha else 'sonrisa',cejas=(.7,-.9) if not su else (1.2,-.4),parp=.45 if not su else .0,ojos=1.+.2*su,mira=(-.3,-.5),mundo=1,manoD=v3(.12,1.17+sal_*3,.30),manoI=v3(.46,1.17+sal_*3,.30),codoD=v3(.0,1.10,.05),codoI=v3(.66,1.10,.05),punI='abierta',punD='abierta'); sara(E,S,dict(SARA,csup='#f3ead8',larga='#f3ead8'),sitio=(.28,0,-.10),rumbo=-6)
        c=camx(v3(0,1.36,5.15-.12*sm(t/2.4))+tem(t,.002),(0,1.13,0),40); f=telon('n_cas',.5,.52,1.10,2.4,1.); f=pinta(E,c,f,n,luz=(.45,.85,.45),contra=(-.6,.6,-.8),centro=(0,1.4,0),radio=.9); f=sombra(f,x0,y0,860,64,.65); f=pega(f,'clio',x0+tb,y0+16-abs(tb),an,giro=tb*.05)
        rotulo(c2,'Adiós, Clio.',540,250,160,t,.10,TA-.05)
        if su:
            for k in range(7): u=cl((t-TA-.10*k)/.9); 
            for k in range(7):
                u=(t-TA-.09*k)/.95
                if 0<u<1: r_=(40+150*sal(u,2)); x_=120-240*u+40*math.sin(k*2.2); y_=1540-170*u*(.4+.2*(k%3)); nube(c2,x_,y_,r_*.92,1-ent((u-.55)/.45),'#a39a92',k)
            onom(c2,'¡BRRRUM!',560,1420,210,esc=reb((t-TA)/.12)*(1+.02*math.sin(t*50)),n=n,rot=-6); dice(c2,'¿¡Ahora sí!?',480,330,108,(-80,190),t,TA+.30,9,n,pinchos=1)
        f=entra(p.sobre(f),t)
    else:
        r=q-T1; rr=t-T1; TB=.62; u=(rr-TB)/.42; vi=r>TB+.12; an,x0,y0=1010,540,1020; f1=telony('n_cas',HZ['n_cas'],500,1.31,2.6,.97,cx=.535); f1=sompol(f1,[(x0+a*an,y0-b*an) for a,b in SGLE],.40,30); f1=sompol(f1,[(x0+a*an,y0-b*an) for a,b in SGLE],.62,9); f1=pega(f1,'gle',x0,y0,an); c2=p.c
        if u<1.15: funda(c2,'gle',x0,y0,an,u,t)
        else: v=(rr-TB-.45); [destello(c2,x0+a*an,y0-b*an,76*max(0,math.sin(math.pi*cl((v-d)/.5))),1.,25*v) for a,b,d in((-.359,.262,0),(-.114,.276,.18),(.061,.132,.34),(.10,.545,.95),(.40,.40,1.15))]
        f1=p.sobre(f1); E.__init__() if False else None; ha=int(q*8)%2
        L=dict(raiz=v3(0,.98,0),cab=(-9,8,-2),boca='seria' if not vi else ('o' if r<TB+1.0 else 'sonrisa'),cejas=(.5,-.2) if not vi else (1.2,-.5),parp=.18 if not vi else .0,ojos=1.+.22*vi,mira=(0,.55),brI=(10,10,0,20),brD=(10,10,0,20)); leo(E,L,LEOB,sitio=(-.165,0,0),rumbo=4)
        S=dict(raiz=v3(0,.98,0),cab=(-9,-8,3),boca='sonrisita' if not vi else ('grita' if r<TB+1.0 else 'sonrisa'),cejas=(.6,-.3) if not vi else (1.2,-.5),parp=.2 if not vi else .0,ojos=1.+.2*vi,mira=(0,.55),mundo=1,manoD=v3(.02,1.40,.17),manoI=v3(.28,1.40,.17),codoD=v3(-.02,1.1,.1),codoI=v3(.46,1.1,.1),punI='abierta',punD='abierta'); sara(E,S,dict(SARA,csup='#f3ead8',larga='#f3ead8'),sitio=(.165,0,.02),rumbo=-4)
        c=camx(v3(0,1.58,1.62-.10*sm(rr/2.6))+tem(t,.002+.008*math.exp(-max(0,rr-TB)*7)*(rr>TB)),(0,2.03,0),40); f2=pinta(E,c,degr('#2c7d80','#12383e',pos=.8),n,luz=(-.1,.75,.7),contra=(.9,.4,-.4),centro=(0,1.55,0),radio=.7); f=vinetas(f1,f2); p=Papel(); c2=p.c
        if TB-.02<rr<TB+.75: onom(c2,'¡FUSSS!',600,560,210,esc=reb((rr-TB)/.12)*(1-ent((rr-TB-.6)/.12)),n=n,rot=-10)
        rotulo(c2,'Hola, sueño.',540,235,160,t,T1+TB+.85,9,col='#ffcf4a'); f=entra(p.sobre(f),rr)
    return final(sale(f,t,e17.dur),i)
e17.dur=5.2
# --- 18. la lluvia, otra vez
CHI=dict(sup='camiseta',csup='#3f7a4a',larga='#3f7a4a',manga=None,capucha=1,inf=None,pantalon='#4a3f3a',zap='#e8e4da',suela='#f6f2e6',acento='#2a1a12'); CHA=dict(sup='camiseta',csup='#8a4a86',larga='#8a4a86',manga=None,inf=None,pantalon='#35425a',zap='#e8e4da',suela='#f6f2e6',acento='#2a1a12')
def empuja(E,quien,q,x,z,ph,ropa,**k):
    A=anda(q*.95+ph,A=.28,br=0); hx=x+.50; L=dict(raiz=v3(0,.92,-.10),espalda=30,incl=12,cab=(-16,0,0),boca='aprieta',cejas=(-.2,.5),parp=.25,mira=(.2,0),mundo=1,manoI=v3(hx,.90,z-.12),manoD=v3(hx,.88,z+.12),codoI=v3(x+.25,.75,z-.45),codoD=v3(x+.25,.70,z+.45),punI='abierta',punD='abierta',giI=(0,-62,0),giD=(0,-62,0)); L.update({k_:v_ for k_,v_ in A.items() if k_ in('pieI','pieD','piI','piD')}); L.update(k); return quien(E,L,ropa,sitio=(x,0,z),rumbo=90)
def e18(t,i):
    q=dos(t); n=int(t*15); T1=2.15; E=Escena(); p=Papel(); c2=p.c; chico=lambda E,d,r,**k: curr(E,0,d,r,**k); chica=lambda E,d,r,**k: curr(E,3,d,r,**k)
    if t<T1:
        te=sm((q-1.15)/.18); av=min(t,1.2)
        if te<.5: w=empuja(E,chico,q,-.40,-.10,0.,CHI); v=empuja(E,chica,q,-.08,.12,.45,CHA)
        else:
            for quien,x,z0,ro,r_ in((chico,-.36,-.10,-50,CHI),(chica,.00,.12,-40,CHA)): quien(E,dict(raiz=v3(0,.95,0),espalda=8,cab=(6,0,0),boca='aprieta',cejas=(.9,-.9),parp=.95 if q<1.75 else .1,ojos=1.05,mira=(-.3,0),mundo=1,manoI=v3(x+.10,1.66,z0+.20),manoD=v3(x-.22,1.52,z0+.26),codoI=v3(x+.36,1.40,z0+.1),codoD=v3(x-.36,1.25,z0+.1),punI='abierta',punD='abierta'),r_,sitio=(x,0,z0),rumbo=ro)
        c=camx(v3(.06,1.24,4.5)+tem(t,.004),(.06,1.10,0),40); f=telonh('n_llu3',c,.514,1.47,2.0,.80,cx=.54+.08*av); X0,Y0,_=pantalla(c,v3(.385,0,-.05)); gx=mix(-760,-118,sal(cl((t-.35)/1.35),2)); f=sombra(f,gx,1500,470,44,.6); f=pega(f,'gler',gx,1520+2*math.sin(t*30)*(t<1.7),900,luz_=.90)
        for a,b in GLF: f=halo_px(f,gx+a*900,1520-b*900,170,.60)
        f=sombra(f,X0+760,Y0+10,780,56,.6); f=pega(f,'viejo',X0+760+3*math.sin(t*20)*(te<.5),Y0+24,1520,rueda=(-av*150,RC)); [ (lambda a: None)(0) ]
        for x,zz in((-.40,-.10),(-.08,.12)): a,b,_=pantalla(c,v3(x,0,zz)); f=sombra(f,a,b+6,150,32,.55)
        f=pinta(E,c,f,n,luz=(-.55,.7,.5),contra=(.95,.4,-.25)); rotulo(c2,'Y si veo a alguien\nempujando…',540,215,112,t,.05,9)
    else:
        rr=t-T1; r=q-T1; av=rr
        for quien,x,z0,ph,r_ in((leo,-.94,-.10,.1,LEOB),(sara,-.64,.14,.55,dict(SARA,csup='#f3ead8',larga='#f3ead8')),(chico,-.28,-.12,.0,CHI),(chica,.02,.14,.45,CHA)): empuja(E,quien,q,x,z0,ph,r_,boca='sonrisa' if quien in(leo,sara) or r>1.1 else 'aprieta',cejas=(.6,-.1),cab=(-14,{leo:-34,sara:-48}.get(quien,-26),0))
        c=camx(v3(-.04,1.30,5.20-.18*sm(rr/2.2))+tem(t,.005),(-.04,1.16,0),40); f=telonh('n_llu3',c,.514,1.40+.02*sm(rr/2.2),2.0,.84,cx=.40+.10*av); X0,Y0,_=pantalla(c,v3(.36,0,-.05)); f=sombra(f,X0+660,Y0+10,680,50,.6); f=pega(f,'viejo',X0+660+3*math.sin(t*20),Y0+22,1320,rueda=(-av*170,RC))
        for x,zz in((-.94,-.10),(-.64,.14),(-.28,-.12),(.02,.14)): a,b,_=pantalla(c,v3(x,0,zz)); f=sombra(f,a,b+6,140,30,.5)
        f=pinta(E,c,f,n,luz=(-.35,.9,.5),contra=(.95,.4,-.25)); rotulo(c2,'…empujo.',540,235,190,t,T1+.08,9,col='#ffcf4a')
        if r>.75: dice(c2,'¡Una, dos y…!',372,500,92,(-112,130),t,T1+.75,9,n)
    f=np.clip(f.astype(np.float32)*np.float32([1.02,.92,.84]),0,255).astype(np.uint8); lluvia(c2,t,74,1.,8); [c2.drawOval(skia.Rect.MakeXYWH(R_.uniform(0,1080)-26,R_.uniform(1450,1880),52,13),pin('#dff1f2',150,4)) for R_ in [random.Random(int(t*15)*31+k) for k in range(16)]]
    f=p.sobre(f); return final(sale(entra(f,t if t<T1 else t-T1),t,e18.dur),i,tono=(1.05,.99,.93))
e18.dur=4.4
GLF=[(.114,.276),(.464,.307)] # faros del recorte del GLE mirando a la derecha, en anchos de coche
def halo_px(f,x,y,r,fu): yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=((xx/Q-x)**2+(yy/Q-y)**2)/(r*r); g=np.exp(-d*2.)[...,None]; return np.clip(f.astype(np.float32)+g*np.float32([190,225,245])*fu,0,255).astype(np.uint8)
