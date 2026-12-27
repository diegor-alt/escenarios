import numpy as np,math
from motor import cr,mira,suave
def base(ro,ta,roll,foc,T,cur,estela): u,v,w=mira(np.array(ro,float),ta,roll); return dict(ro=ro,cam=np.stack([u,v,w]).ravel(),foc=foc,T=T,cur=cur,tr=estela)
def rastro(f,t,dt=.035,n=28,t0=-9): a=np.zeros((n,4)); 
def rastro(f,t,dt=.035,n=28,t0=-9.):
    a=np.zeros((n,4))
    for i in range(n): q=t-i*dt; a[i,:3]=f(q); a[i,3]=max(0,(1-i/(n-1)))*(q>t0)
    return a
# ---- ciudad (6.6 s)
CZ=[(-.6,(0,420,-150)),(0,(0,330,-120)),(.7,(-6,225,-60)),(1.35,(-3,92,10)),(1.9,(1,26,70)),(2.5,(2,9,140)),(3.3,(-3,7,235)),(4.1,(3.5,9,330)),(4.8,(-2,14,415)),(5.4,(0,60,480)),(6.0,(0,170,520)),(6.7,(0,262,548)),(7.4,(0,290,580))]
def ccur(t): p=cr(CZ,min(t+.42,7.3)); k=suave((t-1.6)/.6)*(1-suave((t-4.7)/.6)); return p+np.array([k*3.4*math.sin(t*4.2),k*(1.0+1.6*math.sin(t*3.1+1)),14+0*k])
def ciudad(t):
    ro=cr(CZ,t); c=ccur(t); a=cr(CZ,min(t+.30,7.35)); b=suave((t-5.0)/.9); ta=a*(1-b)+(ro+np.array([0,14-40*suave((t-5.7)/.7),60]))*b; ta=ta*.62+c*.38*(1-b)+ta*.38*b if True else ta
    h_=math.hypot(ta[0]-ro[0],ta[2]-ro[2]); q_=(ta[1]-ro[1])/max(h_,1e-3); ta=np.array([ta[0],ro[1]+h_*(q_ if q_<.35 else .35+.42*math.tanh((q_-.35)/.8)),ta[2]])
    k=suave((t-2)/.5)*(1-suave((t-4.9)/.5)); return base(ro,ta,k*.42*math.sin(t*4.2-.7),1.05+.2*b,t+40,(*c,suave((t-.25)/.5)),rastro(ccur,t))
# ---- valle (7.4 s): verano, otoño, nieve, lava
xr=lambda z:26*math.sin(z*.0105)+13*math.sin(z*.023+1.3)
VZ=lambda t:-40+58*t+1.6*t*t
def vcur(t): z=VZ(t)+30+5*math.sin(t*1.3); k=1; return np.array([xr(z)+5.5*math.sin(t*2.7),5.2+2.6*math.sin(t*2.1+.6),z])
FR=[1.9,3.7,5.4]
def valle(t):
    z=VZ(t); y=9.5+3.5*math.sin(t*1.1+.5)+16*(1-suave(t/1.1)); ro=np.array([xr(z)*.82+3*math.sin(t*.9),y,z]); zz=z+46; c=vcur(t); ta=np.array([xr(zz)*.9,8.5+3*math.sin(t*.8),zz])*.7+c*.3; d=base(ro,ta,.20*math.sin(t*1.5),1.0,t+20,(*c,1),rastro(vcur,t,.03)); fr=np.zeros((3,4))
    for i,q in enumerate(FR):
        a=t-q
        if a>0: p=vcur(q); fr[i]=(p[0],p[2]+10,3+150*a**1.7+18*a,1-suave((a-1.0)/.5))
        else: fr[i]=(0,0,-1e4,0)
    d['fr']=fr; return d
ESC=dict(ciudad=(ciudad,'ciudad',6.6),valle=(valle,'valle',7.4))
# ---- dragón
N=64; LON=62.
def perfil(s): # radio a lo largo del cuerpo
    s=np.asarray(s,float); return 1.62*np.interp(s,[0,2.5,6,14,26,40,52,59,62],[.92,.80,.80,.98,1.0,.74,.40,.16,.05])
