# e3.py: el día que se nota, la ropa, el arroz con pollo y el volumen
from e2 import *
from e2 import _lg
def trapo(E,t0,q,p0,sem=0,col='#8d9198',n=9): # jirones de tela que salen volando
    m=tela(E.material,col)
    for i in range(n):
        R=random.Random(sem*31+i); u=q-t0
        if u<0 or u>.9: continue
        v=v3(R.uniform(-1.6,1.2),R.uniform(.6,2.6),R.uniform(-.2,1.2)); p=np.asarray(p0)+v*u+v3(0,-3.2*u*u,0); s=R.uniform(.018,.040)*(1-u*.4); E.caja(E.grupo(),m,0,p,(s,s*.7,.004),.003,rot=RX(R.uniform(0,360)+500*u)@RZ(R.uniform(0,360)+300*u),capa=1)
def cepillo(E,M4): h=E.hueso(M4); S=mats(E); E.caja(E.grupo(),S('cepi',luz='#e8443a',medio='#b32d28',sombra='#5e1416',hondo='#2a080a',plumas=.2,tex=.04,rim=.6,clase=840),h,(0,0,0),(.0065,.075,.0055),.004,capa=3); E.caja(E.grupo(),E.nm['blanco'],h,(0,.062,.012),(.0075,.018,.012),.003,capa=3)
# --- 8. día 90: la manga revienta
def s08(t,i):
    q=dos(t); n=int(t*15); TR=.86; go=q>=TR; r=q-TR; FF=dict(gordo=.34,mus=.46,defi=.18); E=Escena(); mats(E)
    if t<1.72: # lavándose los dientes, medio dormido
        br=.012*math.sin(q*34)*(q<TR); u=sm((q-.38)/.42)
        L=dict(FF,raiz=v3(0,.975,0),cab=(6-8*u*(not go),(6 if not go else -34),5 if not go else -6),parp=.62 if not go else .02,ojos=.95 if not go else 1.5,boca='sonrisita' if not go else 'abierta',cejas=(.5,-.6) if not go else (1.35,-.2),mira=(0,-.2) if not go else (-.62,.05),manoI=v3(.155+br,1.535,.27),codoI=v3(.75,1.25,.1),punI='agarra',manoD=v3(mix(-.36,-.30,u),mix(.92,1.735,u),mix(.10,.02,u)),codoD=v3(-.95,mix(.9,1.55,u),.0),punD='abierta' if u<.9 else 'puno',flex=(0,.3+.9*u if not go else 1.35+.25*math.sin(r*24)*math.exp(-r*2)),homD=(.5*u,0))
        if go: L.update(manoD=v3(-.40,1.735+.004*math.sin(r*40),.08),codoD=v3(-.95,1.45,.05),manoI=v3(.24,1.38-.10*sm(r/.3),.30))
        ro=dict(R1); 
        if go: ro['mangaD']=0
        w=actor(E,L,ro,cinta=None); 
        bo_=(w['cab']@np.r_[.040,.030,.118,1])[:3]
        if q<TR+.12: cepillo(E,T(*(bo_+v3(.030+br,-.004,.012)))@RZ(76)@RY(0))
        else: v=r-.12; cepillo(E,T(.05,1.52-3.*v*v,.24+.1*v)@RZ(-78-500*v)) if v<.7 else None
        if go: trapo(E,TR,q,(-.42,1.50,.08),3)
        c=camx(v3(-.02-.06*sm(r/.3)*go,1.50,3.05-.45*sal(r/.35)*go)+tem(t,.02*math.exp(-max(0,r)*7)*go),(-.02-.10*sm(r/.3)*go,1.47,0),36-2*go*sal(r/.35),giro=(1.6*math.exp(-r*7)*ru(t*40) if go else 0)); f=pinta(E,c,azulejo(t),n,luz=(-.5,.8,.6),contra=(.85,.3,-.4)); f=pon_marco(f)
        if go and r<.13: f=golpetazo(f,int(r*15+.5))
        elif go: f=rayos(f,n,330,760,430,70,op=.85)
        p=Papel(); c2=p.c
        if go:
            x,y,_=pantalla(c,(-.44,1.52,.1)); chispas(c2,x,y,110,420,14,5,u=cl(r/.35),w=18) if r<.35 else None; onom(c2,'¡RRRAS!',640,1180,280,esc=reb((r-.03)/.1)*(1-ent((r-.72)/.12)),n=n,rot=-9)
        letras(c2,'DÍA 90',540,275,180,esc=reb(t/.13),rot=-4); return final(p.sobre(f),i)
    z=t-1.72; r=q-1.72
    if z<.95: # el bíceps, en grande, latiendo
        pu=abs(math.sin(r*2*math.pi*1.9))**3; L=dict(FF,mus=.62,defi=.55,raiz=v3(0,.975,0),cab=(-2,-42,-6),parp=.0,ojos=1.6,boca='abierta',cejas=(1.4,-.2),mira=(-.55,-.1),manoD=v3(-.40,1.735,.08),codoD=v3(-.95,1.45,.05),punD='puno',flex=(0,1.25+.75*pu),homD=(.5,0)); ro=dict(R1); ro['mangaD']=0; w=actor(E,L,ro); k=sal(z/.5); hb=E.H[w['hbD']]; bi=(hb@np.r_[0,.14,.06,1])[:3]; c=camx(bi+v3(.10,.0,1.05-.22*k),bi+v3(.075,.055,0),33,giro=-5+3*k); f=pinta(E,c,rayos(degr('#f0b63a','#8a3a14'),n,420,960,330+80*pu,110,op=.8,gr=1.5,col='#5a2410'),n,luz=(-.5,.8,.6),contra=(.85,.3,-.4),esc=1.5); p=Papel(); c2=p.c; x,y,_=pantalla(c,bi+v3(-.01,.045,.05))
        for j,(dx,dy,t0) in enumerate(((-60,-70,.10),(240,-250,.34),(-250,180,.55))): u=(z-t0)/.36; destello(c2,x+dx,y+dy,(150,100,90)[j]*math.sin(math.pi*cl(u)),rot=50*u) if 0<u<1 else None
        letras(c2,'¿¡ESO\nES MÍO!?',540,1420,172,inter=1.12,esc=reb((z-.10)/.15)*(1+.03*pu),rot=-4,col='#ffcf4a'); f=p.sobre(f)
        if z<.10: f=latigo(f,300*(1-z/.10)+3,0)
        return final(f,i)
    z-=.95; r=q-2.67; k=reb((r-.16)/.24); sa=abs(math.sin(cl((r-.40)/1.2)*math.pi*2.5))*(r>.40); L=dict(FF,mus=.60,defi=.45,raiz=v3(0,.975+.11*sa-.05*(1-sa)*(r>.4)*(r<1.6),0),cab=(-3*k,0,5*math.sin(r*9)*(r>.4)),parp=.02 if r<.16 else .24,ojos=1.6 if r<.22 else 1.05,boca='o' if r<.16 else 'sonrisa',cejas=(1.4,-.2) if r<.16 else (1.,.1),mira=(0,0),manoI=v3(mix(.30,.40,k),mix(1.2,1.70,k)+.11*sa,.08),manoD=v3(mix(-.40,-.40,k),1.70+.11*sa,.08),codoI=v3(.95,1.45,.05),codoD=v3(-.95,1.45,.05),flex=(1.1,1.4),homI=(.5,0),homD=(.5,0),tripa=(0,-.02*sa,0),pieI=v3(.13,.075+.10*sa,.02),pieD=v3(-.13,.075+.10*sa,.02)); ro=dict(R1); ro['mangaD']=0; w=actor(E,L,ro); c=camx(v3(0,1.52,2.7-.25*sm(z/1.1)),(0,1.50,0),36); f=pinta(E,c,rayos(degr('#e8873a','#6e2415'),n,540,860,300,120,op=.75,col='#4a1a0e',gr=1.3),n,luz=(-.5,.8,.6),contra=(.85,.3,-.4)); p=Papel(); c2=p.c
    for j in range(5): u=(z-.25-.16*j)/.4; destello(c2,(210,860,300,800,560)[j],(520,430,1080,1050,250)[j],(110,130,90,100,120)[j]*math.sin(math.pi*cl(u)),rot=40*u) if 0<u<1 else None
    if z>.22: onom(c2,'¡SE NOTA!',540,1370,215,esc=reb((z-.22)/.13),n=n,rot=-6)
    return final(p.sobre(f),i)
