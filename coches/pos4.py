# acabado: python post.py <vídeo> <dir> <salida.mp4> [fotograma prueba.jpg]
import sys,os,json,math,subprocess,importlib
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
H0=os.path.dirname(os.path.abspath(__file__)); v,d,out=sys.argv[1:4]; W,H=1080,1920; FPS=24
F={}
def font(w,s):
    if (w,s) not in F: F[w,s]=ImageFont.truetype(f'{H0}/Jost-{w}.ttf',s)
    return F[w,s]
def text(L,items):
    # items: (texto, y, tamaño, peso, alfa)
    for s,y,sz,w,a in items:
        if a<=0.01: continue
        im=Image.new('L',(W,H),0); dr=ImageDraw.Draw(im); f=font(w,sz)
        for k,ln in enumerate(s.split('|')): dr.text((W/2,y+k*sz*1.16),ln,font=f,fill=255,anchor='mm')
        m=np.asarray(im,np.float32)/255; sh=np.clip(cv2.GaussianBlur(m,(0,0),30)*2.3,0,1); ce=np.clip(cv2.GaussianBlur(m,(0,0),7)*1.5,0,1); L*=((1-.58*sh*a)*(1-.50*ce*a))[...,None]; L+=(m*a)[...,None]*(1-L)
    return L
def fa(t,a,b,i=.3,o=.35): return max(0,min(1,(t-a)/i,(b-t)/o)) if i>0 else (0 if t<a else min(1,(b-t)/o))
def mil(n): return f'{int(n):,}'.replace(',','.')
info=None; HU=os.environ.get('HUMO',''); CIELO=os.environ.get('CIELO',''); PAIS=os.environ.get('PAISAJE',''); NP=95
if os.path.exists(d+'/info.json'): info=json.load(open(d+'/info.json')); info=(info.get('n'),info.get('seat')) if isinstance(info,dict) else info; NP=info[0] if info else 95
def T_piezas(t):
    n,seat=info; k=sum(1 for s in seat if s<=t); R=[(f'{NP} piezas en el aire.|La última lo enciende.',250,68,400,fa(t,-1,2.3))]
    if t>2.4 and t<10.8: R+= [(str(k),262,150,300,fa(t,2.5,10.8,.3,.12)),(f'de {n}',372,46,400,.8*fa(t,2.5,10.8,.3,.12))]
    return R
def T_prologo(t): return [(f'{NP} piezas en el aire.|La última lo enciende.',250,68,400,fa(t,1.45,99,.35))]
def G_prologo(t): return (max(0,1-abs(t-.60)/.09)*np.array([.02,.07,.18],np.float32)),1
def T_luz(t):
    P=[(0,120),(3,240),(5.5,420),(7.85,1235),(9.6,9000),(11.4,40270),(13.8,300000),(16,2.0e7),(18.4,4.0e8),(20.4,1079252848)]
    x=P[-1][1]
    for (a,u),(b,w) in zip(P,P[1:]):
        if t<=b: x=math.exp(math.log(u)+(math.log(w)-math.log(u))*max(0,(t-a)/(b-a))); break
    R=[('¿Qué pasa si pisas|y no sueltas?',250,72,400,fa(t,-1,2.7))]
    a=fa(t,2.9,20.9,.3,.25); s=mil(x); R+=[(s,250,150 if len(s)<8 else 128 if len(s)<11 else 112,300,a),('km/h',356,46,400,.8*a)]
    for q,z,s in((7.85,9.5,'Rompes la barrera del sonido'),(11.4,13.7,'Escapas de la Tierra'),(17.2,19.8,'Rozas la velocidad de la luz')): R.append((s,440,50,400,fa(t,q,z,.12)))
    R.append(('Para alcanzar a la luz|necesitarías energía infinita.',860,68,400,fa(t,21.4,23.2,.3)))
    return R
