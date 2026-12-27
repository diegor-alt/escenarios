# h1.py: historia, parte 1 «El último»
from cosas import *
def rotulo(c2,s,x,y,tam,t,t0,t1=99,rot=-3,col=CREMA,**k): # letras que entran de golpe y se van
    if t>=t0: letras(c2,s,x,y,tam,esc=reb((t-t0)/.16+.1)*(1-ent((t-t1)/.12)),rot=rot,col=col,**k)
def dice(c2,s,x,y,tam,co,t,t0,t1=99,n=0,**k):
    if t>=t0: bocata(c2,s,x,y+3*math.sin(t*5),tam,co,esc=reb((t-t0)/.16)*(1-ent((t-t1)/.12)),rot=k.pop('rot',-2),n=n,sem=int(x),**k)
def entra(f,t,ang=0.): return latigo(f,480*(1-t/.13)**2+3,ang) if t<.13 else f
def sale(f,t,dur,ang=0.): return latigo(f,3+460*ent((t-dur+.12)/.12,2),ang) if t>dur-.12 else f
# --- 1. el patio: todos elegidos menos él
def p1(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); X=(-.72,-.37,.40,.76); ZZ=(.02,-.34,-.36,.0); TE=(.72,1.86,1.32,2.32); DR=(-1,1,-1,1)
    for j in range(4):
        u=q-TE[j]; s=1 if X[j]>0 else -1
        if u<0: a=abs(math.sin(q*7+j*1.3)); L=dict(raiz=v3(0,.975+.035*a,0),boca='sonrisa' if j%2 else 'abierta',cejas=(.8,-.1),parp=.1,cab=(-6,-10*s,4*math.sin(q*6+j)),brI=(150+10*a,6,0,14),brD=(12,8,0,40),punI='abierta',mira=(-.2*s,.1)); crio(E,j,L,(X[j],0,ZZ[j]),6*s,capa=3)
        elif u<.20: L=dict(raiz=v3(0,1.10,0),pieI=v3(.12,.20,-.05),pieD=v3(-.12,.18,.05),boca='grita',cejas=(1.,-.3),brI=(140,10,0,30),brD=(140,10,0,30),punI='puno',punD='puno'); crio(E,j,L,(X[j],0,ZZ[j]),20*DR[j],capa=3)
        elif u<1.0: L=corre(u*2.6+.2*j,A=.36,alto=.26); L.update(boca='sonrisa',cejas=(.7,.2)); crio(E,j,L,(X[j]+DR[j]*(u-.2)*2.9,0,ZZ[j]+.10),90*DR[j],capa=3)
    k=[sm((q-x-.12)/.3) for x in sorted(TE)]; de=sum(k)/4; mir=0.
    for j in range(4): u=q-TE[j]; mir+=(.8*DR[j]*math.exp(-((u-.35)/.30)**2))
    f_=sm((q-3.5)/.4); re=sm((q-4.35)/.25)
    L=dict(raiz=v3(.006*math.sin(q*9)*(1-de),.98-.022*de,0),cab=(-6+20*de+10*f_-24*re,26*mir*(1-.4*f_),3*math.sin(q*2)*(1-de)),mira=(.7*mir,.1-.75*de-.2*f_+.9*re),cejas=(.7+.4*de,-.2-.9*de),boca='sonrisa' if de<.2 else 'sonrisita' if de<.55 else ('triste' if re<.5 else 'sonrisita'),parp=.10+.32*de-.2*re,espalda=11.*de,brD=(mix(146,12,sm(de*1.7)),6,0,mix(20,26,de)),brI=(12,8,0,30),punD='abierta',punI='abierta',homI=(-.45*de,.3*de),homD=(-.45*de,.3*de))
    w=el_nino(E,L,(.02,0,.16),0,parpadeo=(1.1,2.9,4.1),t=q)
    z=sm((t-2.9)/1.5); c=camx(v3(0,1.02-.05*z,3.55-1.15*z)+tem(t,.004),(.0,.72+.11*z,0),39-1.5*z); f=pinta(E,c,telonh('h_col',c,.505,1.06+.10*z,1.8,.94,cx=.47),n,luz=(-.45,.85,.55),contra=(.9,.3,-.4))
    p=Papel(); c2=p.c
    for j,(tp,x,co_) in enumerate(zip(sorted(TE),(215,820,270,875),((-135,120),(34,118),(-34,118),(125,120)))): dice(c2,'¡Tú!',x,462+10*(j%2),84,co_,t,tp-.16,tp+.34,n,rot=-6 if x<540 else 6)
    rotulo(c2,'PARTE 1',540,140,74,t,-.2,2.0,rot=-2,col='#ffcf4a'); rotulo(c2,'Siempre me elegían',540,285,118,t,-.1,3.3); rotulo(c2,'EL ÚLTIMO',540,1400,205,t,3.42,9,rot=-4,col='#ffcf4a')
    dice(c2,'Pff… vale.\nTú.',300,330,92,(-90,190),t,4.05,9,n)
    f=p.sobre(f); return final(sale(f,t,p1.dur),i,tono=(1.,1.-.03*z,1.-.05*z))
p1.dur=5.3
# --- 2. el cumpleaños sin nadie
def mesafiesta(E,t,gente_=True):
    comida(E); mesa(E,.80); [silla(E,T(x,.12,-.30)@RY(r)) for x,r in((-.62,16),(.62,-16))]
    for x in(-.62,.62): h=E.hueso(T(x,1.13,-.46)@RZ(8 if x<0 else -8)); gorrof(E,T(x,.86,-.46)@RZ(6 if x<0 else -6),'#5ec2e8','#f7ecd4',.17)
    for x,z in((-.50,.26),(.50,.26)): plato(E,x,.80,z,.115); E.cil(E.grupo(),pasta(E,'vasop','#d8352c'),0,(x*1.02,.86,z-.17),.036,.055,.004,capa=3)