s08.dur=3.95
# --- 9. paquetes y más paquetes: ropa de gym
def etiqueta(col): 
    k='et'+col
    if k not in _lg: _lg[k]=tx(256,256,lambda c:(c.drawRoundRect(skia.Rect.MakeWH(256,256),18,18,pin(col)),aleta(c,128,112,96)))
    return _lg[k]
def paquete(E,M4,s=(.20,.13,.15),col='#1d2430',caja='#b98450'):
    S=mats(E); m=S('carton'+caja,luz=caja,medio=mezcla(caja,'#5a3418',.32),sombra=mezcla(caja,'#24110a',.62),hondo='#24110a',brillo='#f0cc98',plumas=.4,tex=.10,texf=10,rim=.8,clase=850); ci=S('cinta_'+col,luz=col,medio=mezcla(col,'#000000',.25),sombra=mezcla(col,'#000000',.5),hondo='#0a0a0c',plumas=.1,tex=.03,rim=.5,clase=851); h=E.hueso(M4); g=E.grupo(); E.caja(g,m,h,(0,0,0),s,.008,capa=3); E.caja(E.grupo(),ci,h,(0,0,0),(s[0]*.16,s[1]+.0015,s[2]+.0015),.004,capa=1); a=min(s[0]*.62,s[1]*.80); E.calco(g,h,(-s[0]*.52,0,s[2]),(a*.62,a*.62,.02),E.textura(('et',col),etiqueta(col)),cara=.7); return h
