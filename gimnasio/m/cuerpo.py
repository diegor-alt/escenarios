# cuerpo.py: el muñeco (huesos, músculo, grasa, ropa y cara) a partir de una postura y una forma
import numpy as np,math,skia
from lienzo import *
v3=lambda *a:np.array(a,float)
def ik(a,b,l1,l2,polo): # codo/rodilla
    a,b,polo=map(lambda q:np.asarray(q,float),(a,b,polo)); d=b-a; L=np.linalg.norm(d); L2=min(L,(l1+l2)*.9995); d=d/max(L,1e-9); b=a+d*L2; x=(l1*l1-l2*l2+L2*L2)/(2*L2); h=math.sqrt(max(0,l1*l1-x*x)); p=polo-a; p=p-d*(p@d); p/=max(np.linalg.norm(p),1e-9); return a+d*x+p*h,b
FORMA=dict(gordo=0.,mus=.35,defi=.2,cuello=1.,alto=1.,cabeza=1.,rojo=0.,fem=0.,cabezon=1.,nin=0.)
PIEL=dict(luz='#e9824f',medio='#cb5f36',sombra='#8f3423',hondo='#431410',brillo='#f9b27c')
PIELES=dict(naranja=PIEL,oscura=dict(luz='#8f5230',medio='#743d22',sombra='#472013',hondo='#210d08',brillo='#b87446'),clara=dict(luz='#f0a578',medio='#d67f56',sombra='#98503a',hondo='#4b1f18',brillo='#fccfa4'),oliva=dict(luz='#c98a52',medio='#a86a3a',sombra='#6c3a20',hondo='#33170c',brillo='#e9b27a'))
def pose0(): return dict(raiz=v3(0,.98,0),gira=0.,incl=0.,lado=0.,espalda=0.,torsion=0.,ladeo=0.,pecho=0.,cab=(0.,0.,0.),cue=(0.,0.),homI=(0.,0.),homD=(0.,0.),manoI=None,manoD=None,codoI=None,codoD=None,brI=(8,10,0,25),brD=(8,10,0,25),pieI=v3(.13,.075,.02),pieD=v3(-.13,.075,.02),rodI=None,rodD=None,piI=(12.,0.),piD=(-12.,0.),punI='puno',punD='puno',giI=None,giD=None,flex=(0.,0.),resp=0.,tripa=(0.,0.,0.))
def persona(E,pose=None,forma=None,ropa=None,piel='naranja',pelo='rizos',cpelo='#17151c',cara=None,cinta=None,nombre='h',escala=1.,sitio=(0,0,0),rumbo=0.,capa=3):
    q=pose0(); q.update(pose or {}); F=dict(FORMA); F.update(forma or {}); ro=dict(sup='tirantes',csup='#2a2c33',inf='#1b1d24',zap='#e8e4da',suela='#f6f2e6',cal='#f1ede2'); ro.update(ropa or {}); ca=dict(ojos=1.,mira=(0.,0.),cejas=(0.,0.),boca='seria',parp=.30); ca.update(cara or {})
    g,m,d,fe=F['gordo'],F['mus'],F['defi'],F['fem']; fk=max(fe,F['nin']); S=E.material; pp=PIELES[piel] if isinstance(piel,str) else piel; n=nombre
    ro_j=F['rojo']; ppc={k:mezcla(v,x,ro_j*y) for (k,v),x,y in zip(pp.items(),('#e2452f','#b92c22','#741714','#3a0a0c','#ff9a78'),(.75,.75,.7,.5,.6))} if ro_j>0 else pp; mp=S(n+'piel',**pp,plumas=.42+.25*d,tex=.085,bri=.42+.2*d,brt=.980-.008*d,rim=.95); mpo=S(n+'oreja',luz=ppc['luz'],medio=ppc['medio'],sombra=mezcla(ppc['medio'],ppc['sombra'],.75),hondo=ppc['sombra'],plumas=.15,tex=.06,rim=.95,t1=.12,t2=-.35,t3=.2,clase=900); mpc=S(n+'pielc',**ppc,plumas=.34-.22*fe,tex=.075-.035*fe,bri=.30,brt=.984,rim=.95,clase=900)
    O=T(*sitio)@RY(rumbo); esc=escala
    if esc!=1: raise ValueError
    h=lambda M:E.hueso(M); r=q['raiz']; pel=O@T(*r)@RY(q['gira'])@RX(q['incl'])@RZ(q['lado']); hp=h(pel)
    lum=pel@T(0,.07,0)@RX(q['espalda'])@RZ(q['ladeo'])@RY(q['torsion']*.4); hl=h(lum); pec=lum@T(0,.235,0)@RX(q['pecho'])@RY(q['torsion']*.6); hc=h(pec)
    g1=E.grupo(); KW=dict(capa=capa); el=lambda *a,**o:E.elip(g1,mp,*a,**{**KW,**o}); co=lambda *a,**o:E.cono(g1,mp,*a,**{**KW,**o}); resp=q['resp']*.012
    an=.168+.072*m+.030*g-.026*fe; ci=1-.10*min(1,m)*d*(1-g) # medio ancho de hombros; cintura
    # tronco
    el(hp,(0,-.015,-.005),((.128+.012*m)*ci+.062*g+.017*fe,.105,.098+.008*m+.055*g+.006*fe),.05); el(hl,(0,.055,0),((.104+.016*m)*ci+.118*g-.016*fe,.150,.078+.018*m+.097*g-.009*fe),.06)
    el(hc,(0,.02,-.008),(.148+.050*m+.056*g+resp-.030*fe,.205,.106+.040*m+.052*g+resp-.018*fe),.05); af=1-.18*fe; [el(hp,(s_*.056,-.062,-.050),(.076,.080,.064),.045) for s_ in(1,-1)] if fe else None
    tx_,ty_,tz_=q['tripa']
    if g>.02: el(hl,(tx_,.015-.02*g+ty_,.052+.075*g+tz_),(.10+.115*g,.095+.085*g,.05+.135*g),.07,mus=1,de=.25*g); el(hl,(.075+.07*g+.5*tx_,-.05+.5*ty_,-.005),(.05+.055*g,.05+.02*g,.06+.05*g),.05); el(hl,(-.075-.07*g+.5*tx_,-.05+.5*ty_,-.005),(.05+.055*g,.05+.02*g,.06+.05*g),.05)
    for s in(1,-1):
        if fe>.5: el(hc,(s*.056,.022,.068+resp),(.054,.054,.042),.030,RZ(s*-8)@RY(s*14),mus=2 if s>0 else 3,de=.10)
        else: el(hc,(s*(.078+.012*m+.012*g),.062-.030*g,.066+.026*m+.034*g+resp),(.078+.034*m+.012*g,.056+.026*m+.006*g,.030+.040*m+.030*g),.014+.03*(1-d),RZ(s*-14)@RY(s*18),mus=2 if s>0 else 3,de=.12+.88*d if g<.5 else .35)
        co(hc,(s*(.108+.040*m+.02*g-.040*fe),.055,-.030),(s*(.078+.010*m+.03*g-.030*fe),-.185,-.018),(.050+.034*m+.012*g)*(1-.24*fe),(.030+.006*m)*(1-.2*fe),.035+.02*fe,mus=4 if s>0 else 5,de=.75*d,ez=1.15)
        co(hc,(s*.040,.225,-.034),(s*(an-.028),.158,-.022),(.034+.034*m+.012*g)*(1-.30*fe),(.030+.024*m)*af,.04,mus=6 if s>0 else 7,de=.55*d)
        el(hc,(s*.062,.03,-.088-.012*m),(.052+.016*m,.10,.030+.014*m),.03,mus=20 if s>0 else 21,de=.7*d); co(hl,(s*.026,-.06,-.074-.012*m-.05*g),(s*.030,.20,-.088-.012*m-.03*g),.024+.008*m,.026+.008*m,.03,mus=22 if s>0 else 23,de=.7*d)
        el(hl,(s*(.086+.014*m+.03*g-.018*fe),.035,.030),(.030+.012*m,.085,.045-.006*fe),.03,RZ(s*8),mus=8 if s>0 else 9,de=.7*d)
        if d>.15 and g<.45:
            for i,y in enumerate((.158,.108,.056,-.012)): el(hl,(s*(.031+.001*i),y,.068+.024*m-.004*i-.012*(i==3)),(.031,.026+.012*(i==3),.017+.010*d),.012,mus=30+2*i+(s>0),de=max(0,(d-.15)*1.18)*(1-.55*fe))
            for i in range(3 if fe<.5 else 0): co(hc,(s*(.126+.024*m-.008*i),-.050-.036*i,.030),(s*(.096+.016*m-.006*i),-.068-.038*i,.070+.014*m),.0125,.0085,.022,mus=40+2*i+(s>0),de=max(0,(d-.4)*.8))
    # cuello y cabeza
    lc=(.150+.012*m)*F['cuello']*(1-.42*g); cf=1-.25*fe; cu=pec@T(0,.205,-.018)@RX(12+q['cue'][0])@RZ(q['cue'][1]); hk=h(cu); cab_=math.radians(min(0,q['cab'][0])); nuca=lambda x,y,z: v3(x,lc+y*math.cos(cab_)-z*math.sin(cab_),.004+y*math.sin(cab_)+z*math.cos(cab_)); co(hk,(0,-.05,0),nuca(0,.05,0),(.060+.032*m+.022*g)*cf,(.050+.018*m+.022*g)*cf,.035)
    for s in(1,-1): co(hk,nuca(s*.046,.035,-.008),(s*.016,-.03,.062+.02*m-.014*fe),(.013+.006*m)*(1-.3*fe),(.011+.004*m)*(1-.3*fe),.018,mus=10 if s>0 else 11,de=.65*d)
    cz=F['cabeza']; he=cu@T(0,lc,.004)@RY(q['cab'][1])@RX(-12+q['cab'][0])@RZ(q['cab'][2]); hh=h(he); iH,kH=len(E.P),len(E.K); gc=E.grupo(); A=dict(KW)
    J=F.get('mand',.75*min(1,m)*(1-g)); E.caja(gc,mpc,hh,(0,.160*cz,-.006),(.088+.006*g,.110,.098),.050-.012*J,.03,**A); E.caja(gc,mpc,hh,(0,.056*cz+.010*fk,.012),(.078+.022*g+.008*J-.010*fk,.082-.010*fk,.085+.006*g-.004*fk),.036-.012*J,.05-.022*J,tx=.02+.10*g-.02*J if not fe else .30,**A)
    E.elip(gc,mpc,hh,(0,-.020-.004*J+.014*fk,.068+.006*J-.002*fk),((.046+.012*g)*(1-.46*fk),.030-.008*fk,.032-.006*fe),.03-.012*J,mus=9,de=.0,**A)
    if g>.02:
        for s in(1,-1): E.elip(gc,mpc,hh,(s*(.062+.014*g),.040,.052),(.030+.026*g,.038+.016*g,.036+.016*g),.04,**A)
        E.elip(gc,mpc,hh,(0,-.045,.030),(.060+.034*g,.030+.022*g,.050+.026*g),.022,mus=2,de=.8,**A); E.elip(gc,mpc,hh,(0,0,.045),(.05,.03,.05),.03,mus=3,de=.8,**A)
    for s in(1,-1):
        c=v3(s*(.100+.004*g-.008*fe),.112,-.020); E.elip(gc,mpo,hh,c+v3(s*.017,0,0)*(1-.4*fe),(.012,.050*(1-.26*fe),.034*(1-.26*fe)),.010,RY(s*32)@RZ(s*-10),**A); E.elip(gc,mpo,hh,c+v3(s*.030,.006,.012)*(1-.4*fe),(.010,.028*(1-.3*fe),.017*(1-.3*fe)),.006,RY(s*32)@RZ(s*-10),op=1,**A)
        E.elip(gc,mpc,hh,(s*(.060+.004*J),.066+.012*J,.066+.008*J),(.030,.018,.022),.03-.012*J,**A)
        if J>.4 and g<.15: E.elip(gc,mpc,hh,(s*.097,.034,.066),(.016,.046,.034),.045,RZ(s*16),op=1,**A)
    nz_=1-.36*fe-.24*F['nin']; E.cono(gc,mpc,hh,(0,.142,.090-.004*fe),(0,.086+.004*fe,.124-.010*fe),.0110*nz_,.0185*nz_,.018,**A); E.elip(gc,mpc,hh,(0,.082+.004*fe,.110-.006*fe),(.020*nz_,.0165*nz_,.030*nz_),.016,**A)
    for s in(1,-1): E.elip(gc,mpc,hh,(s*.0185*nz_,.076+.004*fe,.108-.006*fe),(.0135*nz_,.0110*nz_,.017*nz_),.008,**A)
    E.cono(gc,mpc,hh,(-.060,.151,.084-.006*fe),(.060,.151,.084-.006*fe),.0150-.004*fk,.0150-.004*fk,.020,**A)
    for s in(1,-1): E.elip(gc,mpc,hh,(s*.0385,.120,.116),(.029,.0235,.022),.008,op=1,**A)
    # ojos, párpados y cejas
    mo=S('ojo',luz='#fbf6e8',medio='#efe6d0',sombra='#b9a88e',hondo='#8d7a66',plumas=0,tex=.02,rim=0,t1=-.1,t2=-.4,t3=.2,clase=901); mi=S('pupila',luz='#120d10',medio='#120d10',sombra='#0c0809',hondo='#0c0809',plumas=0,tex=0,rim=0,clase=901); mq=S(n+'ceja',luz='#1d1716' if not fe else mezcla(cpelo,'#1a0d08',.72),medio='#15100f' if not fe else mezcla(cpelo,'#140a06',.80),sombra='#0c0808',hondo='#080505',plumas=0,tex=.05,rim=.3,clase=902)
    ab,ce,cg=ca['ojos'],ca['cejas'][0],ca['cejas'][1]; ro_=(.0205+.0022*fe+.0030*F['nin'])*(.86+.14*min(ab,1)+.22*max(0,ab-1))
    for s in(1,-1):
        c=v3(s*.0375,.120,.0905); go=E.grupo(); E.elip(go,mo,hh,c,(ro_*1.18,ro_*.96,.0175),0,**A); mx_,my_=ca['mira']; pr=ro_*(.40 if ab<=1.1 else .30); (E.elip(go,S(n+'iris',luz=mezcla(ro['iris'],'#ffffff',.18),medio=ro['iris'],sombra=mezcla(ro['iris'],'#101418',.45),hondo='#101418',plumas=0,tex=.03,rim=0,t1=-.1,t2=-.4,clase=901),hh,c+v3(mx_*ro_*.62,my_*ro_*.55,.0165),(pr*1.62,pr*1.62,.02),0,op=3,**A) if ro.get('iris') else None); E.elip(go,mi,hh,c+v3(mx_*ro_*.62,my_*ro_*.55,.0168),(pr*(.86 if ro.get('iris') else 1.),pr*(.86 if ro.get('iris') else 1.),.02),0,op=3,**A)
        cie=ca['parp'] if not isinstance(ca['parp'],(tuple,list)) else ca['parp'][0 if s>0 else 1]; gp=E.grupo(); E.elip(gp,mpc,hh,c,(ro_*1.18+.0034,ro_*.96+.0034,.0208),0,**A); E.corte(gp,mpc,hh,c+v3(0,ro_*(1-2*cie),0),RZ(s*(-10*cg))@RX(180),**A) # párpado de arriba
        gq=E.grupo(); E.elip(gq,mpc,hh,c,(ro_*1.18+.0030,ro_*.96+.0030,.0203),0,**A); E.corte(gq,mpc,hh,c+v3(0,-ro_*(1-.5*max(0,cie-.1)-.16*(ab<1.05)),0),RX(0),**A)
        gj=E.grupo(); bj=1-.52*fk; yi,yo=.1525+.018*ce-.013*cg,.1585+.013*ce+.007*cg; E.cono(gj,mq,hh,(s*.0150,yi,.1085),(s*.042,(yi+yo)/2+.005,.1065),.0072*bj,.0086*bj,.006,**A); E.cono(gj,mq,hh,(s*.042,(yi+yo)/2+.005,.1065),(s*.0720,yo-.004,.0885),.0086*bj,.0042*bj,.006,**A)
        if fe>.6: # pestañas: siguen el párpado de arriba
            gl_=E.grupo(); yl_=ro_*(1-2*cie)*.92; pt=[c+v3(s*u*ro_*1.16,yl_+.0035-.010*u*u*(u>0)-.006*u*u*(u<=0),.0205-.010*abs(u)**1.7) for u in(-.85,-.4,.1,.55,.95)]; [E.cono(gl_,mq,hh,pt[i_],pt[i_+1],(.0014,.0022,.0028,.0030)[i_],(.0022,.0028,.0030,.0026)[i_],.001,**A) for i_ in range(4)]; [E.cono(gl_,mq,hh,pt[i_],pt[i_]+v3(s*(.006+.003*i_),.008+.001*i_,.002),.0016,.0005,.001,**A) for i_ in(2,3,4)]
    # boca (dibujada) sobre la cara
    if ca['boca']: E.calco(gc,hh,(0,.034,.085),(.082,.052,.075),E.textura(('boca',ca['boca'],pp['sombra'],fe>.5),boca_f(ca['boca'],pp) if fe>.5 else boca(ca['boca'],pp)),cara=.34)
    # pelo
    if pelo:
        mh=S(n+'pelo'+cpelo,luz=mezcla(cpelo,'#5b6480',.40),medio=mezcla(cpelo,'#2f3650',.32),sombra=cpelo,hondo='#070608',brillo=mezcla(cpelo,'#93a0c4',.6),t1=.52,t2=.12,plumas=.7,tex=.16,texf=30,bri=.7,brt=.95,rim=.3,clase=903); mf=S(n+'rapado',luz=mezcla(pp['luz'],cpelo,.62),medio=mezcla(pp['medio'],cpelo,.66),sombra=mezcla(pp['sombra'],cpelo,.7),hondo=pp['hondo'],plumas=.2,tex=.20,texf=60,rim=.18,clase=904); gh=E.grupo(); a=np.random.RandomState(7)
        if pelo!='calvo':
            E.caja(gc,mf,hh,(0,.200,-.060),(.12,.072,.092),.02,op=3,**A)
            if pelo=='rizos' and ro.get('gorro'):
                for i,x in enumerate((-.070,-.044,-.016,.014,.042,.068)): E.toro(gh,mh,hh,(x,.172-.006*(i%2),.100-.012*abs(i-2.5)*.6),.0150,.0098,150,.006,RZ(30*(-1)**i)@RY(20*(i-2.5)),mus=80+i,de=.8,**A)
            elif pelo=='rizos':
                E.caja(gh,mh,hh,(0,.262,-.006),(.084,.030,.090),.028,.02,**A)
                for i in range(26): t=i/26; x=a.uniform(-.078,.078); zz=.092-.18*(i%6)/5+a.uniform(-.01,.01); y=.282+a.uniform(-.006,.026)-.05*max(0,zz-.07); R=RX(a.uniform(-50,50))@RZ(a.uniform(-60,60))@RY(a.uniform(0,180)); rr=a.uniform(.016,.024); E.toro(gh,mh,hh,(x,y,zz),rr,.0115,a.uniform(110,170),.006,R,mus=50+i,de=.8,**A)
                for i,x in enumerate((-.055,-.026,.004,.034,.060)): E.toro(gh,mh,hh,(x,.252-.010*(i%2),.098),.0165,.0108,140,.006,RZ(25*(-1)**i)@RY(20*(i-2)),mus=80+i,de=.8,**A)
            elif pelo=='cepillo': E.caja(gh,mh,hh,(0,.272,-.008),(.090,.040,.098),.014,.0,tx=.03,**A)
            elif pelo=='tupe': E.caja(gh,mh,hh,(0,.262,-.012),(.086,.030,.090),.026,.02,**A); [E.elip(gh,mh,hh,(x,.292+.012*math.cos(x*22),.060-.02*abs(i-2)),(.028,.030,.055),.012,RX(-28)@RZ(6*(i-2)),mus=60+i,de=.9,**A) for i,x in enumerate((-.060,-.030,0,.030,.060))]
            elif pelo=='largo': E.elip(gh,mh,hh,(0,.205,-.030),(.108,.108,.112),.02,**A); E.elip(gh,mh,hh,(0,.10,-.075),(.105,.13,.055),.03,**A); E.elip(gh,mh,hh,(0,.27,.05),(.09,.035,.06),.03,**A); E.elip(gh,mh,hh,(.02,.11,.118),(.075,.105,.06),.012,op=1,**A)
            elif pelo=='mono': E.elip(gh,mh,hh,(0,.212,-.020),(.100,.090,.108),.02,**A); E.elip(gh,mh,hh,(0,.12,.120),(.082,.115,.075),.012,op=1,**A); E.elip(gh,mh,hh,(0,.325,-.03),(.042,.042,.042),.01,**A)
    melena(E,S,hh,he,cu,pelo,cpelo,ca,A,n) if pelo in('melena','coleta','nina') else None; gorro(E,S,hh,ro,cpelo,A,n) if ro.get('gorro') else None; cascos(E,S,hh,ro,A) if ro.get('cascos') else None
    if ca.get('barba'):
        mb_=S(n+'barba',luz=mezcla(cpelo,'#4a4048',.35),medio=mezcla(cpelo,'#2a2228',.3),sombra=cpelo,hondo='#070506',plumas=.8,tex=.2,texf=40,rim=.4,clase=905); gb=E.grupo(); lb_=ca['barba']; E.caja(gb,mb_,hh,(0,-.012-.05*(lb_>1.5),.022),(.087,.052+.05*(lb_>1.5),.088),.03,**A); E.elip(gb,mb_,hh,(0,.05,.12),(.050,.026,.08),.006,op=1,**A); E.corte(gb,mb_,hh,(0,.05,.05),RX(-26),**A)
    if cinta:
        mc=S('cinta'+cinta,luz=cinta,medio=mezcla(cinta,'#3a0608',.32),sombra=mezcla(cinta,'#22030a',.66),hondo='#25060a',brillo=mezcla(cinta,'#ffd0b0',.45),plumas=.6,tex=.10,texf=26,clase=906); gi=E.grupo(); E.caja(gi,mc,hh,(0,.193,-.006),(.0965,.0165,.1075),.052,**A) if False else None
        gi=E.grupo(); E.caja(gi,mc,hh,(0,.193,-.006),(.0955+.006*g,.120,.1055),.052,**A); E.corte(gi,mc,hh,(0,.210,0),RX(-4),**A); E.corte(gi,mc,hh,(0,.174,0),RX(176),**A)
    if F['cabezon']!=1: agranda(E,iH,kH,(he@np.r_[0,-.02,0,1])[:3],F['cabezon'])
    # brazos
    W={}
    for s,L in((1,'I'),(-1,'D')):
        ho,hz_=q['hom'+L]; sh=pec@T(s*(an-.020),.128+.02*g*0+ho*.05,-.010+hz_*.05); ps=sh[:3,3]; fl=q['flex'][0 if s>0 else 1]; l1,l2=.270,.250; mb1=q['mano'+L]
        if mb1 is not None:
            MU=(lambda z:(O@np.r_[np.asarray(z,float),1])[:3]) if not q.get('mundo') else (lambda z:np.asarray(z,float)); tg=MU(mb1); po=q['codo'+L]; po=ps+(pec[:3,:3]@v3(s*.5,-.6,-.35)) if po is None else MU(po); cod,mu=ik(ps,tg,l1,l2,po)
        else: ab_,ad,tw,cx=q['br'+L]; R=pec[:3,:3]@(RZ(s*ab_)@RX(-ad)@RY(s*tw))[:3,:3]; cod=ps+R@v3(0,-l1,0); mu=cod+R@(RX(-cx))[:3,:3]@v3(0,-l2,0)
        W['codo'+L],W['muneca'+L],W['hombro'+L]=cod,mu,ps; fr=(mu-cod)/max(1e-9,np.linalg.norm(mu-cod)); ua=(cod-ps)/max(1e-9,np.linalg.norm(cod-ps)); bend=fr-ua*(fr@ua)
        fw=bend if np.linalg.norm(bend)>.12 else pec[:3,:3]@v3(0,.0,1)+bend; M1,_=eje(cod,ps,fw); hb=h(M1) # y hacia el hombro, z hacia el bíceps
        bi=m*(1+.42*fl)+.10*fl; mm=(12 if s>0 else 14); base=60*(s<0)
        el(hb,(0,l1-.012,0),((.049+.046*m+.014*g)*af,(.066+.038*m+.010*g)*af,(.050+.040*m+.014*g)*af),.024,mus=101+base,de=.12+.50*d)
        co(hb,(0,0,0),(0,l1,0),(.036+.010*m+.018*g)*af,(.042+.016*m+.022*g)*af,.03); el(hb,(0,.128+.012*fl,.016+.021*bi),(.026+.030*bi+.012*g,.076-.008*fl,.022+.036*bi+.008*g),.014+.02*(1-d),mus=102+base,de=.15+.85*d); el(hb,(-s*.004,.150,-.018-.019*m),(.030+.032*m+.014*g,.094,.022+.030*m+.012*g),.018+.02*(1-d),mus=103+base,de=.15+.85*d)
        M2,_=eje(cod,mu,-ua if np.linalg.norm(bend)>.12 else pec[:3,:3]@v3(0,0,1)); hf=h(M2); co(hf,(0,0,0),(0,l2,0),(.036+.015*m+.012*g)*af,(.0235+.006*m+.006*g)*af,.028); el(hf,(s*.010,.060,.008),(.026+.026*m+.006*g,.080,.028+.023*m+.006*g),.018,mus=104+base,de=.6*d); el(hf,(-s*.010,.078,-.006),(.024+.018*m,.088,.024+.018*m),.018,mus=105+base,de=.6*d)
        # mano
        gi_=q['gi'+L]; Rm=M2[:3,:3].copy()
        if gi_ is not None: Rm=O[:3,:3]@np.asarray(gi_,float)[:3,:3] if np.ndim(gi_)==2 else Rm@(RY(s*gi_[0])@RX(gi_[1])@RZ(s*(gi_[2] if len(gi_)>2 else 0)))[:3,:3]
        Mm=np.eye(4); Mm[:3,:3]=Rm; Mm[:3,3]=mu; hm=h(Mm); W['mano'+L]=Mm; gm=E.grupo(); mano(E,gm,mpc,hm,s,q['pun'+L],(1.12+.10*m)*(1-.17*fe),A)
        if ro.get('muneq'): mw=S('muneq'+ro['muneq'],luz=ro['muneq'],medio=mezcla(ro['muneq'],'#403020',.3),sombra=mezcla(ro['muneq'],'#1a1010',.6),hondo='#1a1010',clase=907); E.cil(E.grupo(),mw,hf,(0,l2-.030,0),.034+.007*m+.006*g,.020,.006,**A)
        W['hb'+L],W['hf'+L]=hb,hf
        if ro.get('manga'): # manga corta
            lg=ro.get('manga'+L,ro['manga']); W.setdefault('mangas',[]).append((hb,l1,s,lg)) if lg else None
    # piernas
    gl=E.grupo()
    for s,L in((1,'I'),(-1,'D')):
        hj=(pel@np.r_[s*(.078+.010*m+.022*g+.004*fe),-.045,0,1])[:3]; ft=O@np.r_[q['pie'+L],1]; fr=ft[:3]; gy,gx=q['pi'+L]; Mf=O@T(*q['pie'+L])@RY(gy)@RX(gx); po=q['rod'+L]; po=hj+pel[:3,:3]@v3(s*.25,-.2,1.) if po is None else (O@np.r_[po,1])[:3]; ro_k,an_=ik(hj,fr,.445,.440,po); W['rod'+L]=ro_k
        th=(ro_k-hj); bk=pel[:3,:3]@v3(0,0,1); M3,l3=eje(ro_k,hj,bk); ht=h(M3); pl_=lambda *a,**o:E.elip(gl,mp,*a,**{**KW,**o}); pc=lambda *a,**o:E.cono(gl,mp,*a,**{**KW,**o}); bs=30*(s<0)
        pc(ht,(0,0,0),(0,l3,0),(.044+.009*m+.014*g)*(1-.06*fe),.076+.022*m+.034*g+.006*fe,.03); pl_(ht,(s*.030,.215,.022),(.036+.030*m+.012*g,.150,.040+.022*m),.02,mus=201+bs,de=.8*d); pl_(ht,(-s*.026,.110,.026),(.030+.020*m,.080,.030+.018*m),.018,mus=202+bs,de=.8*d); pl_(ht,(0,.23,.036+.012*m),(.032+.014*m,.140,.030+.018*m),.02,mus=203+bs,de=.8*d); pl_(ht,(0,.20,-.030),(.040+.020*m+.01*g,.150,.036+.022*m),.02,mus=204+bs,de=.6*d); pl_(ht,(0,-.004,.030),(.026,.032,.020),.015)
        M4,l4=eje(ro_k,an_,M3[:3,2]); hs_=h(M4); pc(hs_,(0,0,0),(0,l4,0),.040+.006*m+.010*g,.025+.003*m+.005*g,.028); pl_(hs_,(s*.014,.110,-.024),(.030+.022*m+.006*g,.092,.030+.022*m+.006*g),.018,mus=205+bs,de=.7*d); pl_(hs_,(-s*.014,.122,-.022),(.028+.020*m+.006*g,.098,.030+.020*m+.006*g),.018,mus=206+bs,de=.7*d)
        W['ht'+L],W['hs'+L],W['l3']=ht,hs_,l3; zapa(E,S,h(Mf),s,ro,A)
        if ro['cal']: mk=S('cal'+ro['cal'],luz=ro['cal'],medio=mezcla(ro['cal'],'#7a5a40',.25),sombra=mezcla(ro['cal'],'#2a1a18',.55),hondo='#2a1a18',plumas=.5,tex=.05,rim=.5,clase=908); E.tubo(E.grupo(),mk,hs_,(0,l4-.135,0),(0,l4+.02,0),.037+.004*m+.008*g,.033+.003*m+.004*g,.006,**A)
        if ro['inf']: # pantalón corto
            mt=tela(S,ro['inf'],'p'); gt=W.setdefault('gt',E.grupo()); lg=ro.get('largo',.62); E.tubo(gt,mt,ht,(0,l3-.02,0),(0,l3*(1-lg),.004),.074+.028*m+.034*g,.104+.034*m+.030*g,.010,.045,mus=401 if s>0 else 402,de=.75,**A); E.elip(gt,mt,ht,(0,l3-.01,0),(.086+.028*m+.036*g,)*3,.045,mus=401 if s>0 else 402,de=.75,**A)
    W['gl']=gl; W['g1']=g1; prendas(E,S,ro,W,hp,hl,hc,g,m,d,fe,ci,A)
    if ro['inf']: E.tubo(W['gt'],tela(S,ro['inf'],'p'),hp,(0,-.085,-.004),(0,.085,-.006),(.158+.020*m)*ci+.062*g,(.128+.020*m)*ci+.082*g,.02,.05,ez=.86,**A); E.corte(W['gt'],tela(S,ro['inf'],'p'),hp,(0,.060-.055*g,.0),RX(-7*g),**A); E.elip(W['gt'],tela(S,ro['inf'],'p'),hp,(0,-.36,.0),(.030,.205,.30),.022,op=1,**A)
    W['gp']=g1; W['d']=d; ropa_sup(E,S,ro,hp,hl,hc,W,g,m,an,A,resp); W.update(hp=hp,hl=hl,hc=hc,hh=hh,hk=hk,gpiel=g1,gc=gc,pec=pec,cab=he); return W