def dragon(cam_t,paso,T,jaw=.25,olas=1.,mira_a=None):
    global LON
    # paso(t): trayectoria de la cabeza; el cuerpo sigue su camino
    ts=cam_t-np.arange(0,16,.02); q=np.array([paso(x) for x in ts]); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]); s=np.linspace(0,LON,N); C=np.stack([np.interp(s+2.2,L,q[:,i]) for i in range(3)],1)
    tg=-np.gradient(C,axis=0); tg/=np.linalg.norm(tg,axis=1)[:,None]; U=np.zeros((N,3)); u=np.array([0,1.,0])
    for i in range(N-1,-1,-1): u=u*.86+np.array([0,1.,0])*.14; u-=tg[i]*u.dot(tg[i]); u/=np.linalg.norm(u); U[i]=u
    S=np.cross(U,tg); w=np.sin(s*.42+T*3.2)*np.clip(s/12,0,1)*.75*olas; C=C+S*w[:,None]+U*(np.cos(s*.33+T*2.6)*np.clip(s/14,0,1)*.4*olas)[:,None]
    d=dict(cu=np.c_[C,perfil(s)],up=np.c_[U,s*0],LON=LON,jaw=jaw); g=[]
    for k in range(16): a=C[k*4:min(k*4+5,N)]; m=(a.max(0)+a.min(0))/2; g.append((*m,np.linalg.norm(a-m,axis=1).max()+perfil(s[k*4:min(k*4+5,N)]).max()))
    d['gr']=np.array(g); f=C[0]-C[3]; f/=np.linalg.norm(f)
    if mira_a is not None: e=np.array(mira_a[0],float)-C[0]; e/=np.linalg.norm(e); f=f*(1-mira_a[1])+e*mira_a[1]; f/=np.linalg.norm(f)
    u=U[0]-f*U[0].dot(f); u/=np.linalg.norm(u); x=np.cross(u,f); hp=C[0]+f*1.2; d['hp']=hp; HF=np.stack([x,u,f],1); d['hf']=HF.T.ravel()  # columnas x,u,f
    W=[]
    for sg in(-1,1):
        p=hp+HF@np.array([sg*.74,.17,4.26]); v=HF@np.array([sg*1.,.25,.35])
        for i in range(10): k=i/9; W.append((*(hp+HF@np.array([sg*(.74+3.4*math.sin(k*2.2)+.35*math.sin(T*3.1+k*5+sg)),.17+1.2*math.sin(k*3.4)+.45*math.sin(T*2.7-k*6+sg*.7)*k,4.26+1.4*math.sin(k*2.)-10*k*k])),.075*(1-k)+.010))
    d['wk']=np.array(W); G=[];B=[]
    for k,(i,sg) in enumerate(((13,-1),(13,1),(35,-1),(35,1))):
        c,t_,u_=C[i],tg[i],U[i]; x_=np.cross(u_,t_)*sg; r=perfil(s[i]); ph=math.sin(T*2.4+k*1.9); a=c+x_*r*.75-u_*r*.35; e=a+x_*1.5-u_*(1.2+.3*ph)-t_*(1.5+.5*ph); m=e-u_*1.5+t_*(1.7+.6*ph)+x_*.25; G+=[(*a,.72),(*e,.40),(*e,.40),(*m,.27)]
        for j in range(4): q_=(j-1.1)*.62 if j<3 else 2.6; dr=(t_*math.cos(q_)+x_*math.sin(q_)); dr=dr*.85-u_*.5; n_=m+dr*(1.15 if j<3 else .8); G+=[(*m,.17),(*n_,.02)]
        z=np.array([a,e,m]); o_=z.mean(0); B.append((*o_,np.linalg.norm(z-o_,axis=1).max()+1.6))
    d['lg']=np.array(G); d['lb']=np.array(B); return d
def helice(t): a=t*.80; return np.array([7.2*math.sin(a),t*3.4,7.2*math.cos(a)])
NADA=(0,-9e3,0,0)
def pose(t):
    T=t+30; d=dragon(T,helice,T,.30+.12*math.sin(t*1.7)); c=d['hp']; ct=np.array([0,c[1]-6.5,0]); a=T*.80+1.15+.25*math.sin(t*.7); ro=ct+np.array([math.sin(a)*27,5.0,math.cos(a)*27]); e=base(ro,ct+np.array([0,-1.0,0]),0,1.55,T,NADA,np.zeros((28,4))); e.update(d); e['HAY']=1; e['NT']=ct[1]-34; return e