CA9=[(dict(sup='ajustada',csup='#1f5fae',manga=.55,inf='#1b1d24',zap='#e8e4da',logo=1),dict(brI=(20,8,0,40),brD=(20,8,0,40),cab=(0,0,0),gira=0.),'#ffb238','#a03a18'),
     (dict(sup='tirantes',csup='#c4302b',inf='#23262e',zap='#e8e4da',logo=1),dict(manoI=v3(.40,1.70,.08),codoI=v3(.95,1.45,.05),brD=(26,-26,0,92),flex=(1,0),gira=-14.,cab=(-2,26,4)),'#2fa39a','#0e3a3e'),
     (dict(sup='camiseta',csup='#e9e3d3',manga=.42,inf='#c4302b',zap='#1d1f26',logo=2),dict(brI=(30,-30,0,100),brD=(30,-30,0,100),gira=16.,cab=(-4,-14,-4)),'#d8433a','#5e1016'),
     (dict(sup='top',csup='#1c1d24',inf='#1c1d24',zap='#f2b632',logo=1,bajo=.0),dict(manoI=v3(.17,1.30,.27),manoD=v3(-.17,1.33,.24),codoI=v3(.8,1.15,.1),codoD=v3(-.8,1.15,.1),cab=(2,0,0),flex=(.6,.6)),'#6a7fd0','#1d2352'),
     (dict(sup='stringer',csup='#f2b632',inf='#1b1d24',zap='#e8e4da'),dict(manoI=v3(.40,1.72,.08),manoD=v3(-.40,1.72,.08),codoI=v3(.95,1.45,.05),codoD=v3(-.95,1.45,.05),flex=(1,1),homI=(.5,0),homD=(.5,0),cab=(-3,0,0)),'#f7ecd4','#c9a45a')]