def p2(t,i):
    q=dos(t); n=int(t*15); E=Escena(); mesafiesta(E,q); no=sm((q-1.15)/1.0); ab=sm((q-2.75)/.40); ll=q>3.12
    if not ll: globo(E,-.36,1.72-.42*no+.02*math.sin(q*3),-.6,'#d8352c',des=.35*no); globo(E,.42,1.80-.30*no+.02*math.sin(q*2.6+1),-.7,'#f2b632',des=.25*no)
    else: globo(E,-.36,1.30,-.6,'#d8352c',des=.35); globo(E,.42,1.50,-.7,'#f2b632',des=.25)
    fe_=sm((q-3.35)/.25); de=no*(1-fe_)
    L=dict(raiz=v3(0,.60,-.20),cab=(-4+18*de-4*fe_,-26*(1-no)*(q<1.3)+(24*sm((q-2.85)/.25))*(1-.5*fe_),(4*math.sin(q*3))*(1-de)),mira=(-.6*(1-no)+.6*ab*(1-fe_),.0-.7*de),cejas=(.8+.3*de,-.2-.9*de),boca='sonrisa' if no<.2 else ('triste' if not ll else 'o' if q<3.5 else 'sonrisa'),parp=.08+.30*de,espalda=4+10*de,manoI=v3(.24,.875,.20),manoD=v3(-.24,.875,.20),codoI=v3(.7,.9,-.05),codoD=v3(-.7,.9,-.05),punI='abierta',punD='abierta',pieI=v3(.16,.08,.30),pieD=v3(-.16,.08,.30))
    el_nino(E,L,z=.74,o=(0,.66,-.12),extra=lambda w:gorrof(E,w['cab']),parpadeo=(1.9,2.6),t=q)
    if ab>0: # la abuela entra con la tarta y la deja en la mesa
        x=mix(1.55,.50,ab); de2=sm((q-3.05)/.28); tx_=mix(x-.42,.02,de2); ty=mix(1.10,.80,de2); A=dict(raiz=v3(0,.98,0),incl=10+8*de2,mundo=1,manoI=v3(tx_+.12,ty+.02,.30),manoD=v3(tx_-.10+.10*(1-de2),ty+.02,.34),codoI=v3(x+.3,.9,.3),codoD=v3(x-.4,.9,.5),punI='abierta',punD='abierta',boca='sonrisa',cejas=(.8,-.4),parp=.42,cab=(12,-8,-6),mira=(-.4,-.3))
        if q>3.5: r=sm((q-3.5)/.25); A.update(manoI=v3(.24,.875,.24),manoD=v3(*(v3(tx_-.1,ty,.34)*(1-r)+v3(.13,1.02,-.02)*r)),cab=(14,-14,-12))
        abuela(E,A,sitio=(x,0,-.12),rumbo=-46,capa=3); tarta(E,tx_,ty,.30 if de2>.9 else mix(.34,.30,de2),5,t)
    cal=sm((q-3.1)/.4); z=sm(t/5.); c=camx(v3(0,1.30,2.55-.35*z)+tem(t,.003),(0,1.14,0),42); tn=(1.+.10*no-.02*cal,1.-.05*no+.02*cal,1.-.18*no-.05*cal) ; f=pinta(E,c,telon('h_cum',.5,.42,1.14+.05*z,3.,.92-.36*no+.24*cal,tinte=tn),n,luz=(-.42,.9,.5) if not ll else (.15,.55,.85),contra=(.9,.35,-.35),centro=(0,1.1,.1),radio=1.3)
    p=Papel(); c2=p.c; rotulo(c2,'Invité a\ntoda la clase.',540,300,124,t,.10,1.5); rotulo(c2,'No vino nadie.',540,300,140,t,1.62,2.75,col='#ffcf4a'); rotulo(c2,'Bueno… casi nadie.',540,1500,112,t,2.95)
    if 1.0<t<2.7: k_=int((t-1.0)/.42); u=((t-1.0)%.42)/.42; letras(c2,('tic','tac')[k_%2],(250,830)[k_%2],1560,100,'bangers',col='#f7ecd4',esc=reb(u*3)*(1-ent((u-.75)/.25)),rot=(-10,8)[k_%2])
    dice(c2,'¡Más tarta\npara ti!',330,330,88,(330,150),t,3.62,9,n)
    f=p.sobre(f); return final(sale(entra(f,t),t,p2.dur),i,tono=(1.,1.,1.+.0*cal))
