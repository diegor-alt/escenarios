# reparto.py: gente y cosas de «Algo estable», la historia del emprendedor
from h2 import *
from cuerpo import mezcla; from e2 import _lg; from cosas import _nt
HZ=dict(n_com=.44,n_cua=.46,n_pis=.50,n_mue=.497,n_nav=.524,n_vac=.507,n_edi2=.566,n_cas=.534) # altura del horizonte en cada fondo pintado
MOST='#dc9a2c'; CORAL='#cf4a32'; PETR='#1f6663'; CARTON='#c99a5b'
# ---- la marca inventada: una bombilla
def chis(c,x,y,r,col,ray=1): # bombilla con rayos; r = radio del globo
    P=pin(col,255,r*.20); P.setStrokeCap(skia.Paint.kRound_Cap); pa=skia.Path(); a0=125; pa.addArc(skia.Rect.MakeXYWH(x-r,y-r,2*r,2*r),a0,290); c.drawPath(pa,P); s=math.sin(math.radians(35))*r; k=math.cos(math.radians(35))*r; [c.drawLine(x+q*s,y+k,x+q*s*.86,y+k+r*.34,P) for q in(1,-1)]
    [c.drawLine(x-s*.72,y+k+r*(.52+.30*j),x+s*.72,y+k+r*(.52+.30*j),P) for j in range(2)]; c.drawLine(x-r*.22,y+r*.55,x-r*.10,y-r*.05,pin(col,255,r*.13)); c.drawLine(x+r*.22,y+r*.55,x+r*.10,y-r*.05,pin(col,255,r*.13)); c.drawLine(x-r*.10,y-r*.05,x+r*.10,y-r*.05,pin(col,255,r*.13))
    if ray: [c.drawLine(x+math.cos(a)*r*1.36,y+math.sin(a)*r*1.36,x+math.cos(a)*r*1.76,y+math.sin(a)*r*1.76,P) for a in map(math.radians,(-90,-140,-40,-185,5))]
def ch(col=CREMA):
    k='ch'+col
    if k not in _lg: _lg[k]=tx(256,256,lambda c:chis(c,128,118,58,col))
    return _lg[k]
def chn(col=CREMA,fondo=None): # con el nombre
    k='chn'+col+str(fondo)
    if k not in _lg:
        def f(c):
            if fondo: c.drawRect(skia.Rect.MakeWH(512,300),pin(fondo))
            chis(c,256,96,44,col); fo=fuente('londrina',112); s='CHISPA'; c.drawString(s,256-fo.measureText(s)/2,272,fo,pin(col))
        _lg[k]=tx(512,300,f)
    return _lg[k]
