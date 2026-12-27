# cristal con lluvia, bucle de 15 s. ventana.py salida [t,t | v] [r,m]
import sys,cv2,numpy as np,subprocess
cv2.setNumThreads(1); W,H,FPS,T=1080,1920,30,15.; r=np.random.default_rng(12); Y,X=np.mgrid[0:H,0:W].astype(np.float32); ss=lambda x:(lambda v:v*v*(3-2*v))(np.clip(x,0,1))
# calle de noche desenfocada
def disco(c,x,y,R,col,k):
    m=np.zeros((H,W),np.float32); cv2.circle(m,(int(x*16),int(y*16)),int(R*16),1.,-1,cv2.LINE_AA,4); n=cv2.GaussianBlur(m,(0,0),R*.09+.8); m=n*(.72+.28*np.clip(np.hypot(X-x,Y-y)/R,0,1)**3); c+=m[:,:,None]*np.float32(col)*k
base=np.zeros((H,W,3),np.float32); g=np.clip(Y/H,0,1)[:,:,None]; base+=np.float32([.0045,.0075,.014])*(1.3-g)+np.float32([.012,.008,.006])*np.exp(-((g-.60)/.16)**2)
for k in range(9): # edificios oscuros
    x=r.uniform(-.05,1)*W; w=r.uniform(.14,.3)*W; y=r.uniform(.22,.48)*H; m=np.zeros((H,W),np.float32); cv2.rectangle(m,(int(x),int(y)),(int(x+w),int(.68*H)),1.,-1); base*=1-.45*cv2.GaussianBlur(m,(0,0),22)[:,:,None]
cols=[[1,.50,.14]]*5+[[1,.70,.36]]*4+[[1,.10,.05]]*2+[[.35,.60,1]]*2+[[.25,.9,.6]]; G=[np.zeros((H,W,3),np.float32) for _ in range(4)]; N=[np.zeros((H,W,3),np.float32) for _ in range(4)]
for k in range(46):
    x=r.uniform(-.02,1.02)*W; y=(.60+r.normal(0,.085) if k>14 else r.uniform(.22,.55))*H; R=r.uniform(20,46) if k>14 else r.uniform(14,28); co=cols[r.integers(len(cols))]; b=r.uniform(.05,.26)*(1 if k>14 else .6); j=k%4; disco(G[j],x,y,R,co,b); disco(N[j],x,y,R*.42,co,b*2.6)
    if k>14: disco(G[j],x+r.normal(0,6),(1.34-.0)*H-y+r.uniform(-40,60),R*1.1,co,b*.30)