p2.dur=5.0
# --- 3. crece comiendo, siempre en la misma mesa
def p3(t,i):
    q=dos(t); n=int(t*15); E=Escena(); comida(E); mesa(E,.80); C=(0,.85,1.65); k=sum(t>=x for x in C)-1; u=q-C[k]; fa=q*3.4; a=.5-.5*math.cos(2*math.pi*fa); bo=v3(-.005,1.185,.13); cu=v3(-.12,1.06,.30); m1=cu+(bo+v3(-.085,-.055,.055)-cu)*a
    L=dict(gordo=1.,mus=0.,defi=0.,cuello=.8 if k<1 else .95,cabezon=(1.26,1.12,1.)[k],nin=(1.,.5,0.)[k],raiz=v3(0,.60,-.20),cab=(8+5*math.sin(fa*6.28),4,2*math.sin(fa*6.3)),mira=(0,-.45),boca='mastica' if a<.4 or int(q*14)%2 else 'abierta',cejas=(.6,-.3),parp=.35,espalda=8.+2*k,manoD=m1,manoI=v3(.25,.875,.22),codoD=v3(-.8,.95,.1),codoI=v3(.8,.95,.1),punD='agarra',punI='abierta',giD=(-20,-24,0),pieI=v3(.16,.08,.30),pieD=v3(-.16,.08,.30))
    ro=(RN,dict(sup='camiseta',csup='#6b4a7a',manga=.5,inf='#3a4152',zap='#6f747c'),VIEJA)[k]
    def fn():
        w=actor(E,L,ro,nombre='hn%d'%k)
        if k==0: gorrof(E,w['cab']); muslo(E,w['manoD']@T(0,.05,.03)@RZ(-80)@T(0,.075,0),1.0)
        elif k==1: donut(E,0,(w['manoD']@np.r_[0,.10,.03,1])[:3],rot=RX(12),capa=3)
        else: muslo(E,w['manoD']@T(0,.05,.03)@RZ(-98)@T(0,.075,0),1.35)
        return w
    nino(E,(.74,.88,1.)[k],(0,.66,-.12),fn)
    np_=(1,9,24)[k]+int(u*(2,8,14)[k]); [plato(E,-.44+.006*math.sin(j*2.3),.80+.0175*j,.10+.006*math.cos(j*1.7),.12) for j in range(min(np_,34))]
    if k>0: [plato(E,.46+.006*math.sin(j*2.1),.80+.0175*j,.08,.12) for j in range((0,4,15)[k])]
    if k==0: tarta(E,.40,.80,.22,0)
    elif k==1: [muslo(E,T(.10+.07*j,.86,.34)@RZ(80+30*j)@RY(40*j),1.1) for j in range(2)]
    else: cuenco_=[muslo(E,T(.02+.09*j,.85+.03*(j%2),.36)@RZ(60+40*j)@RY(50*j),1.2) for j in range(3)]
    z=sm(t/2.7); c=camx(v3(0,1.30,2.40-.10*k-.12*z)+tem(t,.004),(0,1.17,0),42); os_=(.80,.66,.52)[k]; f=pinta(E,c,telon('h_cum' if k==0 else 'b3',.5 if k==0 else .60,.42 if k==0 else .36,1.18 if k==0 else 1.42,3.6,os_,tinte=((1.,.98,.92),(1.08,.98,.9),(1.14,.96,.82))[k]),n,luz=(-.42,.9,.5),contra=(.9,.35,-.35),centro=(0,1.1,.1),radio=1.3)
    p=Papel(); c2=p.c; rotulo(c2,'10 AÑOS' if k==0 else '15 AÑOS' if k==1 else '24 AÑOS',540,1560,150,u+.05,.0,9,rot=3,col='#ffcf4a'); rotulo(c2,'La comida nunca\nme dejaba solo.',540,300,120,t,.12)
    f=p.sobre(f); f=latigo(f,520*(1-(t-C[k])/.12)+3,0) if t-C[k]<.12 else f; return final(f,i)
p3.dur=2.75
# --- 4. el día que se atrevió
def corazon(c2,x,y,r,ro=0.,op=1.): # corazón que se parte: ro 0→1
    for s in(1,-1):
        c2.save(); c2.translate(x+s*(8+70*ro),y+60*ro*ro); c2.rotate(s*18*ro); pa=skia.Path(); pa.moveTo(0,r*.95); pa.cubicTo(s*r*1.25,r*.15,s*r*1.05,-r*.95,s*r*.45,-r*.85); pa.cubicTo(s*r*.18,-r*.82,0,-r*.60,0,-r*.42)
        for k in range(1,6): pa.lineTo((r*.11 if k%2 else -r*.11)*(1 if ro>0 else .0)+0,-r*.42+k*(r*1.37)/6)
        pa.close(); c2.drawPath(pa,pin('#e0332d',255*op)); c2.drawPath(pa,pin(TINTA,255*op,max(5,r*.075))); q_=skia.Path(); q_.moveTo(s*r*.55,-r*.62); q_.quadTo(s*r*.82,-r*.55,s*r*.80,-r*.22); c2.drawPath(q_,pin('#ffb0a0',230*op,r*.09)); c2.restore()
def p4(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); of=sm((q-.15)/.35); mu=sm((q-2.75)/.5); ro=cl((q-2.62)/.35); va=sm((q-3.05)/.9); ta=sm((q-1.35)/.25)*(1-sm((q-2.75)/.25)); tr=.004*math.sin(q*50)*(1-ta)*(q<1.3)
    mF=v3(mix(-.02,.06,of)+tr,mix(1.08,1.20,of)-.30*mu,mix(.41,.40,of)-.08*mu)
    L=dict(F1); L.update(raiz=v3(0,.98-.02*mu,0),mundo=1,manoD=mF+v3(-.02,-.06,-.02),codoD=v3(-1.0,.92,.62),brI=(14,14,0,40) if q<2.7 else (12,8,0,24),punD='agarra',punI='abierta',boca='sonrisa' if q<2.60 else ('o' if q<2.95 else 'triste'),cejas=(.9+.2*mu,-.4-.7*mu),mira=(.35-.3*mu,.05-.8*mu),parp=.12+.32*mu,cab=(-3+20*mu,8-16*mu,4*math.sin(q*3)*(1-mu)),espalda=10*mu,rojo=.55*(1-mu)*of,homI=(-.4*mu,.3*mu),homD=(-.4*mu,.3*mu))
    w=el(E,L,dict(VIEJA,sup='camiseta',csup='#e4dccb',manga=.55,inf=None,pantalon='#3b3f52',zap='#6b4a34',suela='#2a1a12',acento='#6b4a34'),F1,sitio=(-.30,0,0),rumbo=34); h_=E.hueso(w['pecho']) if 'pecho' in w else None
    flores(E,T(*(mF+v3(0,.03,.02)))@RZ(-10-30*mu)@RX(14),mu)
    A=anda(va*1.8,A=.24) if q>3.05 else {}
    C=dict(raiz=v3(0,.98,0),boca='sonrisita' if q<1.35 else ('abierta' if int(q*8)%2 and q<2.5 else 'sonrisita'),cejas=(.9,-.7),parp=.22,cab=(4,-4,9*ta-3),mira=(-.2,0),brD=(12,10,0,30),brI=(12,20,0,85),punI='abierta',punD='abierta'); C.update({k_:v for k_,v in A.items() if k_ in('pieI','pieD','piI','piD','brI','brD','raiz')})
    if ta>0 and q<3.05: C.update(mundo=1,manoD=v3(mix(.20,-.19,ta),mix(1.1,1.462,ta)+.012*math.sin(q*16)*ta,mix(.2,.06,ta)),codoD=v3(.2,1.0,.4))
    crush(E,C,sitio=(.36+1.3*va,0,.04+.15*va),rumbo=mix(-52,80,sm((q-2.95)/.2)),capa=3)
    z=sm((t-2.5)/.6); c=camx(v3(-.02-.16*z,1.38,3.05-.75*z)+tem(t,.004+.02*math.exp(-abs(t-2.72)*9)),(-.0-.20*z,1.40-.06*z,0),40); f=pinta(E,c,telonh('h_par',c,.606,1.20+.10*z,2.2,.90-.20*z),n,luz=(-.45,.75,.6),contra=(.9,.35,-.4))
    p=Papel(); c2=p.c; suda(c2,c,w['cab'],t,4,.16,.45,15) if t<1.4 else None
    rotulo(c2,'Un día me atreví.',540,290,126,t,.08,1.36); dice(c2,'¡Ay, qué mono! Eres\ncomo un hermano.',600,300,84,(130,210),t,1.42,3.0,n)
    if 2.05<t<4.4: x,y,_=pantalla(c,(-.27,1.27,.2)); la=1+.10*math.sin(t*12)*(t<2.6); corazon(c2,x,y+20,118*reb((t-2.05)/.18)*la*(1-.0*ro),ro*1.1,1-ent((t-3.75)/.5))
    if t>2.64: onom(c2,'¡CRAC!',600,980,250,esc=reb((t-2.64)/.12)*(1-ent((t-3.35)/.12)),n=n,rot=-9)
    if t>2.9: # pétalos
        for j in range(7): u=t-2.9-j*.12; x,y,_=pantalla(c,(mF[0]+.05*math.sin(j*2),mF[1],mF[2])); c2.save(); c2.translate(x+60*math.sin(u*4+j),y+40+420*max(0,u)*max(0,u)+30*max(0,u)); c2.rotate(200*u+j*50); (c2.drawOval(skia.Rect.MakeXYWH(-15,-9,30,18),pin(('#d8352c','#e2799c','#f2b632')[j%3])),c2.drawOval(skia.Rect.MakeXYWH(-15,-9,30,18),pin(TINTA,255,4))) if u>0 else None; c2.restore()
    if 2.62<=t<2.72: f=impacto(f)
    f=p.sobre(f); return final(sale(entra(f,t),t,p4.dur),i,tono=(1.+.05*z,1.-.03*z,1.-.09*z))
