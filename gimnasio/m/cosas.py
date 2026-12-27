# cosas.py: objetos y gente nueva de la historia (colegio, abuela, médica, dependiente, el viejo del gym)
from moda import *
from e4 import comida,plato,muslo,mesa,movil
from cuerpo import tela
def pasta(E,n,c,**k): # material sencillo a partir de un color
    from cuerpo import mezcla
    d=dict(luz=mezcla(c,'#fff2d8',.22),medio=c,sombra=mezcla(c,'#0c0a14',.55),hondo=mezcla(c,'#060408',.82),brillo='#ffffff',plumas=.35,tex=.07,rim=.7,clase=930+sum(map(ord,n))%60); d.update(k); return E.material('p_'+n,**d)
def silla(E,M4,capa=1,m='madera'):
    mats(E); h=E.hueso(M4); M=E.nm[m]; g=E.grupo(); E.caja(g,M,h,(0,.46,0),(.20,.022,.19),.012,capa=capa)
    for x in(1,-1): E.caja(E.grupo(),M,h,(x*.18,.23,.16),(.018,.23,.018),.006,capa=capa); E.caja(E.grupo(),M,h,(x*.18,.50,-.18),(.018,.50,.016),.006,capa=capa)
    [E.caja(E.grupo(),M,h,(0,y,-.18),(.18,.040,.012),.012,capa=capa) for y in(.92,.74)]
def gorrof(E,cab,c='#f2b632',c2='#cf2f2b',al=.24): # gorro de cumpleaños sobre la cabeza
    h=E.hueso(cab@T(.012,.315,-.012)@RZ(-7)); a=pasta(E,'gf'+c,c); b=pasta(E,'gf'+c2,c2); g=E.grupo(); E.cono(g,a,h,(0,-.02,0),(0,al,0),.078,.004,0,capa=3)
    for y in(.05,.115): r=.078*(1-(y+.02)/(al+.02))+.002; E.toro(E.grupo(),b,h,(0,y,0),r,.0075,180,rot=RX(90),capa=3)
    E.elip(E.grupo(),b,h,(0,al+.012,0),(.024,.024,.024),0,capa=3)
def gafas(E,cab,c='#2a2224'):
    h=E.hueso(cab); m=pasta(E,'gaf'+c,c); g=E.grupo(); [E.toro(g,m,h,(s*.0395,.118,.136),.0345,.0022,180,capa=3) for s in(1,-1)]; E.cono(g,m,h,(-.007,.124,.139),(.007,.124,.139),.0022,.0022,0,capa=3); [E.cono(g,m,h,(s*.073,.122,.132),(s*.103,.122,.02),.0022,.0022,0,capa=3) for s in(1,-1)]
def tarta(E,x,y,z,velas=5,t=0.,capa=3,mord=0): # tarta de dos pisos con velas encendidas
    comida(E); M=E.nm; ro_=pasta(E,'glaseado','#e2799c',bri=.8,brt=.94); bi=pasta(E,'bizcocho','#d79a56'); cr=pasta(E,'crema','#f7e6c4'); g=E.grupo(); E.cil(E.grupo(),M['loza'],0,(x,y+.008,z),.20,.008,.006,capa=capa)
    E.cil(E.grupo(),bi,0,(x,y+.055,z),.155,.042,.012,capa=capa); g=E.grupo(); E.cil(g,ro_,0,(x,y+.100,z),.160,.016,.012,.01,capa=capa); [E.elip(g,ro_,0,(x+.153*math.cos(a),y+.086-.014*(k%3),z+.153*math.sin(a)),(.020,.028+.006*(k%2),.014),.010,capa=capa) for k,a in enumerate(np.linspace(0,2*math.pi,15)[:-1])]
    E.cil(E.grupo(),bi,0,(x,y+.140,z),.100,.030,.010,capa=capa); g=E.grupo(); E.cil(g,cr,0,(x,y+.172,z),.104,.012,.010,.01,capa=capa); [E.elip(g,cr,0,(x+.098*math.cos(a),y+.160,z+.098*math.sin(a)),(.014,.020,.012),.010,capa=capa) for a in np.linspace(.2,2*math.pi+.2,11)[:-1]]
    for k in range(velas):
        a=2*math.pi*k/velas+.4; vx,vz=x+.058*math.cos(a),z+.058*math.sin(a); E.cil(E.grupo(),pasta(E,'vela%d'%(k%3),('#5ec2e8','#f2b632','#cf2f2b')[k%3]),0,(vx,y+.212,vz),.0062,.030,.002,capa=capa)
        ll=E.material('llama',luz='#ffd94a',medio='#ffb62e',sombra='#ff8a1e',hondo='#e8542c',brillo='#fff6c8',plumas=0,tex=0,rim=0,emite=1.,clase=931); f=.8+.25*math.sin(t*23+k*2); E.elip(E.grupo(),ll,0,(vx+.002*math.sin(t*17+k),y+.262+.004*f,vz),(.0085,.0185*f,.0085),0,capa=capa)