def uni(col=PETR,lc=CREMA,**k): return dict(sup='camiseta',csup=col,manga=.5,inf=None,pantalon='#2f3645',zap='#e8e4da',logo=ch(lc),logon='ch'+lc,logop=(0.,.070,.052),**k)
# ---- ellos dos
FL=dict(gordo=0.,mus=.10,defi=0.,cuello=.96); LEO=dict(sup='camiseta',csup=MOST,larga=MOST,manga=None,capucha=1,inf=None,pantalon='#35425a',zap='#e8e4da',suela='#f6f2e6',acento='#cf4a32'); LEOE=dict(LEO,logo=ch('#5a3310'),logon='ch#5a3310',logop=(0.,.070,.050)); LEOP=dict(sup='camiseta',csup='#efe6d2',manga=.5,inf='#2f6f78',zap='#c98a4a'); LEOB=dict(sup='camiseta',csup='#2f4b66',larga='#2f4b66',manga=None,inf=None,pantalon='#5a4a3c',zap='#7a4a2c',suela='#2a1a12',acento='#7a4a2c',logo=ch('#ffcf4a'),logon='ch#ffcf4a',logop=(0.,.075,.045))
FS=dict(fem=1.,mus=.03,defi=0.,gordo=0.,cuello=.98); SARA=dict(sup='camiseta',csup=CORAL,larga=CORAL,manga=None,inf=None,pantalon='#46566f',zap='#f0e6d0',suela='#f6f2e6',acento='#2f6f78'); SARAP=dict(sup='camiseta',csup='#f3ead8',manga=.3,falda='#cf4a32',faldal=-.30,faldav=.22,inf=None,zap='#c98a4a',suela='#8a5a30',acento='#c98a4a',cal='#e39a6c'); SARAB=dict(sup='camiseta',csup='#f3ead8',larga='#f3ead8',manga=None,falda='#cf4a32',faldal=-.46,faldav=.20,inf=None,zap='#7a4a2c',suela='#2a1a12',acento='#7a4a2c')
def leo(E,d,ropa=None,**k): a=dict(piel='clara',pelo='tupe',cpelo='#3a2013',nombre='leo'); a.update(k); return actor(E,{**FL,**d},ropa or LEO,**a)
def sara(E,d,ropa=None,**k): a=dict(piel='ella',pelo='melena',cpelo='#7d2d14',nombre='sara'); a.update(k); return actor(E,{**FS,**d},dict(ropa or SARA,iris='#6f8f4a'),**a)
# ---- la familia y los demás
def padre(E,d,ropa=None,**k): return actor(E,{**dict(gordo=.42,mus=.18,defi=0.,cuello=.8,barba=1.),**d},ropa or dict(sup='camiseta',csup='#6d7a5c',larga='#6d7a5c',manga=None,inf=None,pantalon='#4a3d36',cinto='#3a2418',zap='#4a2f22',suela='#2a1a12',acento='#4a2f22'),piel='viejo',pelo='cepillo',cpelo='#a7a199',nombre='pa',**k)
def madre(E,d,ropa=None,**k): return actor(E,{**dict(gordo=.22,mus=0.,defi=0.,cuello=.86,fem=.8),**d},ropa or dict(sup='camiseta',csup='#7d4a72',larga='#7d4a72',manga=None,inf=None,falda='#3f4a5c',faldal=-.44,faldav=.24,zap='#5a3a2c',suela='#3a2a22',acento='#7a4a3a'),piel='clara',pelo='mono',cpelo='#5a2c1c',nombre='ma',**k)
def primo(E,d,ropa=None,**k): return actor(E,{**dict(gordo=.16,mus=.24,defi=0.,cuello=.9),**d},ropa or dict(sup='camiseta',csup='#3f6aa0',manga=.52,inf=None,pantalon='#3a3f4c',zap='#e8e4da'),piel='oliva',pelo='cepillo',cpelo='#17110f',nombre='pr',**k)
GE=[dict(piel='oscura',pelo='cepillo',cpelo='#120e10',f=dict(gordo=0.,mus=.35)),dict(piel='clara',pelo='coleta',cpelo='#c98a3a',f=dict(fem=1.,mus=.04,cuello=.98)),dict(piel='viejo',pelo='cepillo',cpelo='#d9d5cc',f=dict(gordo=.3,mus=.2,barba=1.,cuello=.85)),dict(piel='oliva',pelo='mono',cpelo='#2a1812',f=dict(fem=.75,mus=.05,cuello=.95)),dict(piel='clara',pelo='tupe',cpelo='#a5481f',f=dict(gordo=.55,mus=.1,cuello=.75)),dict(piel='oscura',pelo='melena',cpelo='#231310',f=dict(fem=1.,mus=.04,cuello=.98)),dict(piel='naranja',pelo='rizos',cpelo='#17151c',f=dict(gordo=0.,mus=.2)),dict(piel='viejo',pelo='calvo',cpelo='#8a8580',f=dict(gordo=.1,mus=.5,barba=1.,cuello=.9))]
def curr(E,j,d,ropa=None,**k): g=GE[j%8]; return actor(E,{**dict(gordo=0.,mus=.1,defi=0.),**g['f'],**d},ropa or uni(),piel=g['piel'],pelo=g['pelo'],cpelo=g['cpelo'],nombre='g%d'%(j%8),**k)
# ---- cosas
def lampara(E,M4,on=1.,z=1.,capa=3): # la lámpara que inventa: base de madera y una luna de cristal
    mats(E); h=E.hueso(M4); E.cil(E.grupo(),E.nm['madera'],h,(0,.020*z,0),.056*z,.020*z,.008*z,capa=capa); E.cil(E.grupo(),pasta(E,'laton','#c9963e',bri=.9,brt=.92),h,(0,.050*z,0),.026*z,.012*z,.004*z,capa=capa)
    v=E.material('luna1',luz='#ffd45e',medio='#ffc247',sombra='#f7a334',hondo='#e07a22',brillo='#ffe9a0',plumas=0,tex=.04,rim=0,emite=1.,clase=931) if on>.5 else E.material('luna0',luz='#c9c6ba',medio='#9fa09a',sombra='#55595c',hondo='#26292e',brillo='#ffffff',plumas=.2,tex=.05,bri=1.,brt=.95,rim=.9,clase=932)
    g=E.grupo(); E.elip(g,v,h,(0,.142*z,0),(.092*z,)*3,0,capa=capa); cl='#c4541a' if on>.5 else '#45484c'; E.calco(g,h,(0,.146*z,.088*z),(.062*z,.062*z,.05*z),E.textura('ch'+cl,ch(cl)),cara=.2); return (M4@np.r_[0,.142*z,0,1])[:3]