p4.dur=4.6

# --- 6. la médica
def ecg(c2,t,y=1500,op=1.): # línea del corazón que recorre la pantalla
    p=skia.Path(); fin=min(1080,(t*900)); x=0; p.moveTo(0,y); 
    while x<fin:
        u=((x-60)%520)/520; d=0
        if .30<u<.36: d=-40*math.sin((u-.30)/.06*math.pi)
        elif .40<u<.43: d=50*math.sin((u-.40)/.03*math.pi)
        elif .43<=u<.49: d=-330*math.sin((u-.43)/.06*math.pi)
        elif .49<=u<.53: d=120*math.sin((u-.49)/.04*math.pi)
        elif .62<u<.74: d=-60*math.sin((u-.62)/.12*math.pi)
        p.lineTo(x,y+d); x+=6
    c2.drawPath(p,pin(TINTA,255*op,30)); g=pin('#ff4a36',150*op,26); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)); c2.drawPath(p,g); c2.drawPath(p,pin('#ff5a42',255*op,12)); c2.drawCircle(min(x,1080),y,16,pin('#fff3cf',255*op))
def hojamed(c): c.drawRect(skia.Rect.MakeWH(384,512),pin('#f4ecda')); [c.drawLine(40,150+44*k,(344,300,330,260)[k%4],150+44*k,pin('#8a8a92',255,7)) for k in range(4)]; c.save(); c.translate(192,400); corazon(c,0,0,60); c.restore(); fo=fuente('londrina',74); c.drawString('INFORME',192-fo.measureText('INFORME')/2,96,fo,pin('#2a5a68'))
def p6(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); k2=t>=2.05
    la=max(0,1-((q*1.35)%1)*4); su=sm((q-2.1)/.4)
    L=dict(F1); L.update(raiz=v3(0,.745,-.06),espalda=9.,cab=(6-4*su,16-14*su if q<2.05 else 0,2),mira=(.6,.05) if q<2.05 else (0,.1),boca='seria' if q<1.0 else ('triste' if not k2 else 'o'),cejas=(.8+.3*su,-.7-.4*su),parp=.22-.18*su,ojos=1.+.18*su,manoI=v3(.27,.80,.24),manoD=v3(-.27,.80,.24),codoI=v3(.8,.9,-.1),codoD=v3(-.8,.9,-.1),punI='abierta',punD='abierta',pieI=v3(.17,.26,.40),pieD=v3(-.17,.24,.38),piI=(8.,14.),piD=(-8.,18.),rodI=v3(.24,.75,.9),rodD=v3(-.24,.75,.9),tripa=(0,0,.004*math.sin(q*3)))
    w=el(E,L,dict(VIEJA,sup=None),F1,parpadeo=(.9,3.5),t=q,sitio=(-.24,0,0),rumbo=6); camilla(E,-.02,.655)
    M=dict(raiz=v3(0,.98,0),mundo=1,boca='abierta' if int(q*8)%2 and (.35<q<1.5 or 2.3<q<3.3) else 'seria',cejas=(.6,-.6),parp=.25,cab=(8,-6,-3),mira=(-.5,-.05),manoI=v3(.52,1.12,.30),codoI=v3(1.0,.9,.2),manoD=v3(.26,1.10,.40),codoD=v3(.1,.8,.5),punD='abierta',punI='agarra')
    medica(E,M,sitio=(.56,0,-.02),rumbo=-38); tablilla(E,T(.40,1.20,.36)@RY(-30)@RX(-24),hojamed)
    z=sm((t-1.95)/.5); pu=.012*math.exp(-(((t-2.35)%.74))*7)*(t>2.35); c=camx(v3(.13-.36*z,1.34+.04*z,3.15-1.45*z-pu*3)+tem(t,.003),(.13-.37*z,1.18+.15*z,0),39-3*z); f=pinta(E,c,telonh('h_med',c,.42,1.10+.20*z,2.4,.94-.34*z,cx=.52-.10*z),n,luz=(-.45,.85,.55),contra=(.9,.3,-.4))
    p=Papel(); c2=p.c; dice(c2,'Tienes 24 años…',430,290,96,(330,150),t,.25,1.95,n); dice(c2,'…y el corazón\nde uno de 60.',540,290,104,(330,150),t,2.12,9,n)
    if t>2.35: ecg(c2,t-2.35)
    f=p.sobre(f)
    if t>2.35: r=math.exp(-(((t-2.35)%.74))*6); f=np.clip(f.astype(np.float32)*np.float32([1-.22*r,1-.20*r,1+.10*r]),0,255).astype(np.uint8)
    return final(sale(entra(f,t),t,p6.dur),i,tono=(1.03,1.,.96))