def mezcla(a,b,t): a,b=hexa(a),hexa(b); return '#%02x%02x%02x'%tuple(round(a[i]+(b[i]-a[i])*t) for i in(2,1,0))
def tela(S,c,tag='t'): return S('tela'+tag+c,luz=c,medio=mezcla(c,'#1c1420',.28),sombra=mezcla(c,'#120c14',.58),hondo=mezcla(c,'#0a0608',.8),brillo=mezcla(c,'#ffe6c8',.30),plumas=.7,tex=.13,texf=11,bri=.22,brt=.972,rim=.7,clase=910 if tag=='t' else 911)
def mano(E,g,m,h,s,tipo,z,A): # y: hacia los dedos; z: dorso→palma según giro; dedos cerrados hacia z
    if tipo=='puno' or tipo=='agarra':
        E.caja(g,m,h,(0,.040*z,0),(.036*z,.036*z,.021*z),.016,.012,**A)
        for i in range(4): x=(i-1.5)*.0185*z; E.cono(g,m,h,(x,.072*z,.004*z),(x,.058*z,.036*z),.0112*z,.0108*z,.004,mus=300+i,de=.9,**A); E.cono(g,m,h,(x,.056*z,.036*z),(x,.034*z,.030*z),.0104*z,.0092*z,.004,mus=300+i,de=.9,**A)
        E.cono(g,m,h,(-s*.034*z,.030*z,.010*z),(-s*.012*z,.052*z,.048*z),.0120*z,.0100*z,.006,mus=310,de=.9,**A)
    elif tipo=='abierta':
        E.caja(g,m,h,(0,.040*z,0),(.036*z,.036*z,.015*z),.012,.012,**A)
        for i in range(4): x=(i-1.5)*.0185*z; b=(i-1.5)*.006*z; E.cono(g,m,h,(x,.072*z,0),(x+b*2,.112*z+.008*(i in(1,2)),.006*z),.0104*z,.0088*z,.004,mus=300+i,de=.9,**A); E.cono(g,m,h,(x+b*2,.112*z+.008*(i in(1,2)),.006*z),(x+b*3,.140*z+.010*(i in(1,2)),.014*z),.0088*z,.0076*z,.004,mus=300+i,de=.9,**A)
        E.cono(g,m,h,(-s*.030*z,.026*z,.006*z),(-s*.062*z,.062*z,.016*z),.0125*z,.0095*z,.008,mus=310,de=.9,**A)
    elif tipo=='senala':
        E.caja(g,m,h,(0,.040*z,0),(.036*z,.036*z,.021*z),.016,.012,**A); i0=0 if s>0 else 3
        for i in range(4):
            x=(i-1.5)*.0185*z
            if i==(3 if s<0 else 0): E.cono(g,m,h,(x,.072*z,.004*z),(x,.140*z,.006*z),.0112*z,.0088*z,.004,mus=300+i,de=.9,**A)
            else: E.cono(g,m,h,(x,.072*z,.004*z),(x,.058*z,.036*z),.0112*z,.0108*z,.004,mus=300+i,de=.9,**A); E.cono(g,m,h,(x,.056*z,.036*z),(x,.034*z,.030*z),.0104*z,.0092*z,.004,mus=300+i,de=.9,**A)
        E.cono(g,m,h,(-s*.034*z,.030*z,.010*z),(-s*.012*z,.052*z,.044*z),.0120*z,.0100*z,.006,mus=310,de=.9,**A)