def flores(E,M4,mu=0.): # ramo envuelto en papel; mu: lo mustio que está
    h=E.hueso(M4); pa=pasta(E,'papel','#e9d9b6'); ve=pasta(E,'tallo','#4f7f3a'); g=E.grupo(); E.cono(g,pa,h,(0,-.09,0),(0,.115,0),.018,.078,0,capa=3); E.corte(g,pa,h,(0,.105,0),RX(9),capa=3); E.toro(E.grupo(),pasta(E,'lazo','#cf2f2b'),h,(0,-.005,0),.044,.0085,180,rot=RX(90),capa=3)
    for k,(x,z,c) in enumerate(((0,.02,'#d8352c'),(.055,-.01,'#e2799c'),(-.055,-.01,'#e2799c'),(.030,.055,'#d8352c'),(-.034,.052,'#f2b632'),(.0,-.05,'#d8352c'))):
        a=mu*(70+14*(k%3)); s=1 if x>=0 else -1; B=T(x*.8,.10,z*.8)@RZ(-s*a)@RX(a*.4*(z>0)); q=(B@np.r_[x*.25,.095,z*.25,1])[:3]; E.cono(E.grupo(),ve,h,(x*.7,.06,z*.7),q,.006,.005,0,capa=3); m=pasta(E,'flor'+c,c); g=E.grupo(); R=.031*(1-.18*mu)
        for j in range(6): b=2*math.pi*j/6; E.elip(g,m,h,q+(B[:3,:3]@v3(R*.62*math.cos(b),.004,R*.62*math.sin(b))),(R*.62,R*.50,R*.62),.004,mus=70+j,de=.9,capa=3)
        E.elip(E.grupo(),pasta(E,'polen','#ffd35a'),h,q+B[:3,:3]@v3(0,R*.52,0),(R*.42,R*.32,R*.42),0,capa=3)
def globo(E,x,y,z,c,r=.15,des=0.,capa=1):
    m=pasta(E,'globo'+c,c,bri=1.,brt=.93); k=1-.45*des; E.elip(E.grupo(),m,0,(x,y,z),(r*k,r*1.2*k,r*k),0,capa=capa); E.cono(E.grupo(),m,0,(x,y-r*1.2*k-.012,z),(x,y-r*1.17*k,z),.018,.006,0,capa=capa); P=[(x+.02*math.sin(j*1.7+x*9),y-r*1.2*k-.012-j*.11,z) for j in range(7)]; [E.cono(E.grupo(),E.nm['negro'],0,P[j],P[j+1],.0022,.0022,0,capa=capa) for j in range(6)]
def camiseta(E,M4,col=ONIX,z=1.,lc=AZGS,rib=AZGS,capa=3,percha=True,vu=0.,lg=None): # la camiseta de la marca, colgada; vu: vuelo de abajo; lg: otro dibujo
    from cuerpo import mezcla
    mats(E); mt=tela(E.material,col); h=E.hueso(M4); g=E.grupo(); A=dict(capa=capa); E.caja(g,mt,h,(0,.06*z,0),(.232*z,.225*z,.034*z),.032*z,.03*z,tx=.06,**A); E.caja(g,mt,h,(.006*vu,-.20*z,.02*vu),(.205*z,.125*z,.036*z),.032*z,.06*z,rot=RX(vu*14),tx=-.10,**A)
    for s in(1,-1): E.caja(g,mt,h,(s*.262*z,.185*z,0),(.112*z,.090*z,.028*z),.026*z,.035*z,rot=RZ(s*-40),mus=420+s,de=.6,**A)
    E.cil(g,mt,h,(0,.330*z,.02*z),.088*z,.20*z,.004,.006,rot=RX(90),op=1,**A)
    mr=E.material('ribc'+rib,luz=rib,medio=mezcla(rib,'#103040',.2),sombra=mezcla(rib,'#081820',.5),hondo='#081820',plumas=.2,tex=.04,rim=.6,clase=919); E.toro(E.grupo(),mr,h,(0,.330*z,.018*z),.090*z,.0088*z,72,rot=RZ(180),**A)
    E.calco(g,h,(0,.085*z,.034*z),(.070*z,.070*z,.08*z),E.textura(*(lg or ('gs'+lc,gs(lc)))),cara=.12)
    if percha: gp=E.grupo(); M=E.nm['acero']; [E.cono(gp,M,h,(0,.345*z,-.01),(s*.19*z,.262*z,-.01),.006*z,.006*z,0,**A) for s in(1,-1)]; E.cono(gp,M,h,(0,.345*z,-.01),(0,.385*z,-.01),.0045*z,.0045*z,0,**A); E.toro(gp,M,h,(.0,.408*z,-.01),.022*z,.0045*z,120,rot=RZ(-40),**A)
