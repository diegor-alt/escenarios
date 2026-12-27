# motor de dibujos animados: marionetas por deformación, cámara, tinta, golpes, bocadillos
import cv2,numpy as np,math,random,os
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); W,H,FPS=1080,1920,30; TINTA=(14,11,12)
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); ss=lambda x:(lambda v:v*v*(3-2*v))(cl(x)); sal=lambda x,p=3:1-(1-cl(x))**p; ent=lambda x,p=3:cl(x)**p; mix=lambda a,b,t:a+(b-a)*t
def reb(x,s=1.9): x=cl(x); return 1+(s+1)*(x-1)**3+s*(x-1)**2
def muelle(x,f=3.2,d=5.5): return 1-math.exp(-d*x)*math.cos(2*math.pi*f*x) if x>0 else 0.
def ruido(t,s=0): return (math.sin(t*1.7+s*3.1)+math.sin(t*2.9+s*5.7)*.6+math.sin(t*5.3+s*1.3)*.3)/1.9
_c={}
def img(f,an=None):
    k=(f,an)
    if k not in _c:
        a=cv2.imread(f,cv2.IMREAD_UNCHANGED); assert a is not None,f
        if an: a=cv2.resize(a,(an,round(a.shape[0]*an/a.shape[1])),interpolation=cv2.INTER_AREA if an<a.shape[1] else cv2.INTER_CUBIC)
        _c[k]=a
    return _c[k]
def cam(a,cx,cy,z,rot=0.,borde=cv2.BORDER_REFLECT_101,ancho=W,alto=H,inter=cv2.INTER_CUBIC): # centro en píxeles del dibujo; z = píxeles de salida por píxel del dibujo
    c,s=math.cos(math.radians(rot))*z,math.sin(math.radians(rot))*z; M=np.float32([[c,-s,ancho/2-c*cx+s*cy],[s,c,alto/2-s*cx-c*cy]]); return cv2.warpAffine(a,M,(ancho,alto),flags=inter,borderMode=borde,borderValue=(0,)*(a.shape[2] if a.ndim==3 else 1))