def zapa(E,S,h,s,ro,A): # zapatilla grande de dibujo; origen en el tobillo, z hacia la punta
    c=ro['zap']; mz=S('zap'+c,luz=c,medio=mezcla(c,'#6b4a3a',.25),sombra=mezcla(c,'#1d1218',.6),hondo='#1d1218',brillo=mezcla(c,'#ffffff',.5),plumas=.6,tex=.07,bri=.5,brt=.95,rim=.7,clase=912); ms=S('suela'+ro['suela'],luz=ro['suela'],medio=mezcla(ro['suela'],'#7a5a40',.2),sombra=mezcla(ro['suela'],'#2a1a18',.55),hondo='#2a1a18',plumas=.2,tex=.04,rim=.5,clase=913); acc=ro.get('acento','#c62f2a'); ma=S('zac'+acc,luz=acc,medio=mezcla(acc,'#2a0808',.3),sombra=mezcla(acc,'#140406',.6),hondo='#140406',plumas=.3,tex=.05,clase=914)
    g=E.grupo(); E.elip(g,mz,h,(0,-.012,-.012),(.046,.062,.056),.03,**A); E.elip(g,mz,h,(0,-.030,.065),(.050,.040,.085),.03,**A); E.elip(g,mz,h,(0,-.034,.130),(.050,.036,.058),.03,**A); E.corte(g,mz,h,(0,-.052,0),RX(180),**A); E.caja(g,ma,h,(0,-.030,-.075),(.08,.05,.030),.004,op=3,**A); E.elip(g,ma,h,(0,-.050,.185),(.08,.030,.050),0,op=3,**A)
    gs=E.grupo(); E.cil(gs,ms,h,(0,-.060,-.026),.048,.0155,.008,.02,ez=1.1,**A); E.cil(gs,ms,h,(0,-.060,.118),.054,.0155,.008,.02,ez=1.32,**A); E.caja(gs,ms,h,(0,-.060,.045),(.043,.0155,.075),.008,.02,**A)