def halo(f,c,P,r=420,fu=.55,col=(60,150,255)): # resplandor cálido alrededor de la lámpara (BGR)
    x,y,_=pantalla(c,P); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=((xx/Q-x)**2+(yy/Q-y)**2)/(r*r); g=np.exp(-d*1.1)[...,None]*.7+np.exp(-d*7)[...,None]*.6; return np.clip(f.astype(np.float32)*(1+fu*.75*g)+g*np.float32(col)*fu*.55,0,255).astype(np.uint8)
def cajac(E,M4,d=(.17,.125,.14),logo=1,capa=3,abre=0.,eti=None): # caja de cartón con cinta y la bombilla; abre 0..1
    mats(E); h=E.hueso(M4); cm=pasta(E,'carton',CARTON,tex=.10); ci=pasta(E,'cinta','#e6cf9a'); X,Y,Z=d; g=E.grupo(); E.caja(g,cm,h,(0,Y,0),(X,Y,Z),.006,capa=capa)
    if abre<=0: E.caja(E.grupo(),ci,h,(0,2*Y+.0015,0),(.026,.002,Z+.002),.001,capa=capa); E.caja(E.grupo(),ci,h,(0,2*Y-.03,Z+.0015),(.026,.032,.002),.001,capa=capa)
    else: E.caja(g,pasta(E,'dentro','#4a2f1a'),h,(0,2*Y-.02,0),(X-.012,.03,Z-.012),.002,op=1,capa=capa); [E.caja(E.grupo(),cm,h@0 if False else E.hueso(M4@T(s*X,2*Y,0)@RZ(-s*(90+ -0+ 55*abre))@T(-s*X*.48,0,0)),(0,0,0),(X*.48,.004,Z),.002,capa=capa) for s in(1,-1)]
    if logo: E.calco(g,h,(0,Y*.95,Z),(min(X,Y*1.5)*.62,min(X,Y*1.5)*.62*300/512,.01),E.textura('chncaja',chn('#6b3d1c')),cara=.6)
    if eti: E.calco(g,h,(0,Y*.95,Z),(X*.80,X*.80*300/512,.01),E.textura('et'+eti[0],_nt('et'+eti[0],eti[1])),cara=.6)
    return h
def etiq(s1,s2,col='#f4e6bd'):
    def f(c): c.drawRect(skia.Rect.MakeXYWH(14,14,484,272),pin(col)); c.drawRect(skia.Rect.MakeXYWH(14,14,484,272),pin('#5a2f18',255,8)); a=fuente('londrina',92); b=fuente('caveat',116); c.drawString(s1,256-a.measureText(s1)/2,118,a,pin('#8a2a1c')); c.drawString(s2,256-b.measureText(s2)/2,232,b,pin('#2a1a16'))
    return f