ESC['pose']=(pose,'dragon+nubes+vuelo',10)

def cara(t):
    T=33+t*3; d=dragon(T,helice,T,.42); hp=d['hp']; H=np.array(d['hf']).reshape(3,3); ro=hp+H.T@np.array([[8.,2.2,11.],[3.,1.,13],[14,3,2.],[-6,-1.5,12]][int(t)%4]); e=base(ro,hp+H.T@np.array([0,.2,.8]),0,1.5,T,NADA,np.zeros((28,4))); e.update(d); e['HAY']=1; e['NT']=hp[1]-34; return e
ESC['cara']=(cara,'dragon+nubes+vuelo',4)
import cv2
def cod():
    s=open('sh/dragon.glsl').read().split('\n')+open('sh/nubes.glsl').read().split('\n'); L=[]
    for l in s:
        for i in range(0,len(l),84): L.append(l[i:i+84])
    from PIL import Image,ImageDraw,ImageFont; f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',23); im=Image.new('L',(128*14,64*25)); d=ImageDraw.Draw(im)
    for r in range(64):
        tx=(' '*((r*7)%9)+L[(r*3)%len(L)])[:128].ljust(128)
        if len(tx.strip())<80: tx=(tx.rstrip()+'  '+L[(r*5+11)%len(L)])[:128]
        for c,ch in enumerate(tx): d.text((c*14,r*25-1),ch,font=f,fill=255)
    return (np.asarray(im,np.float32)/255)[...,None]
def prep(m,n):
    if 'tcod' in m.p: m.tex('tcod',np.repeat(cod(),4,2),1)
def est(t): e=pose((t%12)*.35+1.2); e['EST']=int(t)%12+1; return e
ESC['est']=(est,'dragon+nubes+estilos',12)
# ---- tormenta (6 s)
MZ=[(-.5,(14,13,2)),(0,(12,13,10)),(1.2,(-8,14,38)),(2.4,(-28,17,72)),(3.4,(-34,30,112)),(4.3,(-24,52,134)),(5.2,(-6,100,128)),(6.4,(0,190,130))]
def mcur(t): 
    a=t*1.9+.4; e=suave((t-3.2)/1.4); r=26*(1-suave((t-2.0)/1.4))+7; b=cr(MZ,min(t+.75,6.3)); c=np.array([r*math.sin(a+3),16+26*suave((t-1.2)/1.8)+4*math.sin(t*3),130-r*math.cos(a+3)*1.]); k=suave(t/1.6); return (b+np.array([5*math.sin(t*3),1.5,18]))*(1-k)+(c+np.array([0,150*e*e,0]))*k
RAY=[(.35,-.38),(1.55,.50),(2.9,.30),(4.35,-.2)]
def rayoF(t):
    v=0;x=0
    for a,b in RAY:
        d=t-a
        if 0<=d<.6: q=math.exp(-d*9)*(1 if d<.07 or d>.12 else .15); v,x=max(v,q),b
    return v,x
def tormenta(t):
    ro=cr(MZ,t); f=np.array([0,30,130.]); u=suave((t-3.7)/1.0); c=mcur(t); ta=(f*.62+c*.38)*(1-u)+(ro+np.array([0,40,12]))*u; ta=ta+np.array([0,-9*(1-suave(t/2)),0]); v,x=rayoF(t); d=base(ro,ta,.16*math.sin(t*1.7)-.10,1.25,t+50,(*c,1),rastro(mcur,t,.034)); d.update(RAYO=v,RX=x,GIRO=t*1.5+2.4,LAMP=suave((t-1.9)/.35),P0=suave((t-4.9)/.8)); return d