def ropa_sup(E,S,ro,hp,hl,hc,W,g,m,an,A,resp):
    t=ro['sup']
    if not t: return
    mt=tela(S,ro['csup']); G=E.grupo(); e=.012 if t!='ajustada' else .006; el=lambda *a,**o:E.elip(G,mt,*a,**{**A,**o}); fl=ro.get('flojo',0.); tr=(hp,hl,hc); dm=ro.get('marca',.45)
    for p in [p for p in E.P if p[1]==W['gp'] and p[5] in tr and p[0] in(0,1)]:
        q=list(p); r=list(q[11] if False else q[12]); x=e+fl*.02*(q[5]!=hc)
        if q[0]==0: r[0]+=x; r[1]+=x; r[2]+=x
        else: r[1]+=x; r[2]+=x
        q[1]=G; q[2]=mt; q[8]=max(q[8],.034 if t!='ajustada' else .02); q[9]=q[9]*dm; q[12]=r; q[14]=q[14]+x; E.P.append(tuple(q))
    if g<.6 and t!='top': el(hp,(0,.055,0),((.143+.014*m)*(1-.10*min(1,m)*W['d']*(1-g))+.068*g+.010*fl,.125,.117+.010*m+.062*g+.008*fl),.05)
    if t in('camiseta','ajustada'):
        for hb,l1,s,lg in W.get('mangas',[]): E.elip(G,mt,hb,(0,l1-.012,0),(.049+.046*m+.014*g+e,.066+.038*m+.010*g+e,.050+.040*m+.014*g+e),.04,**A); E.tubo(G,mt,hb,(0,l1-.02,0),(0,l1*(1-lg),0),.046+.044*m+.020*g+e,.054+.044*m+.028*g+e+.01*fl,.006,.045,**A)
        if t in('camiseta','ajustada') and not ro.get('capucha'): [el(hc,(x_,.168,-.070-.022*m-.046*g),(.060,.074,.040),.035) for x_ in(-.034,.034)] if g>.3 else el(hc,(0,.145,-.082-.022*m-.05*g),(.050,.052,.034),.035)
        el(hc,(0,.265,.036),(.074+.02*m+.012*g,.075,.069+.02*g),.008,op=1) # escote: abierto por delante, cerrado en la nuca
    elif t=='sujeta': # top deportivo de tirantes
        for s in(1,-1): el(hc,(s*(an+.034),.150,.0),(.078,.150,.30),.006,op=1)
        el(hc,(0,.205,.110),(.074,.120,.115),.008,op=1); el(hc,(0,.215,-.115),(.080,.150,.095),.008,op=1)
    elif t=='stringer': # tirantes finos: espalda, hombros y costados al aire
        for s in(1,-1): el(hc,(s*(an+.040),.105,.0),(.142+.036*m,.250,.34),.008,op=1)
        el(hc,(0,.250,.105),(.082+.018*m,.200+.03*m,.13),.008,op=1); el(hc,(0,.215,-.125),(.092+.020*m,.235,.115),.008,op=1)
    elif t=='tirantes':
        for s in(1,-1): el(hc,(s*(an+.028),.135,.0),(.100+.030*m,.215,.30),.01,op=1)
        el(hc,(0,.262,.100),(.080+.016*m,.165+.03*m,.125),.01,op=1); el(hc,(0,.275,-.09),(.080,.120,.10),.01,op=1)
    if ro.get('logo') is not None: lx,ly,lt=ro.get('logop',(.0,.045,.055)); E.calco(G,hc,(lx,ly,.16+.05*g),(lt,lt,.14),E.textura(('logo',ro.get('logon','a')),ro['logo']),cara=.25)
    hem=ro.get('bajo',0.); W['gr']=G; E.corte(G,mt,hl,(0,(-.150 if g<.6 else -.105)+hem+.02*g,0),RX(180-5*g),**A)