def T_gota(t):
    TI=14.6; v=lambda q:1.+(.0062-1.)*(lambda x:x*x*(3-2*x))(max(0,min(1,(q-13.5)/1.1)))
    if not hasattr(T_gota,'c'): T_gota.c=np.cumsum([v(i/240)/240 for i in range(240*22)])
    c=T_gota.c; n=int(67.725*min(1,c[int(t*240)]/c[int(TI*240)])+1e-6)
    return [('Esta gota cae sobre|un motor a 9.000 rpm.',250,72,400,fa(t,-1,3.4)),(str(n),250,150,300,fa(t,3.6,15.9,.3,.3)),('vueltas del motor',362,46,400,.85*fa(t,3.6,15.9,.3,.3)),('Ha tardado 0,45 segundos.|El motor ya ha dado 67 vueltas.',250,62,400,fa(t,16.2,18.9,.4,.3))]
def G_carretera(t): k=max(0,min(1,(t-4.2)/.42)); return (.9*k*k*(1-max(0,(t-4.5)/.16)) if t<4.66 else 0)*np.array([.52,.78,1.],np.float32),1
def G_gota(t): return 0,max(0,min(1,(19-t)/.3))
import os as _o; XG=float(_o.environ.get('XG','.72'))
def X_gota(t): k=max(0.,min(1.,(t-14.1)/.8)); return 1-(1-XG)*k*k*(3-2*k) # en el impacto el pistón recibe la luz de lleno: se baja para que se vea el torneado
def T_macro(t):
    return [('¿Qué es esto?',270,84,400,fa(t,-1,2.8)),('No es una duna.',270,72,400,fa(t,3.2,5.6)),('No es una ola.',270,72,400,fa(t,6.0,8.2)),('Ni un planeta.',270,72,400,fa(t,8.6,10.6)),('Lo has visto mil veces.',270,72,400,fa(t,11.0,12.3)),('Nada de esto es real.',205,76,400,fa(t,14.9,17.1,.5,.4))]
def G_luz(t): # fundidos: destello blanco y negro final
    w=max(0,1-abs(t-7.86)/.12)*.22+max(0,1-abs(t-9.62)/.22)*.38; s=max(0,min(1,(t-19.9)/.75)); s=s*s
    return w+s*1.2 if t<20.95 else 1.2*max(0,1-(t-20.95)/.25), 1 if t<20.95 else 0