def portatil(E,M4,k,fn,on=1.,capa=3): # portátil con lo que pinte fn en la pantalla (512x300); la pantalla mira a +z
    mats(E); h=E.hueso(M4); g=E.grupo(); m=pasta(E,'gris','#7d8790',bri=.5,brt=.95); E.caja(g,m,h,(0,.010,.0),(.175,.010,.120),.006,capa=capa); E.caja(E.grupo(),E.nm['negro'],h,(0,.0215,-.015),(.150,.002,.065),.002,capa=capa); hp=E.hueso(M4@T(0,.012,-.118)@RX(-16)); g=E.grupo(); E.caja(g,m,hp,(0,.115,0),(.175,.112,.007),.006,capa=capa); E.calco(g,hp,(0,.115,.007),(.164,.096,.01),E.textura('por'+k,_nt('por'+k,fn)),cara=.6)
    return hp
def tapaport(E,M4,capa=3): # el portátil visto por detrás: la tapa mira a +z
    mats(E); h=E.hueso(M4); g=E.grupo(); m=pasta(E,'gris','#7d8790',bri=.5,brt=.95); E.caja(g,m,h,(0,.010,-.11),(.175,.010,.120),.006,capa=capa); hp=E.hueso(M4@T(0,.012,.0)@RX(14)); E.caja(E.grupo(),m,hp,(0,.115,0),(.175,.112,.007),.006,capa=capa); g=E.grupo(); E.caja(g,m,hp,(0,.115,.002),(.170,.108,.006),.006,capa=capa); E.calco(g,hp,(0,.115,.009),(.05,.05,.01),E.textura('chport',ch('#e9e2d0')),cara=.6)