_b={}
def boca(t,pp): # dibujo de la boca: 1260x930, transparente alrededor
    k=(t,pp['luz'])
    if k in _b: return _b[k]
    W,H=1260,930; sf=skia.Surface(W,H); c=sf.getCanvas(); c.clear(0); X=lambda x:W/2+x*W/2; Y=lambda y:H/2-y*H/2; C_=lambda s,a=255:skia.Color(*hexa(s)[::-1],a); pa=lambda col,w=0,a=255:skia.Paint(Color=C_(col,a),AntiAlias=True,Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); tin='#140b0c'
    def curva(pts,cierra=False):
        p=skia.Path(); P=[(X(x),Y(y)) for x,y in pts]; n=len(P); p.moveTo(*P[0])
        for i in range(n if cierra else n-1):
            a,b,c1,d=P[(i-1)%n] if cierra or i>0 else P[0],P[i],P[(i+1)%n],P[(i+2)%n] if cierra or i<n-2 else P[-1]; p.cubicTo(b[0]+(c1[0]-a[0])/6,b[1]+(c1[1]-a[1])/6,c1[0]-(d[0]-b[0])/6,c1[1]-(d[1]-b[1])/6,*c1)
        if cierra: p.close()
        return p
    def trazo(pts,g0,g1,n=60,col=tin): # línea de tinta con grosor variable
        p=skia.Path(); q=curva(pts); me=skia.PathMeasure(q,False); L=me.getLength(); A,B=[],[]
        for i in range(n+1):
            u=i/n; po,ta=me.getPosTan(L*u); w=(g0+(g1-g0)*math.sin(math.pi*u)**.7)/2; A.append((po.x()-ta.y()*w,po.y()+ta.x()*w)); B.append((po.x()+ta.y()*w,po.y()-ta.x()*w))
        p.addPoly([skia.Point(*z) for z in A+B[::-1]],True); c.drawPath(p,pa(col))
    def dientes(arr,aba,filas=1,nd=8,enc=True): # arr/aba: curvas superior e inferior de la boca
        f=curva(arr+aba[::-1],False); f.close(); c.save(); c.clipPath(f,doAntiAlias=True); c.drawPath(f,pa('#3a0d10')); xs=[p[0] for p in arr]; x0,x1=min(xs),max(xs); ya=lambda x:np.interp(x,[p[0] for p in arr],[p[1] for p in arr]); yb=lambda x:np.interp(x,[p[0] for p in aba],[p[1] for p in aba])
        for fi in range(filas):
            for i in range(nd):
                u0,u1=i/nd,(i+1)/nd; cu=lambda u:x0+(x1-x0)*(.5-.5*math.cos(math.pi*(.12+.76*u)))/1 if False else x0+(x1-x0)*u; a,b=cu(u0),cu(u1); am=(a+b)/2; t0,t1=ya(am),yb(am); h=(t0-t1)/filas; yy0=t0-h*fi; yy1=yy0-h; r=skia.Rect.MakeLTRB(X(a)+2,Y(yy0)-18,X(b)-2,Y(yy1)+(18 if filas==1 else -1)); luz=1-abs(am)*.42; cc=mezcla('#b39a7c','#fff6e2',luz); c.drawRoundRect(r,13,13,pa(cc)); c.drawRect(skia.Rect.MakeLTRB(X(a)+2,Y(yy0)-18,X(b)-2,Y(yy0-h*.20)),pa('#b98f72',0,95)); c.drawRoundRect(r,13,13,pa(tin,5))
        c.restore(); c.drawPath(f,pa(tin,11)); return f
    lab=mezcla(pp['medio'],'#a02a28',.45); som=pp['sombra']
    if t=='sonrisa': arr=[(-.78,.34),(-.5,.20),(0,.12),(.5,.20),(.78,.34)]; aba=[(-.78,.34),(-.62,-.10),(-.34,-.42),(0,-.52),(.34,-.42),(.62,-.10),(.78,.34)]; dientes(arr,aba,2,9); [trazo([(s*.80,.50),(s*.93,.26),(s*.86,-.06)],4,15) for s in(1,-1)]; [trazo([(s*.93,.10),(s*.99,-.14)],3,8) for s in(1,-1)]; trazo([(-.26,-.68),(0,-.74),(.26,-.68)],3,11)
    elif t=='sonrisita': trazo([(-.52,.10),(-.25,-.06),(.12,-.08),(.55,.16)],8,20); trazo([(.60,.30),(.70,.14),(.62,-.02)],4,13); trazo([(-.12,-.30),(.10,-.31)],3,9)
    elif t=='seria': trazo([(-.46,-.03),(-.2,.02),(.2,.02),(.46,-.03)],8,19); trazo([(-.17,-.27),(.17,-.27)],3,11); [trazo([(s*.60,.22),(s*.66,.02),(s*.60,-.14)],3,9) for s in(1,-1)]
    elif t=='triste': trazo([(-.44,-.20),(-.2,.02),(.2,.02),(.44,-.20)],8,20); trazo([(-.16,-.34),(0,-.30),(.16,-.34)],3,12); [trazo([(s*.62,.26),(s*.66,0),(s*.54,-.28)],3,11) for s in(1,-1)]
    elif t=='aprieta': arr=[(-.66,.24),(-.3,.30),(.3,.30),(.66,.24)]; aba=[(-.66,.24),(-.60,-.28),(-.28,-.36),(.28,-.36),(.60,-.28),(.66,.24)]; dientes(arr,aba,2,8); [trazo([(s*.74,.44),(s*.86,.10),(s*.76,-.32)],4,16) for s in(1,-1)]; [trazo([(s*.90,.30),(s*.97,.02),(s*.90,-.22)],3,9) for s in(1,-1)]; trazo([(-.2,-.56),(.2,-.56)],3,12)
    elif t=='abierta' or t=='grita':
        k_=1. if t=='grita' else .62; f=curva([(-.36,.18*k_),(0,.34*k_),(.36,.18*k_),(.44,-.28*k_),(.26,-.80*k_),(0,-.92*k_),(-.26,-.80*k_),(-.44,-.28*k_)],True); c.drawPath(f,pa('#2a080b')); c.save(); c.clipPath(f,doAntiAlias=True); c.drawOval(skia.Rect.MakeLTRB(X(-.30),Y(-.48*k_),X(.30),Y(-1.2*k_)),pa('#b23a34')); [c.drawRoundRect(skia.Rect.MakeLTRB(X(-.36+i*.12)+2,Y(.5),X(-.24+i*.12)-2,Y(.05*k_)),10,10,pa('#f7ecd2')) for i in range(6)]; [c.drawRoundRect(skia.Rect.MakeLTRB(X(-.36+i*.12)+2,Y(.5),X(-.24+i*.12)-2,Y(.05*k_)),10,10,pa(tin,5)) for i in range(6)]; c.restore(); c.drawPath(f,pa(tin,15)); [trazo([(s*.62,.36),(s*.72,.02),(s*.62,-.34)],4,13) for s in(1,-1)]
    elif t=='mastica' or t=='llena': trazo([(-.24,-.06),(0,.03),(.24,-.06)],8,20); [trazo([(s*.46,.26),(s*.62,.02),(s*.50,-.26)],4,14) for s in(1,-1)]; trazo([(-.12,-.28),(.12,-.28)],3,11)
    elif t=='o': f=curva([(-.17,.0),(0,.20),(.17,0),(.13,-.28),(0,-.36),(-.13,-.28)],True); c.drawPath(f,pa('#2a080b')); c.drawPath(f,pa(tin,14))
    im=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType) if hasattr(sf.makeImageSnapshot(),'toarray') else np.array(sf); im=np.ascontiguousarray(im); al=im[...,3:].astype(np.float32)/255; rgb=im[...,:3].astype(np.float32); out=np.dstack([rgb[...,::-1],im[...,3]]).clip(0,255).astype(np.uint8); _b[k]=out; return out