p6.dur=4.2
# --- 8. la camiseta: escaparate, dependiente y clavo en la pared
def rotulogs(f,cam,y=2.52,z=-1.9,an=1.55,luz_=1.): # letrero de la tienda en la pared del fondo
    P=[pantalla(cam,v3(x,y+s*an*.28,z))[:2] for x,s in((-an/2,1),(an/2,1),(an/2,-1),(-an/2,-1))]; a=gsm('#ffffff'); h,w=a.shape[:2]; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(P)*Q); r=cv2.warpPerspective(a,M,(W,H),flags=cv2.INTER_LINEAR); al=r[...,3].astype(np.float32)/255*luz_; g=cv2.GaussianBlur(al,(0,0),26*Q); return np.clip(f.astype(np.float32)*(1-al[...,None])+al[...,None]*np.float32([255,250,240])+g[...,None]*np.float32([150,120,70])*1.1,0,255).astype(np.uint8)
def foco(f,x,y,r,fu=.35): yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=((xx/Q-x)/r)**2+((yy/Q-y)/(r*1.5))**2; g=np.exp(-d)[...,None]; return np.clip(f.astype(np.float32)*(1+fu*g)+g*np.float32([40,58,70])*fu,0,255).astype(np.uint8)
def p8a(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); br=sm((q-.35)/.3); L=dict(F1); L.update(raiz=v3(0,.98,0),cab=(-9*br,10,0),boca='sonrisita' if q<.5 else 'o',cejas=(1.1*br,-.4),parp=.2-.16*br,ojos=1.+.22*br,mira=(.25,.35),brI=(10,8,0,28),brD=(10,8,0,28),punI='abierta',punD='abierta')
    if q>.9: r=sm((q-.9)/.35); L.update(manoD=v3(mix(-.3,-.10,r),mix(.95,1.24,r),mix(.1,.34,r)),codoD=v3(-.7,.9,.2))
    w=el(E,L,VIEJA,F1,cinta=ROJO,sitio=(-.36,0,.20),rumbo=38,parpadeo=(.2,),t=q); mats(E); E.cil(E.grupo(),E.nm['hierro'],0,(.40,.025,-.35),.24,.025,.01,capa=3); E.cono(E.grupo(),E.nm['acero'],0,(.40,.05,-.35),(.40,1.95,-.35),.014,.014,0,capa=3); camiseta(E,T(.40,1.45+.004*math.sin(q*3),-.32)@RY(-14+3*math.sin(q*1.3)),z=1.08)
    z=sm(t/2.2); c=camx(v3(.0,1.42,3.35-.35*z)+tem(t,.003),(.02,1.42,0),39); f=telonh('h_tie',c,.44,1.50+.05*z,2.4,.84,cx=.505); f=rotulogs(f,c,2.31,-1.9,.86); f=pinta(E,c,f,n,luz=(.55,.85,.45),contra=(-.85,.35,-.35)); x,y,_=pantalla(c,(.40,1.45,-.32)); f=foco(f,x,y,330,.55*br)
    p=Papel(); c2=p.c; [destello(c2,x+dx,y+dy,sz*math.sin(math.pi*cl((t-t0)/.5)),rot=t*60) for dx,dy,sz,t0 in((-170,-190,70,.45),(190,-60,52,.75),(-60,230,46,1.05),(150,190,60,1.35))]; rotulo(c2,'Y entonces la vi.',540,1500,130,t,.10)
    f=p.sobre(f); return final(entra(f,t),i)
p8a.dur=2.2
def p8b(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); k=q>=1.55; de=sm((q-1.62)/.22); L=dict(F1); L.update(raiz=v3(0,.98,0),mundo=1,cab=(2-8*de,10,2),boca='seria' if q<1.6 else ('abierta' if q<2.0 else 'aprieta'),cejas=(.6-.8*de,-.6+1.6*de),parp=.22,mira=(.5,0),brI=(12,8,0,30),punD='senala',punI='puno',manoD=v3(mix(-.55,.02,de),mix(.95,1.30,de),mix(.2,.50,de)),codoD=v3(-1.0,.9,.6))
    el(E,L,VIEJA,F1,cinta=ROJO,sitio=(-.36,0,.08),rumbo=40); e2=sm((q-2.35)/.2); D=dict(raiz=v3(0,.98,0),cab=(4,-6-10*math.sin(q*9)*(.35<q<1.2),0),boca='abierta' if (int(q*8)%2 and (.2<q<1.3 or 2.4<q<3.3)) else 'seria',cejas=(.5+.6*e2,.2-.6*e2),ojos=1.+.2*e2,parp=.25-.2*e2,mira=(-.5,-.1),brI=(26,-20,0,95),brD=(16,28,-20,100),punI='abierta',punD='abierta'); dependiente(E,D,sitio=(.44,0,-.05),rumbo=-42)
    z=sm(t/3.6); c=camx(v3(0,1.42,3.10-.30*z)+tem(t,.003+.012*math.exp(-abs(q-1.7)*8)),(.02,1.40,0),40); f=telonh('h_tie',c,.44,1.24+.04*z,2.4,.86,cx=.515); f=pinta(E,c,rotulogs(f,c,2.12,-1.9,.60,.9),n,luz=(-.45,.85,.55),contra=(.9,.35,-.35))
    p=Papel(); c2=p.c; dice(c2,'De tu talla\nno hay.',760,300,92,(20,190),t,.15,1.5,n); dice(c2,'Dame la M.',352,330,104,(20,190),t,1.60,2.28,n,pinchos=1); dice(c2,'¡Si no\nte entra!',800,300,92,(0,190),t,2.36,9,n)
    f=p.sobre(f); return final(sale(f,t,p8b.dur),i)