def mapa(h,w,P,Q,paso=20,alfa=1.15,marco=True,fijos=None): # deformación rígida por mínimos cuadrados móviles: los puntos P van a Q
    P=np.float32(P).reshape(-1,2); Q=np.float32(Q).reshape(-1,2)
    if marco: n=9; e=np.float32([(x,y) for x in np.linspace(0,w-1,n) for y in(0,h-1)]+[(x,y) for y in np.linspace(0,h-1,n)[1:-1] for x in(0,w-1)]); P=np.vstack([P,e]); Q=np.vstack([Q,e])
    if fijos is not None and len(fijos): f=np.float32(fijos).reshape(-1,2); P=np.vstack([P,f]); Q=np.vstack([Q,f])
    gx=np.linspace(0,w-1,max(3,w//paso)); gy=np.linspace(0,h-1,max(3,h//paso)); X,Y=np.meshgrid(gx,gy); V=np.stack([X.ravel(),Y.ravel()],1).astype(np.float32)
    d=((V[:,None]-Q[None])**2).sum(2)+1e-3; we=1/d**alfa; we/=we.sum(1,keepdims=True); qs=we@Q; ps=we@P; qh=Q[None]-qs[:,None]; ph=P[None]-ps[:,None]
    a=(we*(qh*ph).sum(2)).sum(1); b=(we*(qh[...,0]*ph[...,1]-qh[...,1]*ph[...,0])).sum(1); n=np.hypot(a,b)+1e-9; c,s=a/n,b/n; r=V-qs; f=np.stack([c*r[:,0]-s*r[:,1],s*r[:,0]+c*r[:,1]],1)+ps
    g=f.reshape(len(gy),len(gx),2).astype(np.float32); return cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC) if False else cv2.remap(g,*_malla(h,w,len(gy),len(gx)),cv2.INTER_LINEAR)
_m={}
def _malla(h,w,gh,gw):
    k=(h,w,gh,gw)
    if k not in _m: x=np.linspace(0,gw-1,w,dtype=np.float32); y=np.linspace(0,gh-1,h,dtype=np.float32); _m[k]=np.meshgrid(x,y)
    return _m[k]
def tuerce(a,P,Q,**k): m=mapa(a.shape[0],a.shape[1],P,Q,**k); return cv2.remap(a,m[...,0],m[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101 if a.shape[2]==3 else cv2.BORDER_CONSTANT)
def morfa(A,B,PA,PB,t,filo=.30,**k): # de un dibujo a otro con los mismos puntos: nítido, sin fantasmas largos
    PA,PB=np.float32(PA),np.float32(PB); M=PA+(PB-PA)*t; u=ss((t-.5+filo/2)/filo)
    if u<=0: return tuerce(A,PA,M,**k)
    if u>=1: return tuerce(B,PB,M,**k)
    return cv2.addWeighted(tuerce(A,PA,M,**k),1-u,tuerce(B,PB,M,**k),u,0)
def sobre(f,a,x=0,y=0,op=1.): # pega un dibujo con transparencia
    h,w=a.shape[:2]; x,y=int(round(x)),int(round(y)); x0,y0,x1,y1=max(0,x),max(0,y),min(f.shape[1],x+w),min(f.shape[0],y+h)
    if x1<=x0 or y1<=y0: return f
    q=a[y0-y:y1-y,x0-x:x1-x]; al=q[...,3:].astype(np.float32)*(op/255); r=f[y0:y1,x0:x1]; f[y0:y1,x0:x1]=(r*(1-al)+q[...,:3]*al+.5).astype(np.uint8); return f
def lineas(f,n,cx=W/2,cy=H/2,r0=520,cant=90,col=TINTA,semi=0,op=1.,gr=1.): # líneas de velocidad hacia un punto
    R=random.Random(n*7919+semi); A=2; m=np.zeros((H//1,W//1),np.uint8); D=1300
    for _ in range(cant):
        a=R.uniform(0,2*math.pi); r=r0*R.uniform(.82,1.5); g=R.uniform(.0035,.017)*gr; p=[(cx+math.cos(a)*r,cy+math.sin(a)*r)]+[(cx+math.cos(a+s*g)*D*1.25,cy+math.sin(a+s*g)*D*1.25) for s in(-1,1)]; cv2.fillPoly(m,[np.int32(np.array(p)*16)],255,cv2.LINE_AA,4)
    al=(m.astype(np.float32)*(op/255))[...,None]; return (f*(1-al)+np.float32(col)*al).astype(np.uint8)
def barrido(f,n,ang=0.,cant=60,col=TINTA,op=.9,semi=0,largo=(500,1500),gr=(2,11)): # líneas paralelas de barrido
    R=random.Random(n*6007+semi); m=np.zeros((H,W),np.uint8); c,s=math.cos(ang),math.sin(ang)
    for _ in range(cant):
        x,y=R.uniform(-200,W+200),R.uniform(-200,H+200); L=R.uniform(*largo); g=R.uniform(*gr); p=[(x-c*L/2,y-s*L/2),(x-s*g/2,y+c*g/2),(x+c*L/2,y+s*L/2),(x+s*g/2,y-c*g/2)]; cv2.fillPoly(m,[np.int32(np.array(p)*16)],255,cv2.LINE_AA,4)
    al=(m.astype(np.float32)*(op/255))[...,None]; return (f*(1-al)+np.float32(col)*al).astype(np.uint8)
def golpe(f,osc=(38,16,20),cla=(176,226,244),um=112): # cuadro de impacto a dos tintas
    g=cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(0,0),1.1); d=g.astype(np.float32)-cv2.GaussianBlur(g.astype(np.float32),(0,0),16)*.55; m=1/(1+np.exp(-(d-um*.42)/5.))[...,None]; return (np.float32(osc)*(1-m)+np.float32(cla)*m).astype(np.uint8)
def onda(f,cx,cy,t,am=26,la=95,v=760,ro=420): # el espejo se vuelve agua
    y,x=np.mgrid[0:f.shape[0],0:f.shape[1]].astype(np.float32); dx,dy=x-cx,y-cy; r=np.sqrt(dx*dx+dy*dy)+1e-3; fr=v*t; e=np.exp(-((r-fr*.55)/ro)**2)*np.exp(-t*1.5)*(1-np.exp(-r/50)); d=am*np.sin((r-fr)/la*2*np.pi)*e; o=cv2.remap(f,x+dx/r*d,y+dy/r*d,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    b=np.clip(np.cos((r-fr)/la*2*np.pi)*e*46,-30,60)[...,None]; return np.clip(o+b*np.float32([1.05,1.,.86]),0,255).astype(np.uint8)
def tembleo(t,am,s=0): return am*ruido(t*19,s),am*ruido(t*23,s+9)
_R=np.random.default_rng(5); _G=[cv2.GaussianBlur(_R.normal(0,1,(H+64,W+64)).astype(np.float32),(0,0),.75) for _ in range(4)]; _P=cv2.GaussianBlur(_R.normal(0,1,(H//2,W//2)).astype(np.float32),(0,0),1.6); _P=cv2.resize(_P/_P.std(),(W,H)); _y,_x=np.mgrid[0:H,0:W].astype(np.float32); _V=1-.34*np.clip(((_x/W-.5)**2*1.5+(_y/H-.5)**2*1.05)*2-.12,0,1)**1.2
def acaba(f,n,gr=3.1,vi=1.): # grano de papel y viñeta, como película pintada
    k=n//2%4; i,j=(n//2*37)%60,(n//2*53)%60; z=_G[k][i:i+H,j:j+W]/_G[k].std()*gr+_P*1.7; return np.clip(f*(1-(1-_V[...,None])*vi)+z[...,None],0,255).astype(np.uint8)
def motas(f,t,cant=34,col=(150,205,235),semi=1,op=.55): # polvo que flota en la luz
    R=random.Random(semi); m=np.zeros((H//2,W//2),np.float32)
    for i in range(cant):
        x=(R.uniform(0,1)*W+R.uniform(-14,14)*t+22*math.sin(t*R.uniform(.3,.8)+i))%W; y=(R.uniform(0,1)*H-R.uniform(6,30)*t)%H; r=R.uniform(1.2,3.6); b=R.uniform(.25,1)*(.6+.4*math.sin(t*R.uniform(1,3)+i)); cv2.circle(m,(int(x*8),int(y*8)),int(r*8),b,-1,cv2.LINE_AA,4)
    m=cv2.resize(cv2.GaussianBlur(m,(0,0),1.2),(W,H))[...,None]*op; return np.clip(f+m*np.float32(col),0,255).astype(np.uint8)