CAE=[(-.30,.13,.10,.95,(.23,.13,.17),'#1d2430',4),(.33,.15,-.02,1.10,(.21,.15,.17),'#c4302b',-6),(-.06,.11,.44,1.24,(.20,.11,.15),'#1f5fae',10),(-.37,.36,.04,1.36,(.17,.10,.14),'#c4302b',-9),(.36,.41,.02,1.46,(.18,.11,.14),'#1d2430',7),(.02,.32,.42,1.56,(.15,.10,.13),'#f2b632',-5),(-.36,.57,.06,1.66,(.15,.11,.13),'#1f5fae',6),(.35,.62,.04,1.74,(.14,.10,.12),'#c4302b',-8)]
def s09(t,i):
    n=int(t*15); q=dos(t); FF=dict(gordo=.20,mus=.62,defi=.35)
    if t<2.05: # llegan los paquetes
        E=Escena(); suelo(E,m='tarima'); k=sum(q>=x[3] for x in CAE); go=q>=.62
        L=pista([(0,dict(cab=(0,0,0),boca='sonrisita',cejas=(.6,0),mira=(0,.2),parp=.2,brI=(12,6,0,24),brD=(12,6,0,24),espalda=0.)),(.40,dict(boca='sonrisita')),(.62,dict(manoI=v3(.222,1.155,.33),manoD=v3(-.222,1.155,.33))),(.70,dict(boca='sonrisa',cejas=(1.2,0.),mira=(0,-.7),cab=(12,0,0),parp=.1),'sal'),(.92,dict(cab=(12,0,0))),(1.0,dict(cab=(-10,-6,0),mira=(0,.8),boca='o',cejas=(1.3,-.3),parp=0.,ojos=1.3),'sal'),(1.75,dict(cab=(-4,0,0),mira=(0,0))),(1.84,dict(boca='sonrisa',ojos=1.,cejas=(1.,.2),parp=.2,cab=(-2,0,5)),'reb')])(q)
        for l,s in(('I',1),('D',-1)):
            if q<.62: L['mano'+l]=None
            L['codo'+l]=v3(s*.8,.95,-.1)
        L.update(FF); L['raiz']=v3(0,.975-.025*math.exp(-max(0,q-.62)*9)*(q>.62),0); L['giI'],L['giD']=(np.array(RX(66)@RY(-82)),np.array(RX(66)@RY(82))) if go else (None,None); L['punI']=L['punD']='abierta'; w=actor(E,L,dict(sup='camiseta',csup='#8d9198',manga=.52,inf='#3a4152',zap='#6f747c'),cinta=ROJO)
        yb=1.215 if q>=.62 else 1.215+3.4*(.62-q)**1.2; te=.02*math.exp(-max(0,q-.62)*8)*(q>.62)
        if q>.20: paquete(E,T(0,yb-te,.36)@RY(6)@RZ(20*cl((.62-q)/.4)),(.20,.10,.14),'#1d2430')
        im=0
        for x,y,z,tc,s,col,gi in CAE:
            if q<tc-.26: continue
            u=(tc-q)/.26; y_=y+(2.4*u if u>0 else 0); sq=.0 if u>0 else math.exp(-(q-tc)*12)*math.cos((q-tc)*40)*.10; im=max(im,math.exp(-(t-tc)*9)) if t>=tc else im; paquete(E,T(x,y_-sq*s[1],z)@RY(gi)@RZ(18*u if u>0 else 0),(s[0]*(1+sq),s[1]*(1-sq),s[2]),col)
        c=camx(v3(.12,1.24,3.70-.25*sm(t/2))+tem(t,.014*im),(0,1.27,.05),41); f=pinta(E,c,telon('c0',.5,.45,1.08,3,.85),n,luz=(-.45,.85,.5),contra=(.9,.3,-.4)); p=Papel(); c2=p.c
        if t<.5: onom(c2,'¡DING DONG!',540,250,165,esc=reb(t/.12)*(1-ent((t-.42)/.08)),n=n,rot=-6)
        for x,y,z,tc,s,col,gi in CAE:
            u=(t-tc)/.26
            if 0<=u<1: X,Y,_=pantalla(c,(x,y-s[1]+.02,z+s[2])); chispas(c2,X,Y,90,260,8,int(tc*50),u=u,a0=170,a1=370,w=11)
        if t>1.80: letras(c2,'MODO GYM',540,250,180,esc=reb((t-1.80)/.13),rot=-4,col='#ffcf4a')
        return final(p.sobre(f),i)
    z=t-2.05; D=.36; j=min(len(CA9)-1,int(z/D)); r=z-j*D; ro,po,a,b=CA9[j]; ro=dict(ro); E=Escena(); mats(E); e=reb(r/.14)
    if isinstance(ro.get('logo'),int): lo=ro['logo']; ro['logo']=logo(CREMA if lo==1 else '#1d2430'); ro['logon']='c%d'%lo; ro['logop']=(.055,.060,.045)
    L=dict(FF,mus=.62+.05*j,gordo=.20-.02*j,raiz=v3(0,.985-.05*(1-e),0),boca='sonrisa' if j%2 else 'sonrisita',cejas=(.5,.4),parp=.28,mira=(0,0)); L.update(po); w=actor(E,L,ro,cinta=ROJO); c=camx(v3(0,1.25,3.75-.10*r),(0,1.13,0),34+7*(1-e)); f=pinta(E,c,rayos(degr(a,b,None,.45),n,540,900,300,90,op=.45,sem=j,col=mezcla(b,'#000000',.45),gr=1.4),n,luz=(-.45,.85,.5),contra=(.9,.3,-.4)); p=Papel(); c2=p.c
    if r<.2: u=r/.2; destello(c2,(250,830,260,820,840)[j],(560,600,1200,520,1250)[j],170*math.sin(math.pi*u),rot=40*u)
    letras(c2,'+1','' and 0 or 880,1330,150,esc=reb(r/.10),rot=8,col='#ffcf4a') if False else None
    f=p.sobre(f)
    if r<.034: f=np.clip(f.astype(np.float32)*.35+165,0,255).astype(np.uint8)
    return final(f,i)
s09.dur=2.05+.36*5+.14