G=[cv2.GaussianBlur(a,(0,0),2.2) for a in G]; vah=[cv2.GaussianBlur(cv2.resize(a,(W//8,H//8),interpolation=3),(0,0),9) for a in G]; vah=[cv2.resize(a,(W,H)) for a in vah]
# gotas quietas y gotas que resbalan
S=[]
while len(S)<2900: R=2.2+13*r.random()**5.5+3*r.random(); S.append((r.uniform(0,W),r.uniform(0,H),R,r.uniform(.88,1.25),r.random()*6.28))
D=[]
for k in range(13):
    q=np.linspace(0,1,400); n=r.integers(3,7); sal=np.sort(r.random(n)); d=np.zeros(400)+.12
    for a in sal: d+=r.uniform(.8,2.2)*np.exp(-((q-a)/.035)**2)
    d=np.cumsum(d); d=(d-d[0])/(d[-1]-d[0]); x0=(k+.5+r.uniform(-.35,.35))/13*W; D.append(dict(x0=x0,ph=r.random(),d=d,R=r.uniform(10,17),dur=r.uniform(.55,.95),a=r.uniform(6,20),f=r.uniform(3,8),s=r.random()*6.28))
dx=lambda D_,y:D_['x0']+D_['a']*np.sin(y/H*D_['f']+D_['s'])+5*np.sin(y/61+D_['s']*3)
def cuando(D_,y): return (D_['ph']+D_['dur']*np.interp((y+80)/(H+240),D_['d'],np.linspace(0,1,400)))*T
B=[]
for x,y,R,e,a in S: # cada gota: quién se la lleva y cuándo
    tw=[cuando(d,y) for d in D if abs(dx(d,y)-x)<d['R']*.95+R*.4]; B.append(tw)
C=[] # cuentas que deja el rastro
for d in D:
    y=0.
    while y<H: y+=r.uniform(16,60); C.append((dx(d,y)+r.normal(0,1.5),y,r.uniform(2.,5.2),r.uniform(1,1.5),cuando(d,y),r.uniform(5,9)))
def gota(mx,my,al,so,x,y,R,e,k=1.):
    if R<1: return
    q=int(R*max(e,1)+3); x0,x1,y0,y1=max(int(x)-q,0),min(int(x)+q+1,W),max(int(y)-q,0),min(int(y)+q+1,H)
    if x0>=x1 or y0>=y1: return
    u=(X[y0:y1,x0:x1]-x)/R; v=(Y[y0:y1,x0:x1]-y)/(R*e); u=u*(1+.18*np.clip(-v,0,1)*min(R/12,1)); d=np.sqrt(u*u+v*v); m=np.clip((1-d)*R/1.6,0,1); s=np.s_[y0:y1,x0:x1]; b=m>al[s]; f_=d**2*.75+.25
    al[s]=np.maximum(al[s],m); mx[s]=np.where(b,x-u*f_*300,mx[s]); my[s]=np.where(b,H*.57-v*f_*380+(y-H*.5)*.12,my[s]); so[s]=np.where(b,np.clip(1.15-d**5*.95,0,1.2)*(1-.30*np.clip(-v,0,1)),so[s])
def cuadro(t):
    w=2*np.pi*t/T; p=[1+.10*np.sin((2+j)*w+j*1.7)+.05*np.sin((9+2*j)*w+j) for j in range(4)]; f=base+sum(a*k for a,k in zip(G,p)); vv=sum(a*k for a,k in zip(vah,p)); f=f*.80+vv*.40+np.float32([.0022,.0028,.0036]); n=base*1.8+sum(a*k for a,k in zip(N,p))*1.7+vv*.75
    mx=np.zeros((H,W),np.float32); my=mx.copy(); al=mx.copy(); so=mx.copy(); sec=mx.copy()
    for (x,y,R,e,a),tw in zip(S,B):
        g_=1.
        for q in tw: g_=min(g_,ss((((t-q)%T)-.6)/9)) # se la lleva la gota y vuelve a nacer
        if tw: g_*=1-ss((0.02-min((q-t)%T for q in tw))/.02)
        gota(mx,my,al,so,x,y,R*g_,e)
    for x,y,R,e,q,vi in C:
        u=(t-q)%T
        if u<vi: gota(mx,my,al,so,x,y,R*np.clip(1-u/vi,0,1)**.4,e)
    for d in D:
        u=((t/T-d['ph'])%1)/d['dur']
        if u<1:
            y=np.interp(u,np.linspace(0,1,400),d['d'])*(H+240)-80; v=(np.interp(min(u+.004,1),np.linspace(0,1,400),d['d'])-np.interp(max(u-.004,0),np.linspace(0,1,400),d['d']))/.008
            R=d['R']; L=R*(2.2+1.6*min(v,3)); y0,y1=max(int(y-L-3),0),min(int(y+R*1.2+3),H); xc=dx(d,y); x0,x1=max(int(xc-R*2-8),0),min(int(xc+R*2+9),W)
            if y0<y1 and x0<x1: # una sola gota con cola afilada
                Q=np.s_[y0:y1,x0:x1]; q=(Y[Q]-y); an=np.where(q<0,R*np.clip(1+q/L,0,1)**.75,R*np.sqrt(np.clip(1-(q/(R*1.15))**2,0,1))); u_=(X[Q]-dx(d,Y[Q]))/np.maximum(an,.5); v_=np.where(q<0,q/L,q/(R*1.15)); m=np.clip((1-np.abs(u_))*an/1.6,0,1)*(an>.8); b=m>.02; al[Q]=np.maximum(al[Q]*(1-m),m); r2=np.clip(u_*u_+v_*v_,0,1); mx[Q]=np.where(b,xc-u_*(.25+.75*r2)*300,mx[Q]); my[Q]=np.where(b,H*.57-v_*380+(y-H*.5)*.12,my[Q]); so[Q]=np.where(b,1.15-.85*np.abs(u_).clip(0,1)**4,so[Q])
    o=cv2.remap(n,np.clip(mx,0,W-1),np.clip(my,0,H-1),cv2.INTER_LINEAR)*so[:,:,None]*.95; f=f*(1-al[:,:,None])+o*al[:,:,None]
    f=f*vin; f=f*f/(f+.004); f=1-np.exp(-f*2.1); f=np.clip(f,0,1)**(1/2.2); g=cv2.GaussianBlur(gr.normal(0,1,(H,W)).astype(np.float32),(0,0),.7)*.011
    return (np.clip(f+g[:,:,None]*(1-.5*f)+gr.uniform(-.5,.5,(H,W,1))/255,0,1)*255+.5).astype(np.uint8)
vin=(1-.6*np.clip(np.hypot((X-W/2)/W*1.1,(Y-H*.52)/H)-.22,0,1)*1.6)[:,:,None]; gr=np.random.default_rng(int(sys.argv[3].split(',')[0])+1 if len(sys.argv)>3 else 1)
if sys.argv[2]!='v': cv2.imwrite(sys.argv[1],np.hstack([cuadro(float(t)) for t in sys.argv[2].split(',')])[:,:,::-1])
else:
    a,m=map(int,sys.argv[3].split(',')); n=int(T*FPS); ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[1]],stdin=subprocess.PIPE)
    for k in range(n*a//m,n*(a+1)//m): ff.stdin.write(cuadro(k/FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('ventana',a,'ok',flush=True)
