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
        m=np.asarray(im,np.float32)/255; sh=cv2.GaussianBlur(m,(0,0),26)*1.5; L*=(1-.55*np.clip(sh*1.3,0,1)*a)[...,None]; L+=(m*a)[...,None]*(1-L)
    return L
def fa(t,a,b,i=.3,o=.35): return max(0,min(1,(t-a)/i,(b-t)/o)) if i>0 else (0 if t<a else min(1,(b-t)/o))
def mil(n): return f'{int(n):,}'.replace(',','.')
info=None
if os.path.exists(d+'/info.json'): info=json.load(open(d+'/info.json'))
def T_piezas(t):
    n,seat=info; k=sum(1 for s in seat if s<=t); R=[('95 piezas en el aire.|La última lo enciende.',270,68,400,fa(t,-1,2.6))]
    if t>2.6 and t<16.1: R+= [(str(k),262,150,300,fa(t,2.7,16.1,.3,.12)),(f'de {n}',372,46,400,.8*fa(t,2.7,16.1,.3,.12))]
    return R
def T_prologo(t): return [('95 piezas en el aire.|La última lo enciende.',270,68,400,fa(t,1.45,99,.35))]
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
def G_gota(t): return 0,max(0,min(1,(19-t)/.3))
def T_macro(t):
    return [('¿Qué es esto?',270,84,400,fa(t,-1,2.8)),('No es una duna.',270,72,400,fa(t,3.2,5.6)),('No es una ola.',270,72,400,fa(t,6.0,8.2)),('Lo has visto mil veces.',270,72,400,fa(t,8.6,10.6)),('¿Ya lo sabes?',270,72,400,fa(t,11.0,12.9))]
def G_luz(t): # fundidos: destello blanco y negro final
    w=max(0,1-abs(t-7.86)/.12)*.22+max(0,1-abs(t-9.62)/.22)*.38; s=max(0,min(1,(t-19.9)/.75)); s=s*s
    return w+s*1.2 if t<20.95 else 1.2*max(0,1-(t-20.95)/.25), 1 if t<20.95 else 0
def X_prologo(t): return 1.7
def X_piezas(t): return 1.7-.7*max(0,min(1,(t-11)/2.5)) # exposición del arranque
XP=globals().get('X_'+v,lambda t:1.); TX=globals().get('T_'+v,lambda t:[]); G=globals().get('G_'+v,lambda t:(0,1)); rng=np.random.default_rng(5)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); vig=(1-.42*(((xx/W-.5)**2*1.1+(yy/H-.5)**2)*2)**1.2)[...,None]; prev=[None]
C={}
def raw(f):
    if f not in C:
        q=f'{d}/{f:05d}.png'; a=cv2.imread(q,cv2.IMREAD_UNCHANGED) if f>=0 and os.path.exists(q) else None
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
FX={'prologo':[(.56,'onda',1.4,.5,.47)],'piezas':[(16.0,'onda',1.,.5,.52)],'gota':[(14.62,'onda',.8,.5,.47)],'luz':[(7.86,'onda',1.5,.42,.45),(9.62,'onda',1.2,.5,.42),(20.6,'zoom',1.,.5,.42)],'macro':[(3.0,'latigo',1,1,0),(5.8,'latigo',1,-1,0),(8.4,'latigo',1,0,1),(10.8,'latigo',1,1,0),(13.0,'zoom',1.,.5,.5)]}.get(v,[])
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
    ca=1.6; cx,cy=W/2,H/2
    for (c,q,s,x,y) in FX:
        dt=t-c
        if q=='onda' and 0<=dt<.75: # onda de choque: anillo que deforma la imagen
            X,Y=x*W,y*H; R=np.hypot(SX-X,SY-Y)+1e-3; r0=2300*dt**.8; w=90+170*dt; d=np.exp(-((R-r0)/w)**2)*(1-dt/.75)**1.3*62*s; o=rm(o,SX-(SX-X)/R*d,SY-(SY-Y)/R*d); o=o*(1+(d/62*.35)[...,None]); ca+=8*s*(1-dt/.75)**2; cx,cy=X,Y
        if q=='onda' and 0<=dt<.5: # golpe de cámara
            k=(1-dt/.5)**2*s; z=1-.045*k; o=rm(o,W/2+(SX-W/2)*z+13*k*math.sin(dt*95),H/2+(SY-H/2)*z+13*k*math.cos(dt*80))
        if q=='zoom' and -.45<dt<.45: # túnel de zoom que se traga la imagen
            k=(1-abs(dt)/.45)**2*s; o=radial(o,.42*k,x*W,y*H); ca+=20*k; cx,cy=x*W,y*H
        if q=='latigo' and abs(dt)<.21: # barrido: la imagen sale disparada y entra la siguiente
            k=1-abs(dt)/.21; m=k*k; g=1 if dt<0 else -1; L_=int(3+620*m); sh=g*m*.75
            o=rm(o,SX+x*sh*W,SY+y*sh*H); o=cv2.blur(o,(L_,1) if x else (1,L_),borderType=cv2.BORDER_REFLECT_101); o=o*(1+.5*m)+m*m*np.array([.03,.10,.22],np.float32); ca+=12*m
    return rgb(o,ca,cx,cy)
def frame(f):
    im=estable(f); im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4).clip(0,1)
    im=im+.35*(im-cv2.GaussianBlur(im,(0,0),1.4)); im=im.clip(0,1); x=XP(f/FPS); L=im**2.2*(1+(x-1)*np.clip((.66-yy/H)/.12,0,1)[...,None]) if x!=1 else im**2.2
    sm=cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA); hi=np.clip(sm-.55,0,None)*2.2; b=.5*cv2.GaussianBlur(hi,(0,0),5)+.35*cv2.GaussianBlur(hi,(0,0),16)+.3*cv2.GaussianBlur(hi,(0,0),42)
    st=cv2.GaussianBlur(np.clip(sm-.8,0,None),(0,0),sigmaX=46,sigmaY=.8)*np.array([1.5,.85,.5],np.float32); L=L+cv2.resize(b*.62+st*.9,(W,H),interpolation=cv2.INTER_LINEAR)
    t=f/FPS; L=efectos(L,t).astype(np.float32); w,k=G(t); L=L*vig*k+w; L=np.where(L<.7,L,.7+.3*np.tanh((L-.7)/.3)); o=np.clip(L,0,1)**(1/2.2)
    g=rng.normal(0,1,(H,W)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),.7)*1.6; lum=o.mean(2); o=o+(g*(.012+.02*lum*(1-lum)))[...,None]
    o=text(o,TX(t)); return (np.clip(o,0,1)*255+.5).astype(np.uint8)
if len(sys.argv)>4: cv2.imwrite(sys.argv[4],np.hstack([frame(int(x)) for x in out.split(',')])); sys.exit()
N=len([x for x in os.listdir(d) if x[0]=='0'])
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 16 -maxrate 26M -bufsize 40M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -an {out}',shell=True,stdin=subprocess.PIPE)
for f in range(N): p.stdin.write(frame(f).tobytes())
p.stdin.close(); print('POST',v,N,p.wait())