def agranda(E,i0,k0,o,z): # escala alrededor de un punto lo dibujado desde i0
    o=np.asarray(o,float); SI={0:(0,1,2),1:(0,1,2),2:(0,1,2,3),3:(0,1,2),4:(0,1),5:(),6:(0,1,2,4)}
    for i in range(i0,len(E.P)):
        q=list(E.P[i]); p=list(q[12]); 
        for j in SI[q[0]]: p[j]*=z
        q[8]*=z; q[11]=o+(np.asarray(q[11])-o)*z; q[12]=p; q[13]=o+(np.asarray(q[13])-o)*z; q[14]=q[14]*z if q[0]!=5 else q[14]; E.P[i]=tuple(q)
    for i in range(k0,len(E.K)):
        q=list(E.K[i]); a=list(q[2]); a[:3]=[x*z for x in a[:3]]; q[1]=o+(np.asarray(q[1])-o)*z; q[2]=tuple(a); E.K[i]=tuple(q)
def nino(E,z,o,f): # dibuja con f() y lo encoge entero hacia el punto del suelo o; devuelve las posiciones ya encogidas
    i0,k0=len(E.P),len(E.K); w=f(); agranda(E,i0,k0,o,z); o=np.asarray(o,float); r={}
    for k,v in w.items():
        if isinstance(v,np.ndarray) and v.shape==(4,4): v=v.copy(); v[:3,3]=o+(v[:3,3]-o)*z; v[:3,:3]*=z
        elif isinstance(v,np.ndarray) and v.shape==(3,): v=o+(v-o)*z
        r[k]=v
    return r
def _pelom(S,n,c): # material de pelo claro u oscuro
    r,g_,b=hexa(c)[::-1]; cl_=(r*.3+g_*.59+b*.11)>95
    if cl_: return S(n+'melena'+c,luz=mezcla(c,'#ffe9b4',.45),medio=c,sombra=mezcla(c,'#4a2410',.52),hondo=mezcla(c,'#1c0c06',.82),brillo='#fff4cf',t1=.34,t2=.0,plumas=.75,tex=.20,texf=26,aniso=.12,bri=.6,brt=.95,rim=.5,clase=903)
    return S(n+'melena'+c,luz=mezcla(c,'#6b6078',.34),medio=mezcla(c,'#3a3140',.25),sombra=mezcla(c,'#0a0608',.45),hondo='#080506',brillo=mezcla(c,'#c9b8d0',.6),t1=.42,t2=.05,plumas=.75,tex=.18,texf=26,aniso=.12,bri=.7,brt=.95,rim=.4,clase=903)