p8b.dur=3.3
def puno_suelto(E,M4,lado=-1,cod=(.0,-.05,.42),z=1.2): # mano y antebrazo sueltos que agarran algo; M4: eje y = lo que agarra
    S=E.material; A=dict(capa=3); mp=S('hpiel',**PIEL,plumas=.42,tex=.085,bri=.45,brt=.98,rim=.95); mpc=S('hpielc',**PIEL,plumas=.34,tex=.075,bri=.30,brt=.984,rim=.95,clase=900); Hm=M4@RZ(-90)@T(0,-.054*z,-.026*z); mano(E,E.grupo(),mpc,E.hueso(Hm),lado,'puno',z,A); m=Hm[:3,3]; co=m+np.asarray(cod); g=E.grupo(); E.cono(g,mp,0,m,co,.031,.056,.02,**A); E.elip(g,mp,0,m*.45+co*.55,(.060,.13,.058),.03,rot=np.block([[eje(m,co)[0][:3,:3],np.zeros((3,1))],[np.zeros((1,3)),1]]),mus=104,de=.2,**A)
def p8c(t,i): # la clava en la pared de su cuarto
    q=dos(t); n=int(t*15); E=Escena(); mats(E); go=[q-.24,q-.64]; muro(E,-.10,'pared',4.,6.)
    if q<.95: # primer plano del martillo
        a=.5+.5*math.cos(2*math.pi*(q-.24)/.40); im=max([math.exp(-x*14) for x in go if x>=0]+[0]); cl_=.11-.034*sum(x>=0 for x in go); E.cil(E.grupo(),E.nm['acero'],0,(0,1.62,-.10+cl_/2),.0075,cl_/2,.002,rot=RX(90),capa=3); E.cil(E.grupo(),E.nm['acero'],0,(0,1.62,-.10+cl_),.017,.004,.002,rot=RX(90),capa=3)
        Mm=T(0,1.385,-.10+cl_+.055)@RX(mix(58,0,a**.8))@RY(90); martillo(E,Mm); puno_suelto(E,Mm,-1,(.06,-.16,.42),1.25)
        if .2<a<.95: [estela(E,(T(0,1.385,.02)@RX(mix(58,0,max(0,a-.35)))@np.r_[0,.235,0,1])[:3],(Mm@np.r_[0,.235,0,1])[:3],.04,['acero','blanco'],8,int(q*60),gr=(.002,.006))]
        c=camx(v3(.86,1.80,.62)+tem(t,.03*im),v3(-.02,1.55,.06)+tem(t,.02*im,4),36,giro=-3); f=pinta(E,c,degr('#2f5a5e','#142c31'),n,luz=(.75,.8,.45),contra=(-.55,.45,.6),centro=(0,1.55,.1),radio=.7); x_,y_,_=pantalla(c,(0,1.62,-.0))
        p=Papel(); c2=p.c; [(chispas(c2,x_,y_,70,360,12,j,u=x/.25,w=16),onom(c2,'¡TOC!',(330,740)[j],(420,480)[j],230,esc=reb(x/.10)*(1-ent((x-.24)/.1)),n=n,rot=(-10,8)[j])) for j,x in enumerate(go) if 0<=x<.36]; return final(entra(p.sobre(f),t),i)
    u=q-.95; camiseta(E,T(.27,1.62,-.055)@RZ(5*math.exp(-u*2.4)*math.sin(u*9)),z=1.0); nota(E,T(.27,1.13,-.09)@RZ(-3),'día 366',(.16,.095)); L=dict(F1); L.update(raiz=v3(0,.98,0),cab=(-5,12,0),mira=(.4,.2),boca='sonrisita',cejas=(-.2,.6),parp=.25,manoI=v3(.36,1.0,.06),manoD=v3(-.36,1.0,.06),codoI=v3(.8,1.15,-.25),codoD=v3(-.8,1.15,-.25),punI='puno',punD='puno'); el(E,L,VIEJA,F1,cinta=ROJO,sitio=(-.24,0,.72),rumbo=128)
    z=sm(u/2.6); c=camx(v3(.06,1.50,3.80-.50*z)+tem(t,.003),(.03+.03*z,1.42+.03*z,0),37); f=pinta(E,c,degr('#2f5a5e','#142c31'),n,luz=(-.45,.8,.65),contra=(.9,.3,.1),centro=(0,1.3,.4),radio=1.8); x,y,_=pantalla(c,(.27,1.60,-.05)); f=foco(f,x,y,330,.55); p=Papel(); c2=p.c; rotulo(c2,'No es para hoy.',540,300,140,u,.35,9,col='#ffcf4a'); f=p.sobre(f); f=latigo(f,460*(1-u/.12)+3,0) if u<.12 else f; return final(sale(f,t,p8c.dur),i)