def bote(E,M4,n=12,s='PLAYA',capa=3): # bote de cristal con monedas
    mats(E); h=E.hueso(M4); vi=E.material('vidrio',luz='#cfe6e2',medio='#9fc4c4',sombra='#4d7a80',hondo='#1d3a42',brillo='#ffffff',plumas=.2,tex=.03,bri=1.,brt=.93,rim=1.,clase=940); mo=pasta(E,'moneda','#e0a93a',bri=.8,brt=.93)
    alt=min(.20,.012+.0105*n/3.); g=E.grupo(); E.cil(g,vi,h,(0,.004,0),.082,.006,.004,capa=capa); [E.cil(E.grupo(),mo,h,(.040*math.cos(j*2.4)*(.3+.7*((j*37)%10)/10),.014+.0105*(j//3),.040*math.sin(j*2.4)*(.3+.7*((j*37)%10)/10)),.030,.0052,.002,rot=RX(8*math.sin(j*3))@RZ(8*math.cos(j*5)),capa=capa) for j in range(n)]
    [E.toro(E.grupo(),vi,h,(0,y,0),.082,r,180,rot=RX(90),capa=capa) for y,r in((.012,.004),(.235,.0065))]; [E.cono(E.grupo(),vi,h,(x,.01,z),(x,.235,z),.0028,.0028,0,capa=capa) for x,z in((.080,0),(-.080,0))]
    hn=E.hueso(M4@T(0,.120,.083)); g=E.grupo(); E.caja(g,pasta(E,'eti','#f4e6bd'),hn,(0,0,0),(.066,.036,.003),.002,capa=capa); E.calco(g,hn,(0,0,.003),(.062,.036,.01),E.textura('bo'+s,_nt('bo'+s,lambda c:(lambda fo:c.drawString(s,256-fo.measureText(s)/2,200,fo,pin('#8a2a1c')))(fuente('londrina',150)))),cara=.6)
def moneda(E,p,a): h=E.hueso(T(*p)@RX(a)@RZ(a*.6)); E.cil(E.grupo(),pasta(E,'moneda','#e0a93a',bri=.8,brt=.93),h,(0,0,0),.030,.0052,.002,capa=3)
def sombrilla(E,x,z,y=2.05,r=.72,incl=8,capa=3):
    M4=T(x,0,z)@RZ(incl); h=E.hueso(M4); mats(E); E.cono(E.grupo(),E.nm['madera'],h,(0,0,0),(0,y,0),.018,.014,0,capa=capa)
    for j in range(8): a=2*math.pi*(j+.5)/8; m=pasta(E,'somb%d'%(j%2),(CORAL,'#f3e6c8')[j%2]); hj=E.hueso(M4@T(0,y,0)@RY(math.degrees(a))); g=E.grupo(); E.cono(g,m,hj,(0,-.015,0),(0,-.25,r*.92),.010,r*.40,.0,ez=.10,capa=capa)
def gafasol(E,cab): h=E.hueso(cab); m=pasta(E,'gsol','#1b1a20',bri=1.,brt=.92); g=E.grupo(); [E.elip(g,m,h,(s*.0395,.119,.120),(.037,.028,.024),.0,capa=3) for s in(1,-1)]; E.cono(g,m,h,(-.01,.128,.139),(.01,.128,.139),.0045,.0045,0,capa=3); [E.cono(g,m,h,(s*.073,.126,.115),(s*.103,.122,.01),.0035,.0035,0,capa=3) for s in(1,-1)]
def zumo(E,M4): h=E.hueso(M4); mats(E); E.cono(E.grupo(),pasta(E,'zumo','#ee9a34',bri=.8,brt=.93),h,(0,0,0),(0,.115,0),.026,.036,0,capa=3); E.cono(E.grupo(),pasta(E,'pajita',CORAL),h,(.006,.05,0),(.032,.185,0),.0045,.0045,0,capa=3)
def ventilador(E,x,z,t,y=.0): mats(E); h=E.hueso(T(x,y,z)); E.cil(E.grupo(),E.nm['blanco'],h,(0,.02,0),.12,.02,.008,capa=3); E.cono(E.grupo(),E.nm['blanco'],h,(0,.02,0),(0,.42,0),.016,.013,0,capa=3); hh=E.hueso(T(x,y+.50,z)@RY(-46 if x>0 else 46)); [E.toro(E.grupo(),E.nm['blanco'],hh,(0,0,0),r,.0055,180,capa=3) for r in(.175,.115,.055)]; [E.elip(E.grupo(),pasta(E,'aspa','#5aa7ad'),E.hueso(T(x,y+.50,z)@RY(-46 if x>0 else 46)@RZ(t*760+120*j)),(0,.085,-.012),(.050,.085,.008),0,capa=3) for j in range(3)]
def pizza(E,x,y,z,f=8): mats(E); h=E.hueso(T(x,y,z)); E.caja(E.grupo(),pasta(E,'carton',CARTON,tex=.10),h,(0,.010,0),(.205,.010,.205),.004,capa=3); g=E.grupo(); E.cil(g,pasta(E,'masa','#d99a4a'),h,(0,.026,0),.180,.010,.008,capa=3); E.cil(E.grupo(),pasta(E,'queso','#f2c24e'),h,(0,.035,0),.158,.006,.004,capa=3); [E.cil(E.grupo(),pasta(E,'pepe','#c2382a'),h,(.105*math.cos(j*1.05+.3)*(1 if j<6 else .1),.042,.105*math.sin(j*1.05+.3)*(1 if j<6 else .1)),.030,.004,.002,capa=3) for j in range(7)]
def cartel(E,k,fn,M4,tam=(.30,.17625),capa=1): mats(E); h=E.hueso(M4); g=E.grupo(); E.caja(g,E.nm['blanco'],h,(0,0,0),(tam[0],tam[1],.006),.003,capa=capa); E.calco(g,h,(0,0,.006),(tam[0]*.98,tam[1]*.98,.01),E.textura('ca'+k,_nt('ca'+k,fn) if not isinstance(fn,np.ndarray) else fn),cara=.6)
# ---- los coches: recortes pintados
_co={}
def recorte(n):
    if n not in _co: _co[n]=cv2.imread('/tmp/claude-0/s/805329790446/scratchpad/mot/out/rec_%s.png'%n,-1)
    return _co[n]
def pega(f,n,x,y,an,giro=0.,op=1.,voltea=False,des=0.,luz_=1.,sy=1.,rueda=None): # x,y = centro de abajo (en 1080x1920); an = ancho
    a=recorte(n)
    if a is None: a=np.zeros((60,100,4),np.uint8); a[...,3]=255; a[...,:3]=(90,120,160)
    if rueda is not None:
        a=a.copy()
        for cx,cy,r in rueda[1]: M=cv2.getRotationMatrix2D((cx,cy),rueda[0],1.); g=cv2.warpAffine(a,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_LINEAR); yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]; k=np.clip((r-np.hypot(xx-cx,yy-cy))/2+.5,0,1)[...,None]; a=np.uint8(a*(1-k)+g*k)
    if voltea: a=a[:,::-1]
    h,w=a.shape[:2]; e=an/w*Q; g=math.radians(giro); M=np.float32([[e*math.cos(g),-e*sy*math.sin(g),0],[e*math.sin(g),e*sy*math.cos(g),0]]); p=M[:,:2]@np.float32([w/2,h]); M[0,2]=x*Q-p[0]; M[1,2]=y*Q-p[1]
    if e<.6: k=max(1,int(1/e)); 
    pm=a.astype(np.float32); pm[...,:3]*=pm[...,3:]/255; r=cv2.warpAffine(cv2.GaussianBlur(pm,(0,0),.35/e) if e<.8 else pm,M,(W,H),flags=cv2.INTER_LINEAR)
    if des>0: k=max(3,int(des*Q)|1); r=cv2.blur(r,(k,1)); r=cv2.blur(r,(k//2|1,1))
    al=r[...,3:]/255*op; return np.clip(f.astype(np.float32)*(1-al)+r[...,:3]*op*luz_,0,255).astype(np.uint8)
def sombra(f,x,y,rx,ry,op=.55): yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=((xx/Q-x)/rx)**2+((yy/Q-y)/ry)**2; k=np.clip(1.25-d,0,1)[...,None]**.8*op; return np.clip(f.astype(np.float32)*(1-k)+np.float32([22,14,12])*k,0,255).astype(np.uint8)
def lluvia(c2,t,n=70,op=1.,sem=0): # rayas de lluvia
    R=random.Random(sem)
    for j in range(n): v=R.uniform(2.1,3.4); x=R.uniform(-60,1240); y=(R.random()*2200+t*v*1100)%2200-160; l=R.uniform(70,170)*v/2.6; c2.drawLine(x-.16*y,y,x-.16*(y+l),y+l,pin('#dff1f2',int(R.uniform(70,170)*op),R.uniform(2.2,5)))
# ---- foto de familia para revisar
def elenco(t,i):
    n=int(t*15); E=Escena(); suelo(E); q=dos(t)
    leo(E,dict(raiz=v3(0,.98,0),boca='sonrisita',mira=(.2,0),parp=.2,cejas=(.3,.1)),sitio=(-.95,0,0),rumbo=12); sara(E,dict(raiz=v3(0,.98,0),boca='sonrisa',mira=(-.2,0),parp=.2,cejas=(.5,0.)),sitio=(-.42,0,.05),rumbo=-10); padre(E,dict(raiz=v3(0,.98,0),boca='seria',cejas=(-.2,.5)),sitio=(.12,0,0)); madre(E,dict(raiz=v3(0,.96,0),boca='sonrisita'),sitio=(.62,0,0),rumbo=-8); primo(E,dict(raiz=v3(0,.98,0),boca='sonrisa'),sitio=(1.10,0,0),rumbo=-14)
    L1=lampara(E,T(-.70,0,.75),1.,1.6); lampara(E,T(-.30,0,.75),0.,1.6); cajac(E,T(.10,0,.80)); cajac(E,T(.55,0,.85),abre=1.); bote(E,T(.95,0,.85)); pizza(E,-.02,0,1.15)
    c=camx(v3(0,1.35,5.0),(0,.92,0),36); f=pinta(E,c,telon('c0',.5,.5,1.1,3.,.8),n,luz=(-.45,.85,.55),contra=(.9,.35,-.4)); f=halo(f,c,L1,300,.5); return final(f,i)
elenco.dur=1.
def elenco2(t,i):
    n=int(t*15); E=Escena(); suelo(E)
    for j in range(8): curr(E,j,dict(raiz=v3(0,.98,0),boca='sonrisa' if j%2 else 'sonrisita',parp=.2),sitio=((j%4-1.5)*.62,0,-.5 if j<4 else .3),rumbo=-6*(j%4-1.5))
    c=camx(v3(0,1.55,5.4),(0,1.0,0),36); return final(pinta(E,c,telon('c0',.5,.5,1.1,3.,.8),n,luz=(-.45,.85,.55),contra=(.9,.35,-.4)),i)
elenco2.dur=1.
