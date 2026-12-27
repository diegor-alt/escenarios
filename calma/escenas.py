import sys; sys.path.insert(0,'/home/user/calma'); import lib; from lib import *
import time
q,W,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ini(W,W*16//9,SP); rg=lib.rg
def corteza(c=(.10,.075,.055),v=.12): return mat('corteza',c,tuple(x*.4 for x in c),6,.9,viento=v,rel=.7,relesc=14)
def farola(p,h=5.,c=(1,.72,.32),e=900,col=(.03,.03,.03)):
    mm=mat('metal',col,rug=.5); pon(tubos([(np.array([[0,0,0],[0,0,h*.5],[0,0,h]]),np.array([.07,.05,.04]))],mm,10),p); g=mat('bomb',(1,1,1),emi=(c,60)); bola((p[0],p[1],p[2]+h+.14),.15,g); return luz('POINT',(p[0],p[1],p[2]+h+.14),e,c,r=.16)
if q=='sauce':
    f=lambda x,y:.5*ruido(x*.05,y*.05,1,3)+.03*ruido(x*1.2,y*1.2,2,3)
    suelo(f,mat('tierra',(.035,.05,.012),(.02,.03,.008),4),(-45,45),(-3,95),420,1.6)
    H=mat('h',(.10,.15,.03),(.17,.17,.05),.8,.7,.3,viento=.25,va=.4); G=[mata(H,3000,1.3,.10,.004) for _ in range(3)]; siembra(G,f,1700,(-22,22),(3,50),(.8,1.4),cam=(0,-1,.40),pot=.75); siembra(G,f,260,(-4,4),(0,9),(.9,1.3))
    a,b=arbol('sauce',corteza(),mat('hoja',(.16,.19,.035),(.24,.22,.05),1,.55,.45,viento=1,va=.45),1.9); z=float(f(np.array(1.),np.array(25.)))
    pon(a,(1.6,25,z),1.15,.5); pon(b,(1.6,25,z),1.15,.5); print('hojas',len(b.polygons)//2)
    luz('POINT',(-5.9,22.6,4.9),3000,(1,.80,.36),r=.25); luz('SUN',(0,0,10),.012,(.5,.65,1),(4,9,0),1); cielo((.02,.03,.06),.07); camara((0,-1,1.55),(0,25,4.4),42)

def agua(y0,y1,z=0.,rug=.05,col=(.004,.008,.011)):
    m=mat('agua',col,rug=rug,agua=1,esp=.6,rel=.05,relesc=1.2); V=[(-400,y0,z),(400,y0,z),(400,y1,z),(-400,y1,z)]; return pon(malla('agua',V,[(0,1,2,3)],m))
def montes(y,h,m,x=(-260,260),s=0,esc=.012,base=-3.,fondo=90,n=420,pot=1.5):
    f=lambda X,Y:base+h*np.clip(1-np.abs((Y-y-fondo*.5)/(fondo*.5)),0,1)**.8*(1-np.abs(2*ruido(X*esc,Y*esc,s,7,.52)-1))**pot*(.45+.9*ruido(X*esc*.35,Y*0,s+3,2))*np.clip(np.minimum((X-x[0]),(x[1]-X))/(.33*(x[1]-x[0])),0,1)**.8; return suelo(f,m,x,(y,y+fondo),n)
def casa(p,w,d,h,mw,mt,r=0.,luz_=(1,.62,.25),e=30,ven=((-.25,.45),(.25,.45))):
    import math as M; c,s_=M.cos(r),M.sin(r); L=lambda x,y,z:(p[0]+c*x-s_*y,p[1]+s_*x+c*y,p[2]+z); q=lambda v,f,m:pon(malla('c',[L(*a) for a in v],f,m)); a=w/2;b=d/2;t=h*.75
    q([(-a,-b,-1),(a,-b,-1),(a,b,-1),(-a,b,-1),(-a,-b,h),(a,-b,h),(a,b,h),(-a,b,h)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mw); q([(-a,-b,h),(-a,b,h),(-a,0,h+t),(a,-b,h),(a,b,h),(a,0,h+t)],[(0,1,2),(3,5,4)],mw); o=.28; q([(-a-o,-b-o,h-.18),(a+o,-b-o,h-.18),(a+o,0,h+t+.08),(-a-o,0,h+t+.08),(-a-o,b+o,h-.18),(a+o,b+o,h-.18)],[(0,1,2,3),(3,2,5,4)],mt)
    g=mat('ven',(1,1,1),emi=(luz_,e)); mk=mat('marco',(.5,.48,.44))
    for vx,vz in ven:
        X=vx*w; Z=vz*h; k=.42; q([(X-k,-b-.02,Z-k),(X+k,-b-.02,Z-k),(X+k,-b-.02,Z+k),(X-k,-b-.02,Z+k)],[(0,1,2,3)],g)
        for x0,x1,z0,z1 in((-k-.06,k+.06,k,k+.07),(-k-.06,k+.06,-k-.07,-k),(-k-.06,-k,-k,k),(k,k+.06,-k,k),(-.025,.025,-k,k),(-k,k,-.025,.025)): q([(X+x0,-b-.05,Z+z0),(X+x1,-b-.05,Z+z0),(X+x1,-b-.05,Z+z1),(X+x0,-b-.05,Z+z1)],[(0,1,2,3)],mk)
        luz('POINT',L(X,-b-.5,Z),e*2.2,luz_,r=.3)
    return L
LUNA=(.55,.70,1.)
if q=='duna':
    def f(x,y): 
        u=x*.035+.9*ruido(x*.012,y*.02,4,2)*2; v=y*.030; r=np.abs(((v+.55*np.sin(u*1.3)+.5*ruido(x*.02,y*.012,2,3))%1)*1.35-1); r=np.where(((v+.55*np.sin(u*1.3)+.5*ruido(x*.02,y*.012,2,3))%1)<.74,((v+.55*np.sin(u*1.3)+.5*ruido(x*.02,y*.012,2,3))%1)/.74,(1-((v+.55*np.sin(u*1.3)+.5*ruido(x*.02,y*.012,2,3))%1))/.26); r=r*r*(3-2*r)
        k=np.clip((y-13)/22,0,1); return 7.5*r*k*(.45+.8*ruido(x*.02,y*.02,8,2))+.9*ruido(x*.06,y*.06,3,2)-.5+.012*np.sin(y*9+3*ruido(x*.5,y*.5,5,3)*4+x*1.2)
    suelo(f,mat('arena',(.42,.27,.14),(.36,.22,.11),.6,.95,rel=.25,relesc=60),(-70,70),(1,190),900,1.8)
    z=float(f(np.array(-1.2),np.array(16.))); mt=mat('tela',(.30,.17,.09),(.16,.08,.05),1.4,.9,.35,rel=.2,relesc=30); k=16; Q=[]; 
    U,Vv=np.meshgrid(np.linspace(-1,1,129),np.linspace(-1,1,97)); X=U*2.9; Yy=Vv*1.9; mm_=np.maximum(np.abs(U),np.abs(Vv)); Zz=2.35*(1-mm_)**1.25+.035*np.sin(9*U)*mm_*(1-mm_)*4+.02; X=X*.95; V=np.stack([X,Yy,Zz],2).reshape(-1,3); i=np.arange(128*96); i=i+i//128; FF=np.stack([i,i+1,i+130,i+129],1); cen=V[FF].mean(1); pue=(cen[:,1]<-.55)&(np.abs(cen[:,0])<.52*(-cen[:,1]-.55)/1.35); pon(malla('jaima',V,FF[~pue],mt,True),(-1.0,16,z-.02),1,.18)
    luz('POINT',(-1.0,15.9,z+.7),110,(1,.55,.2),r=.12); luz('POINT',(.9,13.6,z+.35),28,(1,.5,.15),r=.1); bola((.9,13.6,z+.2),.10,mat('l',(1,1,1),emi=((1,.55,.18),70)))
    H=mat('seca',(.30,.22,.10),(.2,.15,.06),2,.9,.3,viento=.8,va=.4); G=[mata(H,240,.22,.55,.004,.7) for _ in range(3)]; siembra(G,f,26,(-7,7),(4,26),(.6,1.3),cam=(0,-1,.33))
    luz('SUN',(0,0,9),.15,LUNA,(6.5,2.2,6.6),.6); cielo((.03,.045,.09),.10); camara((0,-1,1.75),(0,25,4.2),36)
if q=='fiordo':
    r_=mat('roca',(.045,.05,.06),(.02,.024,.03),.05,.9,rel=.6,relesc=.5,nieve=.70); montes(150,105,r_,s=2); montes(95,48,r_,(-190,-14),s=7,fondo=70); montes(110,62,r_,(22,210),s=11,fondo=80)
    f=lambda x,y:-.55+1.7*np.clip((y-31-2.5*ruido(x*.08,y*0,3,3))/9,0,1.6)+.25*ruido(x*.3,y*.3,4,4); suelo(f,mat('orilla',(.05,.05,.045),(.025,.03,.018),.8,rel=.5,nieve=.8),(-60,60),(28,75),380)
    agua(-5,400); z=float(f(np.array(-1.),np.array(38.5))); L=casa((-1.2,38.5,z),5.2,4.2,2.6,mat('rojo',(.24,.03,.02),(.16,.02,.015),2),mat('techo',(.05,.05,.055),nieve=.4),-.28)
    mm=mat('tabla',(.12,.09,.065),(.07,.05,.04),3)
    for k in range(20): caja((2.7,33.8-k*.46,.42),(1.35,.40,.06),mm)
    for k in range(5):
        for s_ in(-.6,.6): caja((2.7+s_,33.6-k*2.05,-1.),(.12,.12,1.55),mm)
    PP=[pino(corteza(),mat('pin',(.022,.045,.025),(.014,.03,.02),2,.7,.2,viento=.7,va=.4,nieve=.72),10,2.5,.8,i) for i in range(3)]
    for k in range(46):
        x=rg.uniform(-24,24); y=rg.uniform(40,66)
        if abs(x+1.2)<4.2 and y<45: continue
        a,b=PP[k%3]; e=rg.uniform(.6,1.15); r=rg.random()*6; pz=(x,y,float(f(np.array(x),np.array(y)))-.1); pon(a,pz,e,r); pon(b,pz,e,r)
    luz('SUN',(0,0,9),.055,LUNA,(5,5,-3.4),.6); cielo((.03,.05,.09),.16); camara((0,-1,2.0),(0,38,5.2),40)
if q=='bambu':
    f=lambda x,y:.35*ruido(x*.3,y*.3,1,4)+.45*np.clip(np.abs(x-.35*np.sin(y*.25))-1.1,0,2.2)*.35; suelo(f,mat('musgo',(.05,.05,.022),(.03,.022,.014),1.4,rel=.7,relesc=30),(-14,14),(-2,60),420,1.4)
    mb=mat('cana',(.13,.19,.045),(.09,.13,.035),1.2,.42,viento=.10,esp=.5); mh=mat('hb',(.10,.17,.035),(.16,.2,.05),1,.55,.45,viento=1,va=.4); BB=[]
    for v in range(5):
        H_=rg.uniform(9,12); t=np.linspace(0,1,64); c=rg.uniform(.2,1.3); a0=rg.random()*6.28; pts=np.stack([c*t**2.4*math.cos(a0),c*t**2.4*math.sin(a0),H_*t],1); r=.052*(1-.6*t)*(1+.16*((np.arange(64)%4)==0)-.05*((np.arange(64)%4)==1)); R=[(pts,r)]; P=[];D=[]
        for k in range(34):
            i=rg.integers(26,63); a=rg.random()*6.28; d=np.array([math.cos(a),math.sin(a),.55]); l=rg.uniform(.7,1.7)*(1.1-t[i]*.5); s_=np.linspace(0,1,8)[:,None]; q_=pts[i]+d*l*s_-np.array([0,0,1])*l*.75*s_**2; R.append((q_,np.linspace(.008,.002,8))); n=int(70*l); j=rg.random(n)*6.99; b=q_[j.astype(int)]*(1-(j%1))[:,None]+q_[np.minimum(j.astype(int)+1,7)]*(j%1)[:,None]; P.append(b+rg.normal(0,.07,(n,3))); D.append(np.tile(d*.6+[0,0,-.7],(n,1))+rg.normal(0,.5,(n,3)))
        BB.append((tubos(R,mb,9),hojas(np.concatenate(P),np.concatenate(D),.17,.012,mh)))
    n=0
    for _ in range(3000):
        if n>=230: break
        y=rg.uniform(1.5,46); x=rg.uniform(-12,12); 
        if abs(x-.35*np.sin(y*.25))<1.25+.35*rg.random() or abs(x)>(y+1)*.36+1.5: continue
        a,b=BB[n%5]; e=rg.uniform(.8,1.15); r=rg.random()*6; p=(x,y,float(f(np.array(x),np.array(y)))-.05); pon(a,p,e,r); pon(b,p,e,r); n+=1
    st=mat('piedra',(.17,.165,.15),(.09,.095,.075),5,.95,rel=.8,relesc=22); X0,Y0=-1.05,9.; z=float(f(np.array(X0),np.array(Y0)))-.03
    def prisma(z0,r0,z1,r1,m=st,n=6): a=np.arange(n)*2*np.pi/n+.3; V=np.concatenate([np.stack([r0*np.cos(a),r0*np.sin(a),0*a+z0],1),np.stack([r1*np.cos(a),r1*np.sin(a),0*a+z1],1),[[0,0,z0],[0,0,z1]]]); F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; pon(malla('p',V,F,m),(X0,Y0,z)); pon(malla('p',V,[(i,(i+1)%n,2*n) for i in range(n)]+[(n+i,n+(i+1)%n,2*n+1) for i in range(n)],m),(X0,Y0,z))
    for a in((0,.34,.13,.32),(.13,.15,.72,.13),(.72,.16,.86,.31),(.86,.31,.91,.31),(1.24,.24,1.27,.48),(1.27,.48,1.50,.10),(1.50,.08,1.63,.02)): prisma(*a)
    for k in range(6): a=k*np.pi/3+.3; caja((X0+.23*math.cos(a),Y0+.23*math.sin(a),z+.91),(.055,.055,.34),st)
    bola((X0,Y0,z+1.06),.085,mat('ll',(1,1,1),emi=((1,.58,.2),55))); luz('POINT',(X0,Y0,z+1.07),62,(1,.60,.24),r=.09)
    MM=[mata(mat('hel',(.05,.10,.022),(.08,.11,.03),2,.7,.35,viento=.35,va=.4),420,.34,.30,.007,.9) for _ in range(3)]; siembra(MM,f,420,(-9,9),(1.2,32),(.6,1.3),cond=lambda x,y:abs(x-.35*np.sin(y*.25))>1.,cam=(0,-1,.36))
    luz('SUN',(0,0,9),.10,(.55,.78,1.),(2,7,9),1.5); luz('AREA',(0,42,7),900,(.45,.7,1.),(0,8,2)).data.size=9; cielo((.03,.05,.07),.10); camara((.25,-1,1.45),(.1,12,2.6),33)
if q=='sabana':
    f=lambda x,y:1.2*ruido(x*.03,y*.03,1,3)+.05*ruido(x,y,2,3); suelo(f,mat('tie',(.10,.07,.035),(.06,.045,.02),1,rel=.4),(-60,60),(-3,240),380,1.8)
    H=mat('hs',(.34,.24,.09),(.24,.17,.06),.5,.8,.35,viento=.55,va=.45); G=[mata(H,2300,1.3,.55,.004,.5,esp=True) for _ in range(3)]; siembra(G,f,150,(-3,3),(.3,4),(.65,1.)); siembra(G,f,1300,(-30,30),(2.2,75),(.65,1.35),cam=(0,-1,.37),pot=.7)
    def acacia():
        R=[];P=[];D=[]; tr=np.array([[0,0,-.2],[.05,0,1.],[.16,.03,2.1],[.12,.05,3.]]); R.append((tr,np.array([.30,.23,.20,.18])))
        ML=[]
        for k in range(7):
            a_=k*2*np.pi/7+rg.normal(0,.2); rr=rg.uniform(2.,3.1); e=np.array([rr*math.cos(a_),rr*math.sin(a_),rg.uniform(4.7,5.4)]); u=np.linspace(0,1,14)[:,None]; m1=tr[3]+np.array([e[0]*.25,e[1]*.25,1.1]); q_=(1-u)**2*tr[3]+2*u*(1-u)*m1+u*u*e; q_[1:]+=np.cumsum(rg.normal(0,.045,(13,3)),0); R.append((q_,np.linspace(.125,.055,14))); ML.append(q_)
        AL=np.concatenate([m[6:] for m in ML])
        for k in range(80):
            a_=k*2.39996; rr=5.2*math.sqrt((k+.5)/80)*rg.uniform(.93,1.07); e=np.array([rr*math.cos(a_)*1.05,rr*math.sin(a_),6.35-.026*rr*rr+rg.normal(0,.20)]); d_=np.linalg.norm((AL-e)*[1,1,.5],axis=1)+rg.random(len(AL))*.5; o_=AL[d_.argmin()]; u=np.linspace(0,1,8)[:,None]; m1=o_*.5+e*.5+[0,0,-.12]; q_=(1-u)**2*o_+2*u*(1-u)*m1+u*u*(e-[0,0,.12]); q_[1:-1]+=rg.normal(0,.05,(6,3)); R.append((q_,np.linspace(.045,.010,8))); n=2100
            for h_ in range(6): v_=np.array([rg.normal(0,.5),rg.normal(0,.5),rg.uniform(-.02,.12)]); R.append((np.linspace(q_[-3],e+v_,5)+rg.normal(0,.02,(5,3)),np.linspace(.014,.004,5)))
            P.append(e+rg.normal(0,1,(n,3))*[.56,.56,.13]); D.append(rg.normal(0,1,(n,3))*[1,1,.45])
        return tubos(R,corteza((.13,.10,.07),.05)),hojas(np.concatenate(P),np.concatenate(D),.07,.017,mat('ha',(.07,.10,.03),(.10,.12,.04),1,.6,.35,viento=.7,va=.4))
    a,b=acacia(); z=float(f(np.array(1.4),np.array(27.))); pon(a,(.9,27,z),1.06,1.); pon(b,(.9,27,z),1.06,1.)
    for x,y,e in((-17,70,1.),(13,88,1.1),(-6,120,1.),(24,110,.9),(-34,130,1.2)): z=float(f(np.array(x*1.),np.array(y*1.))); r=rg.random()*6; pon(a,(x,y,z),e,r); pon(b,(x,y,z),e,r)
    luz('POINT',(-3.2,22.5,1.5),1500,(1,.50,.17),r=.3); luz('SUN',(0,0,9),.09,LUNA,(5,6,2.8),.6); cielo((.03,.04,.08),.10); camara((0,-1,1.6),(0,27,5.4),40)
if q=='taiga':
    f=lambda x,y:.8*ruido(x*.07,y*.07,1,4)-.35*np.exp(-((x-.6*np.sin(y*.12))/1.1)**2)+.03*ruido(x*3,y*3,3,3); suelo(f,mat('nieve',(.62,.68,.78),(.55,.62,.74),.7,.75,rel=.25,relesc=25),(-35,35),(-2,90),600,1.6)
    PP=[pino(corteza(),mat('pn',(.02,.045,.026),(.012,.028,.018),2,.7,.15,viento=.45,va=.4,nieve=.30),H,W_,.95,i) for i,(H,W_) in enumerate(((11,2.5),(13,2.7),(8,2.2),(5,1.6)))]; n=0
    for _ in range(4000):
        if n>=120: break
        y=rg.uniform(7,80); x=rg.uniform(-30,30)
        if abs(x-.6*np.sin(y*.12))<2.6+rg.random() or abs(x)>(y+1)*.38+2: continue
        a,b=PP[n%4]; e=rg.uniform(.75,1.2); r=rg.random()*6; p=(x,y,float(f(np.array(x),np.array(y)))-.1); pon(a,p,e,r); pon(b,p,e,r); n+=1
    farola((-1.95,16,float(f(np.array(-1.95),np.array(16.)))),4.2,(1,.70,.34),900); luz('SUN',(0,0,9),.05,LUNA,(4,5,9),1); cielo((.03,.045,.08),.13); camara((.3,-1,1.7),(0,20,4.),36)
if q=='playa':
    f=lambda x,y:np.where(1,1.15-.105*(x*.55+y*.62)+.5*ruido(x*.12,y*.12,1,3)*np.clip((14-y)/14,0,1)+.02*ruido(x*3,y*3,2,3),0); suelo(f,mat('ar',(.34,.28,.20),(.28,.23,.16),1,.9,rel=.3,relesc=40),(-60,60),(-3,60),600,1.4); agua(-5,3000,0,.10,(.004,.012,.018))
    r_=mat('isla',(.02,.026,.024),(.012,.018,.014),.2,.95); montes(900,70,r_,(-700,-60),s=5,esc=.006,fondo=300,base=-6); PL=[palmera(corteza((.15,.12,.09),.08),mat('hp',(.06,.11,.025),(.09,.13,.035),1,.45,.35,viento=1,va=.35),H,c) for H,c in((8.4,2.6),(7.2,1.9),(6.2,2.2))]
    for x,y,e,r,k in((-4.6,14,1.,.25,0),(-6.6,17.5,1.,.7,1),(-3.6,10.2,.72,-.1,2),(-9.5,22,1.05,.1,0)): z=float(f(np.array(x),np.array(y))); pon(PL[k][0],(x,y,z),e,r); pon(PL[k][1],(x,y,z),e,r)
    luz('SUN',(0,0,9),.16,(.62,.76,1.),(-1.2,-9.,5.6),.7); luz('POINT',(-7.6,9.5,3.2),420,(1,.6,.28),r=.4); cielo((.03,.05,.09),.10); camara((0,-1,2.1),(-.6,20,4.5),33)
if q=='trigo':
    f=lambda x,y:1.8*ruido(x*.018,y*.018,3,2)+.03*ruido(x,y,2,2); suelo(f,mat('ti',(.10,.07,.03),(.07,.05,.02),1),(-90,90),(-3,320),380,1.9)
    H=mat('tr',(.42,.29,.10),(.33,.22,.07),.6,.7,.35,viento=.75,va=.35); G=[mata(H,1500,1.,.78,.0035,.22,esp=True) for _ in range(4)]; G2=[mata(H,900,2.2,.8,.012,.2) for _ in range(2)]; siembra(G,f,1500,(-26,26),(3.2,44),(.85,1.12),cam=(0,-1,.38),pot=.7); siembra(G,f,150,(-4,4),(1.2,6),(.8,.95)); siembra(G2,f,1700,(-80,80),(40,190),(.9,1.1),cam=(0,-1,.37),pot=.75)
    a,b=arbol('roble',corteza(),mat('en',(.045,.065,.022),(.065,.085,.03),1,.6,.25,viento=.75,va=.4),1.25); z=float(f(np.array(1.8),np.array(46.))); pon(a,(1.8,46,z-.1),1.55,.4); pon(b,(1.8,46,z-.1),1.55,.4)
    luz('SUN',(0,0,9),.75,(.66,.79,1.),(-7,1.5,3.),.6); luz('SUN',(0,0,9),.03,LUNA,(3,6,5),2); cielo((.03,.045,.08),.13); camara((0,-1,3.1),(0,40,5.6),42)
MOJ=q=='mojada'; nom=q
if MOJ: q='carretera'
if q=='carretera':
    f=lambda x,y:.9*ruido(x*.05,y*.05,1,4)*np.clip((np.abs(x+.4)-3.2)/6,0,1)+.0*x; suelo(f,mat('des',(.20,.12,.07),(.14,.085,.05),1.2,rel=.6,relesc=30),(-80,80),(-3,300),500,1.8)
    As=mat('asf',(.030,.030,.032),(.018,.018,.02),8,.62,rel=.5,relesc=90) if not MOJ else mat('asf',(.012,.012,.013),(.007,.007,.008),8,.13,rel=.22,relesc=7,esp=.8); pon(malla('as',[(-3.3,-4,.03),(2.5,-4,.03),(2.5,320,.03),(-3.3,320,.03)],[(0,1,2,3)],As)); am=mat('raya',(.55,.38,.04),(.40,.28,.03),6)
    for y in np.arange(-1,170,5.): pon(malla('ra',[(-.47,y,.036),(-.33,y,.036),(-.33,y+2.4,.036),(-.47,y+2.4,.036)],[(0,1,2,3)],am))
    bl=mat('bl',(.5,.5,.48),(.38,.38,.36),5)
    for x in(-3.1,2.25): pon(malla('ra',[(x,-4,.036),(x+.11,-4,.036),(x+.11,320,.036),(x,320,.036)],[(0,1,2,3)],bl))
    pm=mat('poste',(.09,.065,.045),(.05,.04,.03),4); PT=[]
    for k in range(8):
        y=9+k*22; x=4.3; pon(tubos([(np.array([[0,0,-.2],[0,0,4],[0,0,8.2]]),np.array([.14,.12,.10]))],pm,8),(x,y,0)); caja((x,y,7.4),(2.2,.12,.14),pm); PT.append(y)
        if k: 
            for dx in(-.95,0,.95): t=np.linspace(0,1,14); pon(tubos([(np.stack([0*t+x+dx,PT[-2]+(y-PT[-2])*t,7.62-3.4*(t-t*t)],1),np.full(14,.014))],mat('cab',(.02,.02,.02),viento=.25),4))
    pon(tubos([(np.array([[0,0,0],[0,0,3.3],[0,0,6.6]]),np.array([.08,.06,.045]))],mat('pst',(.05,.05,.05)),10),(-4.2,24,0)); bola((-2.7,24,6.72),.13,mat('fo',(1,1,1),emi=((1,.66,.26),70))); luz('POINT',(-2.7,24,6.5),4200,(1,.66,.26),r=.15); pon(tubos([(np.array([[-4.2,24,6.6],[-3.4,24,6.85],[-2.7,24,6.8]]),np.array([.035,.03,.03]))],mat('br',(.05,.05,.05)),6)); sg=mat('sag',(.05,.085,.035),(.035,.06,.025),3,.8,rel=.5,relesc=14)
    def sag(h): 
        R=[(np.array([[0,0,z] for z in np.linspace(-.2,h,10)]),np.r_[np.full(8,.21),.17,.05])]
        for _ in range(rg.integers(1,4)): a=rg.random()*6.28; d=np.array([math.cos(a),math.sin(a),0]); z0=rg.uniform(.35,.6)*h; l=rg.uniform(.2,.42)*h; R.append((np.array([[0,0,z0]+d*.1,[0,0,z0+.02]+d*.42,[0,0,z0+.16]+d*.6,[0,0,z0+.4]+d*.64,[0,0,z0+l]+d*.64,[0,0,z0+l+.12]+d*.64]),np.array([.13,.14,.15,.15,.14,.04])))
        return tubos(R,sg,14)
    SG=[sag(h) for h in(4.4,3.6,5.,2.6)]; siembra(SG,f,34,(-55,55),(13,120),(.8,1.15),cond=lambda x,y:x<-6.5 or x>6.5,cam=(0,-1,.42)); H=mat('mt',(.22,.17,.08),(.15,.12,.06),2,.8,.3,viento=.8,va=.4); G=[mata(H,420,.42,.42,.0045,.9) for _ in range(4)]; siembra(G,f,520,(-40,40),(2,90),(.5,1.4),cond=lambda x,y:x<-3.9 or x>3.1,cam=(0,-1,.38),pot=.8)
    montes(330,46,mat('mesa',(.10,.06,.045),(.07,.045,.035),.05),(-330,330),s=4,esc=.008,pot=.6); luz('SUN',(0,0,9),.05,LUNA,(5,5,-2.6),.6); cielo((.03,.04,.08),.11); camara((.9,-1,1.6),(-.3,24,4.1),34)
if q=='aurora':
    r_=mat('roca',(.05,.055,.065),(.024,.028,.034),.06,.9,rel=.6,relesc=.5,nieve=.62); montes(170,90,r_,s=21,pot=2.2); montes(120,40,r_,(-220,-5),s=16,fondo=60)
    f=lambda x,y:-.5+1.5*np.clip((y-33-3*ruido(x*.07,y*0,6,3))/8,0,1.5)+.2*ruido(x*.3,y*.3,4,4); suelo(f,mat('cam',(.09,.075,.035),(.05,.045,.02),.7,rel=.5),(-70,70),(30,80),380); agua(-5,420)
    z=float(f(np.array(2.2),np.array(44.))); mb=mat('bla',(.62,.62,.60),(.5,.5,.5),2); casa((2.2,44,z),3.4,5.2,2.7,mb,mat('tej',(.13,.03,.025)),.22,e=22,ven=((-.27,.5),(.27,.5))); H=mat('jc',(.24,.18,.07),(.16,.13,.05),1,.8,.3,viento=.6,va=.4); G=[mata(H,1500,1.,.32,.006,.5) for _ in range(3)]; siembra(G,f,900,(-26,26),(36,62),(.7,1.3),cond=lambda x,y:abs(x-2.2)>2.2 or y>47.5 or y<41)
    R=[mata(mat('jn',(.10,.09,.035),(.06,.06,.025),1,.7,.3,viento=.9,va=.4),170,.5,1.15,.007,.28) for _ in range(3)]
    for k in range(20): x=rg.choice([-1,1])*rg.uniform(1.25,3.6); pon(R[k%3],(x,rg.uniform(5.2,9.5),-.05),rg.uniform(.6,1.05),rg.random()*6)
    luz('SUN',(0,0,9),.07,(.35,1.,.62),(0,-4,-9),9); luz('SUN',(0,0,9),.03,LUNA,(5,5,-3),1); cielo((.02,.07,.05),.18); camara((0,-1,1.9),(0,40,6.4),36)
if q=='estepa':
    f=lambda x,y:2.6*ruido(x*.02,y*.02,5,3)*np.clip((y-20)/40,0,1)+.05*ruido(x*.8,y*.8,2,3); suelo(f,mat('es',(.10,.09,.035),(.07,.06,.025),.8,rel=.4),(-90,90),(-3,300),380,1.9)
    H=mat('he',(.20,.18,.065),(.27,.21,.08),.4,.8,.3,viento=.5,va=.4); G=[mata(H,2600,1.3,.24,.004,.6) for _ in range(3)]; siembra(G,f,1500,(-30,30),(2,70),(.7,1.4),cam=(0,-1,.37),pot=.72)
    X0,Y0=-.9,24.; z=float(f(np.array(X0),np.array(Y0))); fe=mat('fiel',(.62,.57,.48),(.5,.45,.38),1.2,.95,.10,rel=.35,relesc=9); n=48; a=np.arange(n)*2*np.pi/n; pr=[(2.75,-.1),(2.78,.6),(2.75,1.42),(2.62,1.55),(1.9,2.05),(1.1,2.45),(.45,2.68),(.40,2.74)]; V=np.concatenate([np.stack([r*(1+.006*np.sin(a*16))*np.cos(a),r*(1+.006*np.sin(a*16))*np.sin(a),0*a+h],1) for r,h in pr]); F=[(k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j) for k in range(len(pr)-1) for j in range(n)]; pon(malla('yurta',V,F,fe,True),(X0,Y0,z))
    cu=mat('cu',(.30,.10,.05),(.2,.07,.04),6)
    for h in(.55,1.05,1.40): pon(tubos([(np.stack([2.80*np.cos(np.linspace(0,6.283,60)),2.80*np.sin(np.linspace(0,6.283,60)),0*np.linspace(0,1,60)+h],1),np.full(60,.022))],cu,5),(X0,Y0,z))
    pu=mat('pue',(.42,.11,.035),(.32,.08,.03),4); A=-np.pi/2+.30; ux,uy=math.cos(A),math.sin(A); P0=np.array([X0+ux*2.80,Y0+uy*2.80]); tx,ty=-uy,ux; g=mat('gl',(1,1,1),emi=((1,.6,.22),26)); mk=lambda a0,a1,z0,z1,o,m:pon(malla('d',[(P0[0]+tx*a+ux*o,P0[1]+ty*a+uy*o,z+h) for a,h in((a0,z0),(a1,z0),(a1,z1),(a0,z1))],[(0,1,2,3)],m)); mk(-.58,.58,0,1.62,.02,pu); mk(-.44,-.05,.75,1.42,.05,g); mk(.05,.44,.75,1.42,.05,g); luz('POINT',(P0[0]+ux*.8,P0[1]+uy*.8,z+1.2),95,(1,.6,.24),r=.25); luz('POINT',(X0,Y0,z+3.05),26,(1,.6,.25),r=.2)
    pon(tubos([(np.array([[.5,.1,2.2],[.5,.1,3.7]]),np.array([.07,.07]))],mat('chi',(.04,.04,.04)),8),(X0,Y0,z)); montes(190,34,mat('mo',(.05,.055,.05),(.035,.04,.035),.05),(-260,260),s=9,esc=.007,pot=1.1); luz('SUN',(0,0,9),.055,LUNA,(5,6,-2.2),.6); cielo((.03,.04,.08),.11); camara((0,-1,1.6),(0,24,4.5),38)
if q=='olivo':
    f=lambda x,y:1.*ruido(x*.05,y*.05,1,3)+.05*ruido(x*1.5,y*1.5,2,3); suelo(f,mat('to',(.17,.105,.06),(.11,.07,.04),1.3,rel=.7,relesc=16),(-50,50),(-3,140),450,1.7); mh=mat('ho',(.13,.16,.085),(.20,.22,.14),1,.5,.3,viento=.95,va=.4); a,b=arbol('olivo',corteza((.17,.14,.11),.03),mh,3.2); a2,b2=arbol('olivo',corteza((.17,.14,.11),.03),mh,.55)
    z=float(f(np.array(1.2),np.array(14.))); pon(a,(1.1,14,z),1.4,.3); pon(b,(1.1,14,z),1.4,.3)
    for i in range(5):
        for j in(-3,-2,-1,1,2,3): x=j*7.5+1.2+rg.normal(0,.5); y=22+i*8.5+rg.normal(0,.5); z=float(f(np.array(x),np.array(y))); e=rg.uniform(.95,1.2); r=rg.random()*6; pon(a2,(x,y,z),e,r); pon(b2,(x,y,z),e,r)
    H=mat('ho2',(.17,.16,.06),(.10,.12,.035),1.2,.8,.3,viento=.6,va=.45); G=[mata(H,380,.42,.34,.004,.7) for _ in range(4)]; siembra(G,f,650,(-16,16),(1.8,45),(.5,1.4),cam=(0,-1,.38),pot=.8); st=mat('pi',(.30,.26,.20),(.20,.175,.14),4,.95,rel=.8,relesc=10)
    for k in range(260):
        x=rg.uniform(-9.5,-1.8); y=17.2+.22*rg.normal(); h=rg.uniform(-.05,.72); o=bola((x,y,float(f(np.array(x),np.array(y)))+h),rg.uniform(.11,.2),st); o.scale=(rg.uniform(1,1.7),1,rg.uniform(.55,.9)); o.rotation_euler=(rg.normal(0,.2),rg.normal(0,.2),rg.normal(0,.3))
    z=float(f(np.array(-2.9),np.array(13.2))); bola((-2.9,13.2,z+.32),.09,mat('fa',(1,1,1),emi=((1,.58,.2),60))); mf=mat('fm',(.03,.03,.03)); caja((-2.9,13.2,z),(.24,.24,.13),mf); caja((-2.9,13.2,z+.47),(.26,.26,.05),mf); luz('POINT',(-2.9,13.2,z+.55),620,(1,.60,.24),r=.1); luz('SUN',(0,0,9),.11,LUNA,(5,5,3.),.8); cielo((.03,.04,.08),.11); camara((0,-1,1.5),(0,14,3.0),34)
t=time.time(); q=nom; saca(f'/home/user/calma/{"pl" if W>900 else "mini"}/{q}.exr'); print(q,'render',round(time.time()-t))