def nota(E,M4,s,tam=(.13,.085),col='#f4e2a0',f='caveat',capa=1): # papel escrito a mano
    h=E.hueso(M4); g=E.grupo(); E.caja(g,pasta(E,'nota'+col,col,plumas=.1,tex=.03),h,(0,0,0),(tam[0],tam[1],.004),.003,capa=capa)
    def d(c): fo=fuente(f,150); L=s.split('\n'); [c.drawString(x,256-fo.measureText(x)/2,170-75*(len(L)-1)+150*k,fo,pin('#2a1a16')) for k,x in enumerate(L)]
    E.calco(g,h,(0,0,.004),(tam[0]*.96,tam[0]*.96*300/512,.01),E.textura('nota'+s,_nt(s,d)),cara=.6)
_n={}
def _nt(k,d):
    if k not in _n: _n[k]=tx(512,300,d)
    return _n[k]
def martillo(E,M4): h=E.hueso(M4); mats(E); E.cono(E.grupo(),E.nm['madera'],h,(0,-.05,0),(0,.23,0),.014,.012,0,capa=3); g=E.grupo(); E.cil(g,E.nm['acero'],h,(.01,.235,0),.024,.052,.006,rot=RZ(90),capa=3); E.caja(g,E.nm['acero'],h,(-.055,.235,0),(.030,.016,.016),.006,.01,capa=3)
def banquillo(E,z=0.,y=.44,x=0.,an=1.4): mats(E); E.caja(E.grupo(),E.nm['madera'],0,(x,y-.025,z),(an,.025,.17),.008,capa=3); [E.caja(E.grupo(),E.nm['hierro'],0,(x+s*.78,(y-.05)/2,z),(.03,(y-.05)/2,.12),.006,capa=3) for s in(1,-1)]
def camilla(E,z=0.,y=.62): mats(E); a=pasta(E,'camilla','#3f8f94'); E.caja(E.grupo(),a,0,(0,y-.05,z),(.92,.05,.33),.03,capa=3); E.caja(E.grupo(),E.nm['blanco'],0,(0,y+.004,z+.02),(.36,.006,.325),.004,capa=3); [E.caja(E.grupo(),E.nm['acero'],0,(sx*.74,(y-.1)/2,z+sz*.24),(.022,(y-.1)/2,.022),.006,capa=3) for sx in(1,-1) for sz in(1,-1)]; E.caja(E.grupo(),E.nm['acero'],0,(0,.20,z+.24),(.74,.016,.016),.006,capa=3)
def papelito(k,f,w=384,h=512): return _nt(k,f) if (w,h)==(512,300) else _n.setdefault(k,tx(w,h,f))
def tablilla(E,M4,hoja_=None,k='hoja'): h=E.hueso(M4); mats(E); g=E.grupo(); E.caja(g,E.nm['madera'],h,(0,0,0),(.105,.145,.006),.008,capa=3); g=E.grupo(); E.caja(g,E.nm['blanco'],h,(0,-.006,.007),(.092,.124,.003),.002,capa=3); E.caja(E.grupo(),E.nm['acero'],h,(0,.135,.010),(.035,.012,.008),.004,capa=3); E.calco(g,h,(0,-.006,.010),(.088,.117,.01),E.textura(k,papelito(k,hoja_)),cara=.6) if hoja_ else None
# ---- gente
PIELES.setdefault('viejo',dict(luz='#e39a6c',medio='#c4744a',sombra='#7e4030',hondo='#3a1712',brillo='#f8c79c'))
KID=[dict(ropa=dict(sup='camiseta',csup='#c4302b',manga=.5,inf='#2b3346',zap='#e8e4da'),piel='oscura',pelo='cepillo',cpelo='#120e10',nombre='k0'),dict(ropa=dict(sup='camiseta',csup='#e0a63a',manga=.5,inf='#3d5a6b',zap='#c9c4b8'),piel='clara',pelo='nina',cpelo='#7a3b1c',nombre='k1'),dict(ropa=dict(sup='camiseta',csup='#2f7f77',manga=.5,inf='#4a3a30',zap='#d8d2c4'),piel='oliva',pelo='tupe',cpelo='#2a1a12',nombre='k2'),dict(ropa=dict(sup='camiseta',csup='#d9cfb8',manga=.5,inf='#5a3a4a',zap='#8a5a3a'),piel='clara',pelo='cepillo',cpelo='#c98a3a',nombre='k3')]
FK=dict(gordo=0.,mus=0.,defi=0.,cuello=.8,cabezon=1.32,nin=1.)
def crio(E,i,d,sitio,rumbo=0.,z=.64,**k): a=KID[i]; q=dict(FK); q.update(d); return nino(E,z,(sitio[0],0,sitio[2]),lambda:actor(E,q,a['ropa'],piel=a['piel'],pelo=a['pelo'],cpelo=a['cpelo'],nombre=a['nombre'],sitio=sitio,rumbo=rumbo,**k))
RN=dict(sup='camiseta',csup='#5f86a6',manga=.5,inf='#3a4152',zap='#e8e4da') # él de pequeño
def el_nino(E,d,sitio=(0,0,0),rumbo=0.,z=.64,o=None,extra=None,ropa=None,**k): # nuestro protagonista con diez años
    q=dict(gordo=1.,mus=0.,defi=0.,cabezon=1.26,cuello=.8,nin=1.); q.update(d)
    def f():
        w=actor(E,q,ropa or RN,sitio=sitio,rumbo=rumbo,nombre='hn',**k)
        if extra: extra(w)
        return w
    return nino(E,z,o if o is not None else (sitio[0],0,sitio[2]),f)