p8c.dur=3.5
# --- 12. el vestuario: quiere dejarlo
def p12(t,i):
    q=dos(t); n=int(t*15); E=Escena(); suelo(E,solo=1); banquillo(E,-.02,.46); vi=sm((q-1.55)/.55); si=sm((q-2.05)/.40); mi=sm((q-2.75)/.3); su=sm((q-5.75)/.45); ap=sm((q-6.35)/.12)
    L=dict(F1,gordo=.92,mus=.18); L.update(raiz=v3(0,.555,-.02),espalda=mix(26,8,mi)-6*su,cab=(mix(24,2,mi)-6*su,mix(0,34,mi)*(1-su),mix(4,0,mi)),mira=(.5*mi*(1-su),-.8*(1-mi)+.05),boca='triste' if q<5.75 else 'seria',cejas=(1.-1.1*su,-1.1+2.1*su),parp=mix(.48,.20,mi)-.06*su,mundo=1,manoI=v3(-.20,.80+.03*ap,.36),manoD=v3(-.44,.80+.03*ap,.36),codoI=v3(.05,.75,.0),codoD=v3(-.75,.75,.0),punI='agarra',punD='agarra',pieI=v3(-.12,.075,.36),pieD=v3(-.52,.075,.36),rodI=v3(-.10,.6,1.),rodD=v3(-.55,.6,1.),rojo=.25)
    w=el(E,L,VIEJA,F1,sitio=(-.32,0,0),parpadeo=(1.2,3.6,5.2),t=q); a_,b_=w['munecaI']+v3(-.01,-.045,.05),w['munecaD']+v3(.01,-.045,.05); mc=E.material('cintaS',luz=ROJO,medio='#9a2220',sombra='#4e0f14',hondo='#25060a',plumas=.5,tex=.1,clase=906); m_=(a_+b_)/2+v3(0,-.055*(1-ap),.01); g=E.grupo(); [E.cono(g,mc,0,p0,p1,.013,.013,0,ez=.35,capa=3) for p0,p1 in((a_,m_),(m_,b_))]
    if vi>0: # el viejo entra y se sienta a su lado
        x=mix(1.45,.42,vi); y=mix(.98,.555,si); V=dict(raiz=v3(0,y,-.02*si),espalda=8*si,cab=(4,-30*mi+4*math.sin(q*2.2)*(3<q<5.6),0),mira=(-.5*mi,0),boca='sonrisita' if not(3.0<q<4.5 or 4.85<q<5.5) else ('abierta' if int(q*8)%2 else 'sonrisita'),cejas=(.4,.1),parp=.30,brI=(10,12,0,34),brD=(10,12,0,34),punI='puno',punD='puno')
        if si<.05: A=anda(vi*1.3,A=.26); V.update({k:v for k,v in A.items() if k!='raiz'})
        else: V.update(mundo=1,pieI=v3(x+.20,.075,mix(.05,.36,si)),pieD=v3(x-.16,.075,mix(.05,.36,si)),rodI=v3(x+.26,.6,1.),rodD=v3(x-.2,.6,1.),manoI=v3(x+.22,mix(.9,.62,si),mix(.1,.30,si)),codoI=v3(x+.7,.8,-.1),manoD=v3(mix(x-.25,-.06,mi),mix(mix(.9,.62,si),1.035+.012*math.sin(q*14)*(q<3.4),mi),mix(mix(.1,.30,si),-.03,mi)),codoD=v3(x-.4,.9,.5),punD='abierta',punI='abierta')
        viejo(E,V,sitio=(x,0,-.02),rumbo=mix(-90,-8,sm((vi-.80)/.2)) if vi<1 else -8,capa=3)
    z=sm(t/7.); cz=sm((t-5.7)/.5); c=camx(v3(.0-.25*cz,1.06+.02*cz,2.95-.25*z-.75*cz)+tem(t,.003),(.02-.31*cz,.90+.12*cz,0),40); f=pinta(E,c,telonh('h_ves',c,.44,1.12+.05*z+.10*cz,2.2,.80+.08*cz,cx=.52),n,luz=(-.42,.85,.55),contra=(.9,.35,-.35),centro=(0,.8,0))
    p=Papel(); c2=p.c; rotulo(c2,'DÍA 75',540,190,110,t,-.2,1.75,rot=-3,col='#ffcf4a'); rotulo(c2,'Casi lo dejo.',540,340,140,t,.12,1.75); dice(c2,'Yo también era\nel último de la fila.',600,330,88,(170,190),t,2.95,4.70,n); dice(c2,'Vuelve mañana.',620,330,112,(150,220),t,4.82,6.1,n)
    if ap>0 and t<6.75: x,y,_=pantalla(c,m_); chispas(c2,x,y,60,230,10,3,u=(t-6.35)/.3,w=13) if 0<t-6.35<.3 else None
    f=p.sobre(f); return final(sale(entra(f,t),t,p12.dur),i,tono=(1.04-.04*cz,1.,.94+.05*cz))
p12.dur=6.9
# --- 13. despierta antes que la alarma
def p13(t,i):
    q=dos(t); n=int(t*15); E=Escena(); S=mats(E); M=E.nm; to=sm((q-1.15)/.35); cl1=q>=1.62; E.caja(E.grupo(),M['madera'],0,(0,-.06,0),(.60,.06,.42),.012,capa=3); E.caja(E.grupo(),M['madera'],0,(0,-.62,-.02),(.54,.50,.38),.01,capa=3); h=E.hueso(T(0,.112-.004*(cl1 and q<1.72),.02)); cr=S('reloj',luz='#d8352c',medio='#a8241f',sombra='#560f12',hondo='#2a070a',brillo='#ffb09a',plumas=.5,tex=.09,texf=20,bri=.9,brt=.94,rim=.9,clase=830); E.caja(E.grupo(),cr,h,(0,0,0),(.205,.100,.085),.034,capa=3); gp=E.grupo(); E.caja(gp,M['negro'],h,(0,.002,.080),(.165,.070,.012),.016,capa=3); E.calco(gp,h,(0,.002,.09),(.150,.0675,.03),E.textura(('dig','5:29',True),digitos('5:29',True)),cara=.6); E.caja(E.grupo(),M['blanco'],h,(0,.104-(.012 if cl1 else 0),-.005),(.075,.013,.032),.010,capa=3); [E.elip(E.grupo(),M['negro'],h,(s*.145,-.100,.03),(.026,.018,.026),0,capa=3) for s in(1,-1)]
    if q>1.1: # la mano baja despacio, con un dedo
        y=mix(.62,.262-(.012 if cl1 and q<1.75 else 0),to); mu=v3(-.02,y+.115,.03); co=mu+v3(-.24,.40,.30); A=dict(capa=3); mp=S('hpiel',**PIEL,plumas=.42,tex=.085,bri=.45,brt=.98,rim=.95); mpc=S('hpielc',**PIEL,plumas=.34,tex=.075,bri=.30,brt=.984,rim=.95,clase=900); g=E.grupo(); E.cono(g,mp,0,mu,co,.030,.054,.02,**A); Mm=np.eye(4); Mm[:3,:3]=(RY(35)@RX(172))[:3,:3]; Mm[:3,3]=mu; mano(E,E.grupo(),mpc,E.hueso(Mm),1,'senala',1.35,A)
    z=sm(t/2.6); c=camx(v3(.08,.33,1.42-.16*z)+tem(t,.002),v3(0,.205+.05*to,0),39,giro=-3); f=pinta(E,c,telon('b2',.32,.36,1.7,6,.40,tinte=(1.18,1.,.80)),n,luz=(-.5,.8,.55),contra=(.85,.35,-.3),centro=(0,.2,0),radio=1.1)
    p=Papel(); c2=p.c; rotulo(c2,'Un día me desperté',540,290,108,t,-.05); rotulo(c2,'antes que la alarma.',540,412,100,t,.55,col='#ffcf4a')
    if cl1 and t<2.1: onom(c2,'clic',700,760,130,esc=reb((t-1.62)/.1)*(1-ent((t-1.95)/.12)),n=n,rot=8,cols=('#f7ecd4','#f2b632'))
    f=p.sobre(f); return final(sale(entra(f,t),t,p13.dur),i,tono=(1.08,1.,.92))
