# escena0.py: piezas de decorado (suelo, pesas, banco, jaula…) y composición de cada plano
import sys; sys.path.insert(0,'/home/user/gimnasio/m')
from cuerpo import *
import functools
FG='/tmp/claude-0/s/805329790446/scratchpad/foto/gy/'
def mats(E):
    S=E.material
    S('suelo',luz='#d9c08a',medio='#c4a670',sombra='#2a1c18',hondo='#1a1110',brillo='#ecd9a6',t1=.18,t2=-.2,t3=.34,plumas=0,tex=.10,texf=5.,aniso=1.,rim=0,blando=.06,clase=800)
    S('tarima',luz='#b57f4c',medio='#96633a',sombra='#22130f',hondo='#150b09',brillo='#d9a670',t1=.18,t2=-.2,t3=.34,plumas=0,tex=.20,texf=4.,aniso=.08,rim=0,blando=.06,clase=810)
    S('acero',luz='#cfd6da',medio='#8f9ba3',sombra='#3b454d',hondo='#171c21',brillo='#ffffff',plumas=.3,tex=.07,texf=20,bri=1.,brt=.93,rim=.8,clase=801); S('hierro',luz='#3d434c',medio='#2a2f37',sombra='#15181d',hondo='#0b0c0f',brillo='#8d98a6',plumas=.5,tex=.12,texf=16,bri=.8,brt=.94,rim=.9,clase=802)
    S('rojo',luz='#d8352c',medio='#a8241f',sombra='#560f12',hondo='#2a070a',brillo='#ff8b70',plumas=.6,tex=.10,texf=14,bri=.6,brt=.95,rim=.8,clase=803); S('azul',luz='#2f5fae',medio='#234a8c',sombra='#122650',hondo='#0a1430',brillo='#86aef0',plumas=.6,tex=.10,texf=14,bri=.6,brt=.95,rim=.8,clase=804)
    S('amar',luz='#eab23a',medio='#c98a26',sombra='#6b4313',hondo='#2f1c09',brillo='#ffe59a',plumas=.5,tex=.10,texf=14,bri=.5,brt=.95,rim=.8,clase=805); S('madera',luz='#a8683c',medio='#84492a',sombra='#43210f',hondo='#1f0e07',brillo='#d9a06c',plumas=.7,tex=.22,texf=8,aniso=.15,rim=.6,clase=806)
    S('blanco',luz='#f4ecda',medio='#d9cbb2',sombra='#7b6a5c',hondo='#3a2f2a',brillo='#ffffff',plumas=.4,tex=.06,texf=14,rim=.6,clase=807); S('pared',luz='#2f5a5e',medio='#22454a',sombra='#142c31',hondo='#0c1a1e',plumas=0,tex=.16,texf=3.,rim=0,clase=808); S('negro',luz='#23252b',medio='#17191e',sombra='#0d0e11',hondo='#08080a',brillo='#6d7684',plumas=.4,tex=.1,texf=18,bri=.6,brt=.95,rim=.7,clase=809)
    return S
def suelo(E,y=0.,m='suelo',solo=0,s=30.): mats(E); return E.plano(E.nm[m],T(0,y,0),s,s,1,solo)
def muro(E,z=-2.,m='pared',alto=4.,ancho=6.,x=0.,y=0.,giro=0.): mats(E); return E.plano(E.nm[m],T(x,y+alto/2,z)@RY(giro)@RX(90),ancho/2,alto/2) # normal hacia +z
def disco(E,h,x,R,m,gr=.022,capa=3): # disco de barra, eje x
    g=E.grupo(); M=E.nm; E.cil(g,M[m],h,(x,0,0),R,gr,.008,rot=RZ(90),capa=capa); E.cil(g,M['negro'],h,(x,0,0),R*.80,gr*1.18,.004,rot=RZ(90),capa=capa); E.cil(g,M[m],h,(x,0,0),R*.55,gr*1.30,.004,rot=RZ(90),capa=capa); g=E.grupo(); E.cil(g,M['acero'],h,(x,0,0),R*.17,gr*1.6,.004,rot=RZ(90),capa=capa)