def abuela(E,d,**k): q=dict(gordo=.42,mus=.0,defi=0.,cuello=.72,fem=.55,alto=1.); q.update(d); w=actor(E,q,dict(sup='camiseta',csup='#9a5a78',larga='#9a5a78',manga=.6,inf=None,falda='#4c4668',faldal=-.44,faldav=.25,zap='#5a3a2c',suela='#3a2a22',acento='#7a4a3a'),piel='clara',pelo='mono',cpelo='#d6d0c6',nombre='abu',**k); return w
def viejo(E,d,**k): q=dict(gordo=.05,mus=.78,defi=.55,cuello=.95,barba=1.); q.update(d); return actor(E,q,dict(sup='tirantes',csup='#5a5f58',inf='#2b2d33',zap='#3a3a3a',suela='#cfc8b8',acento='#5a5a58',largo=.8),piel='viejo',pelo='cepillo',cpelo='#d9d5cc',nombre='vi',**k)
def medica(E,d,**k): q=dict(fem=.75,mus=.05,defi=0.,gordo=0.); q.update(d); w=actor(E,q,dict(sup='camiseta',csup='#eef0ec',larga='#eef0ec',manga=.6,bata='#eef0ec',inf=None,pantalon='#4c7f86',zap='#e8e4da'),piel='oliva',pelo='mono',cpelo='#2a1812',nombre='med',**k); return w
def crush(E,d,**k): q=dict(fem=1.,mus=.04,defi=0.,gordo=0.,cuello=.98); q.update(d); return actor(E,q,dict(sup='camiseta',csup='#d8a23a',manga=.35,falda='#d8a23a',faldal=-.36,faldav=.22,inf=None,zap='#5a2f2a',suela='#2a1a18',acento='#5a2f2a'),piel='oliva',pelo='melena',cpelo='#2b1610',nombre='cr',**k)
def dependiente(E,d,**k): q=dict(gordo=0.,mus=.42,defi=.2); q.update(d); return actor(E,q,marca(dict(sup='camiseta',csup='#1d1f24',manga=.45,inf=None,pantalon='#2b2e35',zap='#e8e4da')),piel='oscura',pelo='tupe',cpelo='#120e10',nombre='dep',**k)