p13.dur=2.5
# --- 15. la descuelga: ¿me cabe?
def p15(t,i):
    q=dos(t); n=int(t*15)
    if t<2.35:
        E=Escena(); mats(E); muro(E,-.10,'pared',4.,6.); al=sm((q-.65)/.35); ba=sm((q-1.15)/.5); F=dict(F2,gordo=.12,mus=.62,defi=.40); X,Y,Z=mix(.27,.05,ba),mix(1.62+.05*sm((q-1.0)/.12),1.30,ba),mix(-.055,.98,ba)
        E.cil(E.grupo(),E.nm['acero'],0,(.27,2.02,-.05),.0075,.05,.002,rot=RX(90),capa=3); nota(E,T(.27,1.13,-.09)@RZ(-3),'día 366',(.16,.095)); camiseta(E,T(X,Y,Z)@RZ(4*math.sin(q*9)*ba*(1-ba)),z=1.0,percha=True)
        L=dict(F); L.update(raiz=v3(0,.98,0),mundo=1,cab=(-5+14*ba,14-10*ba,0),mira=(.4,.2-.4*ba),boca='seria',cejas=(.2,.3),parp=.22,manoD=v3(-.57,.96,.75),manoI=v3(mix(.08,X+.0,al),mix(.98,Y+.335,al),mix(.78,Z+.03,al)),codoI=v3(.35,1.0,.6),codoD=v3(-1.1,1.1,.7),punI='agarra' if al>.8 else 'abierta',punD='puno')
        el(E,L,dict(VIEJA,sup=None),F,cinta=ROJO,sitio=(-.27,0,.70),rumbo=mix(128,104,ba)); z=sm(t/2.3); c=camx(v3(.06,1.50,3.75-.30*z)+tem(t,.003),(.03,1.42,0),37); f=pinta(E,c,degr('#2f5a5e','#142c31'),n,luz=(-.45,.8,.65),contra=(.9,.3,.1),centro=(0,1.3,.4),radio=1.8); x,y,_=pantalla(c,(X,Y,Z)); f=foco(f,x,y,330,.5); p=Papel(); c2=p.c; rotulo(c2,'DÍA 120',540,290,190,t,-.1,2.2,col='#ffcf4a'); f=p.sobre(f); return final(entra(f,t),i)
    r=q-2.35; E=Escena(); mats(E); F=dict(F2,gordo=.10,mus=.62,defi=.40); ti=.5+.5*math.sin(r*15); at=sm((r-.12)/.3); L=dict(F); L.update(raiz=v3(0,.98,0)+tem(q,.004*at),espalda=-3+3*math.sin(r*15)*at,ladeo=5*math.sin(r*7.5)*at,brI=(158-6*ti,10,0,34+18*ti),brD=(158+6*ti,10,0,52-18*ti),punI='abierta',punD='abierta',cab=(10,0,8*math.sin(r*7.5)*at),boca='aprieta',parp=.9)
    w=el(E,L,dict(VIEJA,sup=None),F); mt=tela(E.material,ONIX); hc=E.hueso(w['pecho']) if 'pecho' in w else 0; cb=w['cab']; g=E.grupo(); A=dict(capa=3); C0=(cb@np.r_[0,.10,0,1])[:3]
    for s,l in((1,'I'),(-1,'D')): m_=w['mano'+l][:3,3]; E.cono(g,mt,0,C0+v3(s*.05,-.02,0),C0*.35+m_*.65,.150,.085,.06,mus=430+s,de=.6,**A)
    E.elip(g,mt,0,C0+v3(0,.02,.015),(.165,.175,.165),.05,**A); E.tubo(g,mt,0,C0+v3(0,-.22,.01),C0+v3(0,.0,.0),.205,.160,.012,.05,ez=.9,**A); E.calco(g,E.hueso(T(*(C0+v3(0,-.02,.15)))),(0,0,0),(.070,.070,.12),E.textura('gs'+AZGS,gs(AZGS)),cara=.1)
    os_=1-.0*r; c=camx(v3(0,1.62,2.35-.25*r)+tem(t,.006),(0,1.66,0),40); f=pinta(E,c,degr('#7a2f22','#24100f'),n,luz=(-.45,.8,.6),contra=(.9,.35,-.35)); p=Papel(); c2=p.c; suda(c2,c,w['cab'],t,2,.14,.45,16,2.5); f=p.sobre(f); ne=ent((r-1.05)/.14); f=(f.astype(np.float32)*(1-ne)).astype(np.uint8)
    p=Papel(); c2=p.c; letras(c2,'¿ME CABE?',540,mix(330,860,sm((r-1.05)/.2)),mix(165,186,sm((r-1.05)/.2)),esc=reb((r-.20)/.15),rot=-4,col='#ffcf4a') if r>.2 else None; rotulo(c2,'PARTE 2',540,1120,150,r,1.45,9,rot=-3); f=p.sobre(f)
    if r<.1: f=latigo(f,460*(1-r/.1)+3,90)
    return final(f,i,vi=1-.0*ne)
p15.dur=4.9