def melena(E,S,hh,he,cu,pelo,cpelo,ca,A,n): # pelo largo suelto, coleta o niña
    m=_pelom(S,n,cpelo); g=E.grupo(); vx,vz=ca.get('aire',(0.,0.)); al=ca.get('largo',1.)
    E.elip(g,m,hh,(0,.214 if pelo=='melena' else .206,-.024),(.090 if pelo=='melena' else .101,.086 if pelo=='melena' else .092,.104),.03 if pelo=='melena' else .02,**A); E.elip(g,m,hh,(-.040,.262,.030),(.058,.030,.062),.02,RZ(12),mus=60,de=.7,**A); E.elip(g,m,hh,(.036,.266,.026),(.056,.028,.062),.02,RZ(-10),mus=61,de=.7,**A); E.elip(g,m,hh,(.004,.080,.128),(.076,.126,.072),.010,op=1,**A)
    inv=np.linalg.inv(he); fijo=lambda p,w:(lambda a,b:a*(1-w)+b*w)((he@np.r_[p,1])[:3],(cu@T(0,.150,.004)@np.r_[p,1])[:3])
    def mechon(P,R_,k,mu,de=.8,m0=0): # cadena de conos; las puntas siguen al cuerpo, no a la cabeza
        Q_=[]; 
        for j,p in enumerate(P): w=max(0,min(.85,(.10-p[1])/.30)); c=max(0,(.16-p[1]))/.36; Q_.append((inv@np.r_[fijo(np.asarray(p,float)+v3(vx*c*c,abs(vx)*.25*c*c,vz*c*c),w),1])[:3])
        [E.cono(g,m,hh,Q_[j],Q_[j+1],R_[j],R_[j+1],k,mus=mu if j<2 or not m0 else m0,de=de if j<2 or not m0 else 0.,**A) for j in range(len(P)-1)]
    if pelo=='melena': # ondas anchas que se juntan en una sola masa
        E.elip(g,m,hh,(0,.075,-.070),(.100,.170,.050),.04,**A); E.elip(g,m,hh,(0,.205,-.062),(.094,.086,.078),.03,**A)
        for s in(1,-1):
            for j,(x,z,fi,l_) in enumerate(((.082,.050,0.,1.),(.094,.004,1.1,1.08),(.080,-.048,2.4,1.02))):
                on=lambda y,a_=.018:a_*math.sin(y*23+fi+(s<0)*.9); P=[v3(s*(x-.018),.244,z*.55),v3(s*(x+.004),.170,z*.95),v3(s*(x+.016)+on(.08),.080,z+.004),v3(s*(x+.030)+on(-.01),-.010*l_,z+.010),v3(s*(x+.030)+on(-.09),-.090*l_*al,z+.022),v3(s*(x+.016)+on(-.17),-.165*l_*al,z+.034),v3(s*(x-.006)+on(-.25,.026),-.240*l_*al,z+.040)]; mechon(P,(.022,.032,.036,.040,.038,.030,.005),.030,62+j+8*(s>0))
        for j,x in enumerate((-.045,.0,.045)): mechon([v3(x,.200,-.090),v3(x*1.2,.10,-.104),v3(x*1.35+.012,-.02*al,-.100),v3(x*1.3-.012,-.13*al,-.104),v3(x*1.0+.014,-.235*al,-.100)],(.026,.038,.040,.034,.006),.030,80+j)
        for s,x0,x1 in((-1,.012,-.080),(1,.026,.084)): mechon([v3(x0,.276,.058),v3(x0+(x1-x0)*.40,.246,.096),v3(x1*.90,.196,.102),v3(x1*1.10,.138,.086),v3(x1*1.26,.060,.074),v3(x1*1.36,-.020,.066),v3(x1*1.30,-.105,.064)],(.018,.029,.028,.024,.020,.015,.003),.024,90+s,.6,62+8*(s>0))
    else:
        gm=E.grupo(); mc=S('goma',luz='#1d2026',medio='#14161b',sombra='#0b0c0f',hondo='#070809',plumas=.3,tex=.05,rim=.5,clase=909); y0=.262 if pelo=='coleta' else .20; E.toro(gm,mc,hh,(0,y0,-.118),.022,.008,180,0,RX(-35),**A)
        if pelo=='coleta':
            for j,(a,b) in enumerate(((0,0),(.016,.6),(-.016,1.4))): mechon([v3(a,y0,-.112),v3(a*1.5,y0+.020,-.158),v3(a*1.8+.006*math.sin(b),y0-.060,-.196),v3(a*1.6,y0-.170*al,-.190),v3(a*.9+.010*math.sin(b*2),y0-.290*al,-.176)],(.016,.028,.030,.024,.004),.014,62+j)
        else:
            for s in(1,-1): mechon([v3(s*.088,.150,-.03),v3(s*.128,.120,-.02),v3(s*.140,.030,-.005),v3(s*.128,-.060,.0)],(.014,.026,.026,.005),.012,62+s)
        for s,x0,x1 in((-1,.006,-.078),(1,.018,.080)): mechon([v3(x0,.282,.050),v3(x0+(x1-x0)*.45,.258,.088),v3(x1,.214,.084),v3(x1*1.12,.172,.050)],(.010,.016,.015,.005),.026,90+s)
def boca_f(t,pp): # boca de chica: labios con color y trazo más fino
    k=('f',t,pp['luz'])
    if k in _b: return _b[k]
    W,H=1260,930; sf=skia.Surface(W,H); c=sf.getCanvas(); c.clear(0); X=lambda x:W/2+x*W/2; Y=lambda y:H/2-y*H/2; C_=lambda s,a=255:skia.Color(*hexa(s)[::-1],a); pa=lambda col,w=0,a=255:skia.Paint(Color=C_(col,a),AntiAlias=True,Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); tin='#140b0c'; lab='#c2504b'; lab2='#dd7a70'
    def cur(P,cierra=True):
        P=[(X(x),Y(y)) for x,y in P]; n=len(P); p=skia.Path(); p.moveTo(*P[0])
        for i in range(n if cierra else n-1):
            a,b,c1,d=(P[(i-1)%n],P[i],P[(i+1)%n],P[(i+2)%n]) if cierra else (P[max(0,i-1)],P[i],P[i+1],P[min(n-1,i+2)]); p.cubicTo(b[0]+(c1[0]-a[0])/6,b[1]+(c1[1]-a[1])/6,c1[0]-(d[0]-b[0])/6,c1[1]-(d[1]-b[1])/6,*c1)
        if cierra: p.close()
        return p
    ce=lambda y,ab,dy=0,an=.36,gr=1.: ([(-an,y+dy),(-.15,y+.12*gr),(0,y+.075*gr),(.15,y+.12*gr),(an,y+dy)],[(.20,y-.12*gr-ab),(0,y-.17*gr-ab),(-.20,y-.12*gr-ab)])
    def labios(y,ab,dy,an=.36,gr=1.,dent=False):
        a,b=ce(y,ab,dy,an,gr); f=cur(a+b); c.drawPath(f,pa(lab)); c.save(); c.clipPath(f,doAntiAlias=True); c.drawOval(skia.Rect.MakeLTRB(X(-.17),Y(y-.05*gr-ab),X(.17),Y(y-.14*gr-ab)),pa(lab2,0,190)); c.restore()
        if ab>.03:
            i=cur([(-an+.04,y+dy*.9),(-.14,y+.035),(0,y+.015),(.14,y+.035),(an-.04,y+dy*.9),(.18,y-.04-ab),(0,y-.075-ab),(-.18,y-.04-ab)]); c.drawPath(i,pa('#3a0d10')); c.save(); c.clipPath(i,doAntiAlias=True)
            if dent: c.drawRect(skia.Rect.MakeLTRB(X(-an),Y(y+.10),X(an),Y(y-.01-ab*(.80 if dent==1 else .34))),pa('#fff6e6')); [c.drawLine(X(x),Y(y+.10),X(x),Y(y-.01-ab*.8),pa('#b59a86',3,130)) for x in(-.21,-.14,-.07,0,.07,.14,.21)]
            if dent!=1: c.drawOval(skia.Rect.MakeLTRB(X(-.16),Y(y-.10-ab*.55),X(.16),Y(y-.30-ab)),pa('#c8504a'))
            c.restore(); c.drawPath(i,pa(tin,7))
        else: c.drawPath(cur([(-an-.02,y+dy*1.1),(-.14,y+.004),(0,y-.018),(.14,y+.004),(an+.02,y+dy*1.1)],False),pa(tin,12))
        c.drawPath(f,pa(tin,6,170)); [c.drawPath(cur([(s*(an+.05),y+dy+.10),(s*(an+.095),y+dy),(s*(an+.05),y+dy-.10)],False),pa(tin,7,190)) for s in(1,-1)] if dy>.05 else None
    if t=='sonrisa': labios(.02,.20,.15,.46,.9,1)
    elif t=='sonrisita': labios(.0,0,.075,.38)
    elif t in('triste',): labios(-.02,0,-.075,.32)
    elif t in('o',): labios(.0,.16,-.03,.17,.95)
    elif t in('abierta','grita'): labios(.04,.34 if t=='abierta' else .52,.06,.34,.95,2)
    elif t in('aprieta',): labios(.0,.10,.04,.36,.9,1)
    else: labios(.0,0,.0,.32)
    im=np.ascontiguousarray(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)); out=np.dstack([im[...,2::-1],im[...,3]]).clip(0,255).astype(np.uint8); _b[k]=out; return out