XP=globals().get('X_'+v,lambda t:1.); TX=globals().get('T_'+v,lambda t:[]); G=globals().get('G_'+v,lambda t:(0,1)); rng=np.random.default_rng(5)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); vig=(1-.42*(((xx/W-.5)**2*1.1+(yy/H-.5)**2)*2)**1.2)[...,None]; prev=[None]
C={}; V2='/tmp/claude-0/s/805329790446/scratchpad/car/v2_'+v
def raw(f):
    if f not in C:
        q=f'{V2}/{f:05d}.png'; q=q if os.path.exists(q) else f'{d}/{f:05d}.png'; a=cv2.imread(q,cv2.IMREAD_UNCHANGED) if f>=0 and os.path.exists(q) else None
        C[f]=None if a is None else a.astype(np.float32)/65535
        for k in [k for k in C if k<f-4]: del C[k]
    return C[f]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def estable(f): # media temporal siguiendo el movimiento; donde no coincide, se queda el original
    a=raw(f); h,w=a.shape[:2]; g=(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)*255).astype(np.uint8); gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); S=a.copy(); W_=np.ones((h,w,1),np.float32); ab=cv2.GaussianBlur(a,(0,0),1.5)
    for k in(-2,-1,1,2):
        b=raw(f+k)
        if b is None: continue
        fl=dis.calc(g,(cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)*255).astype(np.uint8),None); bw=cv2.remap(b,gx+fl[...,0],gy+fl[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,1)
        e=np.abs(cv2.GaussianBlur(bw,(0,0),1.5)-ab).max(2); m=np.exp(-(e/.045)**2)[...,None]*(.9 if abs(k)==1 else .6); S+=bw*m; W_+=m
    return S/W_
# --- efectos de cine: (tiempo, tipo, fuerza, centro x, centro y)
FX={'prologo':[(.56,'onda',1.,.5,.47)],'piezas':[(10.75,'golpe',.6,.5,.52)],'escape':[(.36,'golpe',.5,.42,.56),(2.0,'golpe',.4,.45,.56)],'salida':[(1.55,'golpe',.5,.55,.6)]}.get(v,[])
SX,SY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def rm(a,x,y): return cv2.remap(a,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
def rgb(a,k,cx,cy): # aberración cromática radial, k en px en el borde
    if k<.3: return a
    o=a.copy()
    for c,g in((0,1),(2,-1)): z=1+g*k/960; o[...,c]=rm(a[...,c],cx+(SX-cx)*z,cy+(SY-cy)*z)
    return o
def radial(a,k,cx,cy,n=10):
    o=np.zeros_like(a)
    for i in range(n): z=1-k*i/n; o+=rm(a,cx+(SX-cx)*z,cy+(SY-cy)*z)
    return o/n
def efectos(o,t):
    ca=.4; cx,cy=W/2,H/2
    for (c,q,s,x,y) in FX:
        dt=t-c
        if q=='onda' and 0<=dt<.75: # onda de choque: anillo que deforma la imagen
            X,Y=x*W,y*H; R=np.hypot(SX-X,SY-Y)+1e-3; r0=2300*dt**.8; w=90+170*dt; d=np.exp(-((R-r0)/w)**2)*(1-dt/.75)**1.3*34*s; o=rm(o,SX-(SX-X)/R*d,SY-(SY-Y)/R*d); o=o*(1+(d/62*.35)[...,None]); ca+=5*s*(1-dt/.75)**2; cx,cy=X,Y
        if q in('onda','golpe') and 0<=dt<.5: # golpe de cámara
            k=(1-dt/.5)**2*s; z=1-.045*k; o=rm(o,W/2+(SX-W/2)*z+13*k*math.sin(dt*95),H/2+(SY-H/2)*z+13*k*math.cos(dt*80))
        if q=='zoom' and -.45<dt<.45: # túnel de zoom que se traga la imagen
            k=(1-abs(dt)/.45)**2*s; o=radial(o,.42*k,x*W,y*H); ca+=20*k; cx,cy=x*W,y*H
        if q=='latigo' and abs(dt)<.21: # barrido: la imagen sale disparada y entra la siguiente
            k=1-abs(dt)/.21; m=k*k*s; g=1 if dt<0 else -1; L_=int(3+620*m); sh=g*m*.75
            o=rm(o,SX+x*sh*W,SY+y*sh*H); o=cv2.blur(o,(L_,1) if x else (1,L_),borderType=cv2.BORDER_REFLECT_101); o=o*(1+.5*m)+m*m*np.array([.03,.10,.22],np.float32); ca+=12*m
    return rgb(o,ca,cx,cy)
def pose(q): z=json.load(open(q)); M=np.array(z['M']); return M[:3,:3],M[:3,3],z['l']
def humo2(z,f): # el humo ya pintado se recoloca para la cámara nueva sobre un plano que pasa por su centro
    q=f'{V2}/{f:05d}.json'
    if not os.path.exists(q): return z
    R0,c0,l0=pose(f'{d}/{f:05d}.json'); R1,c1,l1=pose(q); X0=np.array([.44,2.15,.35]) if v=='escape' else np.array([.8,1.6,.4]) if f<40 else np.array([0,-6.,1.])
    h,w=z['T'].shape[:2]; k0,k1=l0/36*h,l1/36*h; n=-R0[:,2]; P=[]; Q=[]; giro=v=='salida' and f>40
    for px,py in((w*.25,h*.25),(w*.75,h*.25),(w*.75,h*.75),(w*.25,h*.75)): # cuatro puntos de la imagen vieja -> plano -> imagen nueva
        r=R0@np.array([(px-w/2)/k0,-(py-h/2)/k0,-1.]); X=c0+r*(60. if giro else ((X0-c0)@n)/(r@n)); p=R1.T@(X-c1); P.append((px,py)); Q.append((p[0]/-p[2]*k1+w/2,-p[1]/-p[2]*k1+h/2)); 
        if p[2]>-.05: return dict(T=np.ones((h,w),np.float32),C=np.zeros((h,w,3),np.float32))
    M=cv2.getPerspectiveTransform(np.float32(P),np.float32(Q)); T=cv2.warpPerspective(z['T'].astype(np.float32),M,(w,h),borderMode=cv2.BORDER_REPLICATE); K=cv2.warpPerspective(z['C'].astype(np.float32),M,(w,h),borderMode=cv2.BORDER_REPLICATE)
    a=1.
    if v=='escape' and f>=72: a=max(0.,1-max(0,f-76)/11)
    if giro: a=max(0.,1-(f-84)/6.)**1.2; b=int(3+260*((f-84)/8)**2); T=cv2.blur(T,(b,1)); K=cv2.blur(K,(b,1))
    return dict(T=1-(1-T)*a,C=K*a)
DEST=.28 if v=='gota' else .85 # destello horizontal de lente
def frame(f):
    im=estable(f); im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4).clip(0,1)
    g0=im.mean(2); de=.55*(g0-cv2.GaussianBlur(g0,(0,0),1.2))+.16*(g0-cv2.GaussianBlur(g0,(0,0),9)); im=(im+np.clip(de,-.10,.10)[...,None]).clip(0,1); x=XP(f/FPS); L=im**2.2*(1+(x-1)*np.clip((.66-yy/H)/.12,0,1)[...,None]) if x!=1 else im**2.2
    q=f'{HU}/{f:05d}.npz'
    if HU and os.path.exists(q):
        z=humo2(np.load(q),f); Th=cv2.resize(z['T'].astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1); Ch=cv2.resize(z['C'].astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)[...,::-1].clip(0); L=L*Th[...,None]+Ch
    if PAIS and f<312:
        import paisaje; L=paisaje.compone(f,L[...,::-1],PAIS)[...,::-1]
    if PAIS and f>=312:
        import eclipse; L=eclipse.compone(f,L[...,::-1],PAIS)[...,::-1].astype(np.float32)
    if CIELO and f>=192:
        import estela; L=L+estela.capa(f,*estela.lee(CIELO,f))[...,::-1]
    sm=cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA); hi=np.clip(sm-.55,0,1.1)*2.2; b=.5*cv2.GaussianBlur(hi,(0,0),5)+.35*cv2.GaussianBlur(hi,(0,0),16)+.3*cv2.GaussianBlur(hi,(0,0),42)
    st=cv2.GaussianBlur(np.clip(sm-.8,0,.24),(0,0),sigmaX=46,sigmaY=1.3)*np.array([1.5,.85,.5],np.float32); L=L+cv2.resize(b*.62+st*DEST,(W,H),interpolation=cv2.INTER_LINEAR)
    t=f/FPS; L=efectos(L,t).astype(np.float32); w,k=G(t); q_=v=='luz' and t<12 and w>0; L=L*vig*k*(1+10*w if q_ else 1)+(w*(.22 if t<9 else .03) if q_ else w); # los fogonazos suben la exposición en vez de echar un velo gris
   
    if v=='macro' and t>17.2: # el destello final quema como la película: lo que se pasa de luz contamina los otros colores y acaba en blanco
        q=max(0.,min(1.,(t-17.2)/.35)); c=np.maximum(L-.45,0); L=L+q*.40*(c.sum(2,keepdims=True)-c)
    L=np.where(L<.7,L,.7+.3*np.tanh((L-.7)/.3)); o=np.clip(L,0,1)**(1/2.2)
    g=rng.normal(0,1,(H,W)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),.7)*1.6; lum=o.mean(2); o=o+(g*(.0085+.015*lum*(1-lum)))[...,None]
    o=text(o,TX(t)); return (np.clip(o,0,1)*255+.5).astype(np.uint8)
if len(sys.argv)>4: cv2.imwrite(sys.argv[4],np.hstack([frame(int(x)) for x in out.split(',')])); sys.exit()
N=int(os.environ.get('NF',0)) or len([x for x in os.listdir(d) if x[0]=='0' and x.endswith('.png')])
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset fast -crf 7 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -an {out}',shell=True,stdin=subprocess.PIPE)
for f in range(N): p.stdin.write(frame(f).tobytes())
p.stdin.close(); print('POST',v,N,p.wait())