ESC['tormenta']=(tormenta,'mar',6.0)
# ---- título
TX=("Claude","Opus 5.6"); FT='/tmp/claude-0/s/805329790446/scratchpad/regalo/n/node_modules/@fontsource/source-serif-4/files/source-serif-4-latin-600-normal.woff2'
_t={}
def texto():
    if _t: return _t
    from PIL import Image,ImageDraw,ImageFont; W,H=2720,1360; im=Image.new('L',(W,H)); d=ImageDraw.Draw(im); f=ImageFont.truetype(FT,560); X=[]
    for l,(s,yb) in enumerate(zip(TX,(560,1240))):
        w=d.textlength(s,font=f); x0=(W-w)/2-(0 if l==0 else 60); d.text((x0,yb),s,font=f,fill=255,anchor='ls'); X.append([(x0+d.textlength(s[:i],font=f))/W*6.8-3.4 for i in range(len(s)+1)])
    a=np.asarray(im)>127; k=6.8/W; D=(cv2.distanceTransform((~a).astype(np.uint8),2,5)-cv2.distanceTransform(a.astype(np.uint8),2,5))*k; D=cv2.resize(D,(W//2,H//2),interpolation=3); _t.update(sd=D[...,None].astype(np.float32),x=X); return _t
def prep(m,n):
    if 'tcod' in m.p: m.tex('tcod',np.repeat(cod(),4,2),1)
    if 'tsd' in m.p: m.tex('tsd',np.repeat(texto()['sd'],4,2),2)
def escrito(n): # n letras escritas (con decimales): límites y sitio del cursor
    X=texto()['x']; a,b=len(TX[0]),len(TX[1]); n=max(0,n)
    def at(x,k): i=int(min(k,len(x)-1)); j=min(i+1,len(x)-1); u=suave((k-i)/.45); return x[i]*(1-u)+x[j]*u if k<len(x)-1 else x[-1]
    y0,y1=1.92+1.7-560/1360*3.4+.36,1.92+1.7-1240/1360*3.4+.36
    if n<=a: x=at(X[0],n); return (x+.03 if n>.06 else -9,-9),(x+.45,y0)
    x=at(X[1],n-a); return (9,x+.03),(x+.45,y1)
def titulo(t):
    n=np.interp(t,[.45,1.35,1.75,2.9],[0,6,6,14]); r,c=escrito(n if t<2.95 else 14); bl=1.
    if t<.45: bl=1. if t<.12 or t>.26 else .12
    u=suave((t-3.0)/2.0); e=max(0,(t-3.4)/1.75); e=min(e,1)**3; cu_=np.array([c[0],c[1],0]); ro=np.array([1.6*math.sin(t*.35-.7)*(1-u)+cu_[0]*u,2.1*(1-u)+cu_[1]*u,-7.9+.35*t]); ta=np.array([0,1.75,0])*(1-u)+cu_*u; ro=ro*(1-e)+(cu_+np.array([0,0,-.35]))*e
    d=base(ro,ta,0,1.72,t+5,(0,-99,0,bl),np.zeros((28,4))); d.update(cub=cu_,rv=r,HAY=0,LETRA=1,SPL=0,P1=-1,P2=0); d.update({k:v for k,v in dragon(30,helice,30).items()}); return d
ESC['titulo']=(titulo,'dragon+titulo',5.15)
def salto(t): # trayectoria de la cabeza: sale del agua, arco y vuelve a entrar
    K=[(-3,(-10,-60,26)),(0,(-3.,-6,13)),(.9,(-1.5,7.,11)),(1.8,(3.6,15.5,10.5)),(2.7,(1.2,20.,9)),(3.7,(-4.4,16.5,8.5)),(4.6,(-3.4,6.,9.5)),(5.3,(-.5,-12,10.5)),(6.0,(1,-42,11)),(6.7,(3,-88,12)),(7.4,(4,-140,12))]; return cr(K,min(t,7.3)) if t>-3 else np.array(K[0][1])+(t+3)*np.array([2.5,18,-4.])
def final(t):
    b=np.interp(t,[4.9,6.1],[14,0]) if t>4.9 else 14; r,c=escrito(b); cu_=np.array([c[0],c[1],0]); z=suave((t-5.9)/1.6); ro=np.array([.9*math.sin(t*.5),2.5+.5*math.sin(t*.4),-9.6+.25*t])*(1-z)+np.array([cu_[0],1.9,-5.6])*z; ta=np.array([0,4.0-1.3*suave((t-3.9)/1.2),0])*(1-z)+np.array([cu_[0],cu_[1]-.2,0])*z; bl=1. if t<7 or (t*2.2)%1<.55 else .1
    k=suave(t/.8); d=base(ro,ta,0,2.05,t+60,(0,-99,0,bl*k),np.zeros((28,4))); d.update(cub=cu_,rv=r,HAY=float(t<6.95),LETRA=1,SPL=suave((t-.2)/.4)*(1-suave((t-2.2)/.8))+suave((t-4.5)/.3)*(1-suave((t-5.6)/.9))+.55*suave((t-6.3)/.2)*(1-suave((t-6.7)/.9)),P1=t-.25 if t<3.6 else t-4.55 if t<6.32 else (t-6.32)*1.25,P2=-.5 if t<3.6 else -.2); q=dragon(t,lambda x:salto(x),t+60,.45,.35); s=.42; return d|achica(q,s,t)
def achica(q,s,t): return q
ESC['final']=(final,'dragon+titulo',8.0)
def pose(t,az=None):
    T=t+30; h=lambda x:(lambda a:np.array([8.6*math.sin(a),x*2.55,8.6*math.cos(a)]))(x*.80); d=dragon(T,h,T,.32+.14*math.sin(t*1.7)); c=d['hp']; ct=np.array([0,c[1]-5.4,0]); a=T*.80+(6.12 if az is None else az)+.30*math.sin(t*.55); ro=ct+np.array([math.sin(a)*24,6.5,math.cos(a)*24]); e=base(ro,ct+np.array([0,-.6,0]),0,1.62,T,NADA,np.zeros((28,4))); e.update(d); e['HAY']=1; e['NT']=ct[1]-34; return e
def azi(t): e=pose(1.+t*.1,[6.0,1.6,2.0,2.4,2.8,3.4,4.0,4.8,5.6,6.2][int(t)]); e['EST']=8; return e
ESC['azi']=(azi,'dragon+nubes+estilos',10)

# ---- nubes (8.4 s): se sale de la tormenta, el cursor se hunde en las nubes y de ahí nace el dragón
TP=5.4; NT=66.
def ncur(t): K=[(-1,(-34,40,-50)),(.6,(-30,70,-42)),(1.4,(-16,92,-16)),(2.1,(4,96,8)),(2.6,(9,80,4)),(2.95,(6,62,0)),(4,(6,40,0))]; return cr(K,min(max(t,-1),4))
def nubes(t):
    e=pose(t-TP,None) if t-TP>-1 else pose(t-TP); T=e['T']; a1=math.atan2(e['ro'][0],e['ro'][2]); r1=math.hypot(e['ro'][0],e['ro'][2]); y1=e['ro'][1]; w1=np.array(e['cam']).reshape(3,3)[2]; ta1=e['ro']+w1*r1
    a0=math.atan2(.50,-.86); u=suave((t-2.9)/3.5); da=(a1-a0+math.pi)%(2*math.pi)-math.pi; pe=pose(6.6-TP); aF=math.atan2(pe['ro'][0],pe['ro'][2])
    # el ángulo final se desenrolla siguiendo el giro de la cámara de la pose
    aa=(pose(0)['T']*0+T*.80+6.12+.30*math.sin((t-TP)*.55)); aE=(6.4-TP+30)*.80+6.12+.30*math.sin((6.4-TP)*.55); d0=(aE-a0+math.pi)%(2*math.pi)-math.pi; ini=aE-d0; a=ini+(aa-aE+d0)*u if t<6.4 else aa
    r=74*(1-u)+r1*u; y=np.interp(t,[0,.2,1.5,9],[NT-20,NT-14,NT+17,NT+19])+0.; y=(NT-20+37*suave(t/1.7))*(1-u)+y1*u; ro=np.array([math.sin(a)*r,y,math.cos(a)*r]); ta0=np.array([0,y+1.5+6*suave((t-2.9)/1.),0]); ta=ta0*(1-u)+ta1*u; c=ncur(t); on=1-suave((t-2.75)/.2)
    d=base(ro,ta,0,1.25*(1-u)+1.62*u,T,(*c,on),rastro(ncur,t,.034)*np.array([1,1,1,on])); d.update({k:v for k,v in e.items() if k in('cu','up','gr','hf','hp','jaw','wk','lg','lb','LON')}); d['HAY']=float(t>2.3); d['NT']=NT; return d
ESC['nubes']=(nubes,'dragon+nubes+vuelo',8.75)
# ---- película: estilos seguidos de la escena de nubes
NE=12; DE=.6; T0E=8.4; WI=.27
def estN(i):
    def g(t): e=pose(T0E+i*DE+t-TP); e['EST']=i+1; return e
    return g
for i in range(NE): ESC[f'e{i+1:02d}']=(estN(i),'dragon+nubes+estilos',DE+WI)