def barra(E,centro,discos=(('rojo',.225),),largo=.98,rot=None,capa=3,comba=0.): # barra olímpica: eje x
    S=mats(E); M=E.nm; h=E.hueso(T(*centro)@(np.eye(4) if rot is None else rot)); g=E.grupo()
    if comba:
        N=7; pt=[(x,-comba*.35*(x/.62)**2,0) for x in np.linspace(-.62,.62,2*N+1)]; [E.cono(g,M['acero'],h,pt[i],pt[i+1],.0135,.0135,.004,capa=capa) for i in range(2*N)]; hs=[E.hueso(E.H[h]@T(s*.62,-comba*.35,0)@RZ(-s*math.degrees(math.atan(comba*.70/.62)))) for s in(1,-1)]
    else: E.cono(g,M['acero'],h,(-.62,0,0),(.62,0,0),.0135,.0135,0,capa=capa); hs=[E.hueso(E.H[h]@T(s*.62,0,0)) for s in(1,-1)]
    for s,q in zip((1,-1),hs):
        g=E.grupo(); E.cil(g,M['acero'],q,(s*.17,0,0),.025,.19,.004,rot=RZ(90),capa=capa); E.cil(g,M['acero'],q,(s*.0,0,0),.036,.014,.004,rot=RZ(90),capa=capa); x=.045
        for m,R in discos: disco(E,q,s*x,R,m,capa=capa); x+=.052
        g=E.grupo(); E.cil(g,M['negro'],q,(s*(x-.004),0,0),.040,.012,.004,rot=RZ(90),capa=capa)
    return h
def mancuerna(E,M4,m='hierro',R=.062,capa=3): h=E.hueso(M4); g=E.grupo(); M=E.nm; mats(E); E.cil(g,E.nm['acero'],h,(0,0,0),.0145,.075,.002,rot=RZ(90),capa=capa); [E.cil(E.grupo(),E.nm[m],h,(s*.105,0,0),R,.042,.012,rot=RZ(90),capa=capa) for s in(1,-1)]; return h
def banco(E,M4,capa=3): S=mats(E); h=E.hueso(M4); M=E.nm; E.caja(E.grupo(),M['negro'],h,(0,.42,0),(.14,.040,.56),.03,capa=capa); g=E.grupo(); [E.caja(g,M['hierro'],h,(0,.20,z),(.030,.20,.030),.008,capa=capa) for z in(-.36,.40)]; [E.caja(g,M['hierro'],h,(0,.025,z),(.24,.025,.030),.008,capa=capa) for z in(-.36,.40)]; return h
def jaula(E,M4,capa=1): S=mats(E); h=E.hueso(M4); M=E.nm; g=E.grupo(); [E.caja(g,M['hierro'],h,(sx*.60,1.15,z),(.035,1.15,.035),.006,capa=capa) for sx in(1,-1) for z in(-.0,-.75)]; [E.caja(g,M['hierro'],h,(0,y,-.75),(.60,.035,.030),.006,capa=capa) for y in(2.26,.10)]; [E.caja(g,M['hierro'],h,(sx*.60,2.26,-.375),(.035,.035,.40),.006,capa=capa) for sx in(1,-1)]; return h
@functools.lru_cache(8)
def fondo(n,des=0.,W=1300): # fondo pintado, algo desenfocado, con margen para mover la cámara
    a=cv2.imread(FG+n+'.png'); a=cv2.imread(FG+'c0.png') if a is None else a; H=round(a.shape[0]*W/a.shape[1]); a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC); return cv2.GaussianBlur(a,(0,0),des) if des else a
def encuadra(a,cx=.5,cy=.5,z=1.,W=1080,H=1920,rot=0.):
    e=max(W/a.shape[1],H/a.shape[0])*z; c,s=math.cos(math.radians(rot))*e,math.sin(math.radians(rot))*e; x,y=cx*a.shape[1],cy*a.shape[0]; return cv2.warpAffine(a,np.float32([[c,-s,W/2-c*x+s*y],[s,c,H/2-s*x-c*y]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
_R=np.random.default_rng(5); _G=[cv2.GaussianBlur(_R.normal(0,1,(1984,1144)).astype(np.float32),(0,0),.75) for _ in range(4)]; _PP=cv2.resize(cv2.GaussianBlur(_R.normal(0,1,(960,540)).astype(np.float32),(0,0),1.5),(1080,1920)); _PP/=_PP.std(); _y,_x=np.mgrid[0:1920,0:1080].astype(np.float32); _V=1-.42*np.clip(((_x/1080-.5)**2*1.5+(_y/1920-.5)**2*1.05)*2-.10,0,1)**1.15
def acaba(f,n=0,gr=3.0,vi=1.,resp=.10,tono=None): # papel, grano, resplandor y viñeta
    f=f.astype(np.float32)
    if resp: q=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA); q=cv2.GaussianBlur(np.clip(q-120,0,255),(0,0),9); f=f+cv2.resize(q,(1080,1920),interpolation=cv2.INTER_LINEAR)*resp*2.2
    if tono is not None: f=f*np.float32(tono)
    k=n//2%4; i,j=(n//2*37)%60,(n//2*53)%60; z=_G[k][i:i+1920,j:j+1080]/_G[k].std()*gr+_PP*1.5; return np.clip(f*(1-(1-_V[...,None])*vi)+z[...,None],0,255).astype(np.uint8)