def gorro(E,S,hh,ro,cpelo,A,n): # gorro de punto con vuelta, tapa el pelo de arriba
    c=ro['gorro']; m=S('gorro'+c,luz=mezcla(c,'#7d8794',.30),medio=mezcla(c,'#3a4048',.22),sombra=mezcla(c,'#050506',.45),hondo='#060607',brillo='#8d98a6',plumas=.75,tex=.24,texf=34,aniso=.10,rim=.8,clase=915); g=E.grupo(); E.caja(g,m,hh,(0,.236,-.014),(.1035,.094,.1150),.078,**A); E.elip(g,m,hh,(0,.262,-.020),(.094,.092,.104),.03,**A); E.corte(g,m,hh,(0,.196,0),RX(170),**A)
    g=E.grupo(); E.caja(g,m,hh,(0,.206,-.010),(.1075,.120,.1185),.060,**A); E.corte(g,m,hh,(0,.232,0),RX(-7),**A); E.corte(g,m,hh,(0,.178,0),RX(173),**A)
    if ro.get('logog') is not None: E.calco(g,hh,(-.012,.209,.105),(.030,.030,.05),E.textura(('logog',ro.get('logogn','g')),ro['logog']),cara=.2,rot=RX(-6))
def cascos(E,S,hh,ro,A): # auriculares grandes de diadema
    c=ro['cascos']; m=S('casco'+c,luz=mezcla(c,'#ffffff',.25),medio=c,sombra=mezcla(c,'#08090b',.55),hondo='#08090b',brillo='#ffffff',plumas=.3,tex=.05,bri=1.,brt=.93,rim=.9,clase=916); b=S('cascob',luz='#2c3036',medio='#1c1f24',sombra='#0e1013',hondo='#070809',brillo='#9aa6b4',plumas=.3,tex=.08,bri=.7,brt=.95,rim=.8,clase=917); g=E.grupo(); E.toro(g,b,hh,(0,.222,-.014),.121,.0085,100,.0,**A)
    for s in(1,-1): g=E.grupo(); E.cono(g,m,hh,(s*.121,.215,-.014),(s*.126,.150,-.014),.0055,.0055,0,**A); E.caja(E.grupo(),b,hh,(s*.108,.112,-.012),(.018,.052,.040),.016,rot=RZ(s*4),**A); E.caja(E.grupo(),m,hh,(s*.128,.112,-.012),(.014,.047,.036),.013,rot=RZ(s*4),**A)
def copia(E,G,m,p,x,dm=.45,k=.02): # misma forma que la piel, un poco más grande: ropa ceñida
    q=list(p); r=list(q[12]); 
    if q[0]==0: r[0]+=x; r[1]+=x; r[2]+=x
    elif q[0]==1: r[1]+=x; r[2]+=x
    else: return
    q[1]=G; q[2]=m; q[8]=max(q[8],k); q[9]=q[9]*dm; q[12]=r; q[14]=q[14]+x; E.P.append(tuple(q))
def prendas(E,S,ro,W,hp,hl,hc,g,m,d,fe,ci,A): # mallas, pantalón largo, mangas largas, sudadera, bata, falda
    if ro.get('mallas'):
        mt=tela(S,ro['mallas'],'m'); G=E.grupo(); base=[p for p in E.P if p[1]==W['gl'] or (p[1]==W['g1'] and p[5] in(hp,hl))]; [copia(E,G,mt,p,.0065) for p in base if p[0] in(0,1)]; E.corte(G,mt,hp,(0,ro.get('talle',.088),0),RX(-4),**A)
        for L in 'ID': E.corte(G,mt,W['hs'+L],(0,.340,0),RX(0),op=2,**A) if False else None
    if ro.get('pantalon'):
        mt=tela(S,ro['pantalon'],'q'); G=E.grupo(); base=[p for p in E.P if p[1]==W['gl'] or (p[1]==W['g1'] and p[5] in(hp,hl))]; [copia(E,G,mt,p,.012,.2) for p in base if p[0] in(0,1)]
        for s,L in((1,'I'),(-1,'D')):
            ht,hs_=W['ht'+L],W['hs'+L]; l3=W['l3']; E.tubo(G,mt,ht,(0,l3-.02,0),(0,-.01,0),.072+.026*m+.030*g,.100+.030*m+.030*g,.010,.045,mus=401 if s>0 else 402,de=.7,**A) if False else None
            E.cono(G,mt,ht,(0,-.01,.002),(0,l3-.01,0),.060+.012*m+.018*g,.092+.026*m+.034*g,.04,mus=401 if s>0 else 402,de=.7,**A); E.tubo(G,mt,hs_,(0,-.01,0),(0,.405,-.004),.062+.012*m+.014*g,.056+.008*m+.012*g,.008,.04,mus=403 if s>0 else 404,de=.6,**A)
        E.elip(G,mt,hp,(0,-.02,-.004),((.140+.016*m)*ci+.066*g+.016*fe,.115,.110+.012*m+.062*g+.008*fe),.045,**A); E.tubo(G,mt,hp,(0,-.03,-.004),(0,.075,-.006),(.146+.016*m)*ci+.064*g+.010*fe,(.128+.018*m)*ci+.080*g,.02,.05,ez=.86,**A); E.corte(G,mt,hp,(0,.060-.055*g,.0),RX(-7*g),**A) if not ro.get('sc') else None
        c=ro.get('cinto'); 
        if c: mc=S('cinto'+c,luz=c,medio=mezcla(c,'#1a1010',.3),sombra=mezcla(c,'#0a0606',.6),hondo='#0a0606',plumas=.3,tex=.08,bri=.5,brt=.95,rim=.6,clase=918); E.tubo(E.grupo(),mc,hp,(0,.036-.055*g,-.004),(0,.064-.055*g,-.005),(.137+.018*m)*ci+.076*g+.004,(.135+.018*m)*ci+.076*g+.004,.006,0,ez=.86,**A)
    if ro.get('falda'):
        mt=tela(S,ro['falda'],'f'); G=E.grupo(); E.tubo(G,mt,hp,(0,ro.get('faldal',-.36),0),(0,-.02,-.002),ro.get('faldav',.205)+.03,(.170+.012*m+.09*g)*ci,.012,.05,ez=.86,mus=405,de=.6,**A); E.tubo(G,mt,hp,(0,-.05,-.002),(0,.085,-.004),(.172+.012*m+.09*g)*ci,(.126+.012*m+.10*g)*ci,.012,.05,ez=.86,**A)
    if ro.get('larga'): # manga larga
        mt=tela(S,ro['larga'] if isinstance(ro['larga'],str) else ro['csup']); 
        for L in 'ID':
            G=E.grupo(); hb,hf=W['hb'+L],W['hf'+L]; e=.012+.008*ro.get('flojo',0.); a=1-.16*fe; E.cono(G,mt,hb,(0,-.004,0),(0,.262,0),(.040+.014*m+.018*g)*a+e,(.050+.030*m+.024*g)*a+e,.035,mus=411,de=.6,**A); E.elip(G,mt,hb,(0,.256,0),((.049+.046*m+.014*g)*a+e,(.066+.038*m)*a+e,(.050+.040*m+.014*g)*a+e),.04,**A); E.tubo(G,mt,hf,(0,-.01,0),(0,.226,0),(.040+.020*m+.012*g)*a+e,(.030+.008*m+.006*g)*a+e*1.1,.006,.035,mus=412,de=.6,**A)
    if ro.get('capucha'): mt=tela(S,ro['csup']); G=E.grupo(); E.toro(G,mt,hc,(0,.215,-.030),.078+.02*m+.01*g,.030,180,0,RX(76),ez=1.,**A); E.elip(G,mt,hc,(0,.165,-.118-.02*m),(.090+.02*m,.085,.040),.03,**A)
    if ro.get('bata'):
        mt=tela(S,ro['bata'],'b'); G=E.grupo(); E.tubo(G,mt,hp,(0,-.46,0),(0,.0,-.002),.245+.05*g,.200+.09*g+.02*m,.010,.05,ez=.84,mus=406,de=.6,**A); E.tubo(G,mt,hp,(0,-.03,-.002),(0,.16,-.004),.202+.09*g+.02*m,.140+.10*g+.02*m,.010,.05,ez=.84,**A)
    if ro.get('ribete'):
        c=ro['ribete']; mr=S('ribete'+c,luz=c,medio=mezcla(c,'#103040',.2),sombra=mezcla(c,'#081820',.5),hondo='#081820',plumas=.2,tex=.04,rim=.6,clase=919); E.toro(E.grupo(),mr,hc,(0,.206+.004*m,.022),.071+.018*m+.012*g,.0055,180,0,RX(90+15),ez=1.,**A)
