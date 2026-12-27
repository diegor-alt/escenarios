# foto quieta -> vídeo vivo, bucle. vive.py escena salida [t,t | v] [r,m]   (datos en foto/<escena>.json, foto/<escena>.png)
import sys,json,subprocess,cv2,numpy as np
cv2.setNumThreads(1); q=sys.argv[1]; D='/home/user/calma/foto/'; W,H,FPS,T=1080,1920,30,15.; c=dict(flex=[],amp=9,mano=5.,grano=.012,brillo=.10,agua=None,niebla=0,nieve=0,lluvia=0,neg=.0,exp=1.,gam=1.,sem=1,grupos=6,dir=[1.,.18],mecho=[26,120],lat=0); c.update(json.load(open(D+q+'.json')))
r=np.random.default_rng(c['sem']); O=1.035; w,h=int(W*O)//2*2,int(H*O)//2*2; I=cv2.imread(D+q+'.png').astype(np.float32)/255; I=(cv2.resize(I,(w,h),interpolation=cv2.INTER_AREA if I.shape[1]>w else cv2.INTER_CUBIC).clip(0,1))**2.2
I=np.maximum(I-c['neg'],0)*c['exp']; I=I**c['gam']; Y,X=np.mgrid[0:h,0:w].astype(np.float32)
def ns(ax,ay,s,oct=3): # ruido suave 0..1
    g=np.random.default_rng(s); o=0; a=1; t=0
    for k in range(oct):
        nx,ny=max(int(w*2**k/ax)+3,4),max(int(h*2**k/ay)+3,4); o=o+a*cv2.resize(g.random((ny,nx)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); t+=a; a*=.5
    return o/t
def serie(g,ks=(1,2,3,4,5,6,7,9,11,14,18),es=(.35,.75,1.,.85,.70,.55,.45,.32,.24,.16,.09)): # vaivén con el ritmo medido en el árbol real
    return [(k,e*g.uniform(.7,1.3),g.random()*6.283) for k,e in zip(ks,es)]
def val(s,t,ret=0.): u=2*np.pi*t/T; return sum(e*np.sin(k*(u-ret)+f) for k,e,f in s)/1.35
cam=[serie(r,(1,2,3,5,7,11),(1.,.8,.55,.28,.14,.05)) for _ in range(3)]
F=np.zeros((h,w),np.float32)
for z in c['flex']: # zonas que mueve el viento: polígono y punto fijo
    m=np.zeros((h,w),np.float32); cv2.fillPoly(m,[np.int32([[x*w,y*h] for x,y in z['pol']])],1.); m=cv2.GaussianBlur(m,(0,0),z.get('b',22)); y0,y1=z['y']; F=np.maximum(F,m*np.clip((Y/h-y0)/(y1-y0),0,1)**z.get('e',.8)*z.get('k',1.))
if c.get('fijo'):
    for x0,y0,x1,y1,g_ in c['fijo']: m=np.zeros((h,w),np.float32); cv2.line(m,(int(x0*w),int(y0*h)),(int(x1*w),int(y1*h)),1.,int(g_*w)); F*=1-cv2.GaussianBlur(m,(0,0),g_*w*.25)
if c.get('ramas'): # las ramas oscuras y gruesas casi no se mueven
    l_=np.sqrt(I.mean(2)); n_=cv2.GaussianBlur(l_,(0,0),30)+.02; b_=cv2.morphologyEx(cv2.GaussianBlur(l_/n_,(0,0),1.6),cv2.MORPH_BLACKHAT,np.ones((27,27),np.uint8)); b_=cv2.GaussianBlur(cv2.dilate(np.clip((b_-.30)*4,0,1),np.ones((9,9),np.uint8)),(0,0),9); F*=1-np.clip(b_*1.5,0,1)*c['ramas']*np.clip((c['rh']-Y/h)/.03,0,1)
F=cv2.GaussianBlur(F,(0,0),c.get('suave',26))*np.clip((c.get('corte',2.)-Y/h)/.012,0,1)
G=c['grupos']; ax,ay=c['mecho']; bas=ns(ax*4,ay*2.5,50,2)*2.2+ns(ax,ay,51,2)*1.3+(X*c['lat']+Y*0)/w; M=[]; ph=(bas*G)%G # cada mechón pertenece a un grupo
for g in range(G): d=np.abs((ph-g-.5+G/2)%G-G/2); M.append(np.clip(.5+(.5-d)*5,0,1))
S=sum(M); M=[cv2.GaussianBlur(m/np.maximum(S,1e-3),(0,0),1.1) for m in M]; sg=[(serie(r),serie(r),serie(r)) for _ in range(G)]; ret=(X/w)*.55+.35*ns(500,700,60,2); gl=[ns(16,20,70+j,2) for j in range(4)]; raf=serie(r,(1,2,3),(1.,.6,.3)); A=c['amp']; dirx,diry=c['dir']
if c['agua']: hz=c['agua'][0]; ag=[ns(150,9,80+j,2) for j in range(4)]; amz=np.clip((Y/h-hz)/.01,0,1); prof=np.clip((Y/h-hz)/(1-hz),0,1); vm=cv2.imread(D+q+'_agua.png',0); amz=amz if vm is None else amz*cv2.resize(vm,(w,h)).astype(np.float32)/255
if c['niebla']: nb=[ns(620,120,90+j,4) for j in range(2)]
P=[(r.random(),r.random(),r.random()**2,r.random()*6.28,int(r.integers(1,3))) for _ in range(int(c['nieve']))]
PR=sys.argv[3]!='v'; plg=0.
def cuadro(t):
    global plg
    u=2*np.pi*t/T; f=I
    if c['flex']:
        num=np.zeros_like(I); den=np.zeros((h,w),np.float32); rf=.72+.28*np.clip(val(raf,t),-1,1); gz=1+c['brillo']*sum((gl[j]-.5)*3.2*np.sin((j+3)*u+j*1.9) for j in range(4))*np.clip(F*1.5,0,1)
        for g in range(G):
            a,b,cc=sg[g]; s=0
            for k,e,fz in a: s=s+e*np.sin(k*u-min(k,3)*ret+fz)
            dx=F*A*rf*(s/1.35+.35*val(b,t)); dy=F*A*diry*(val(cc,t)+.5*s/1.35)-np.abs(dx)*.06; plg=max(plg,float(np.abs(np.diff(dx[::2,::2],axis=1)).max()/2)) if PR else 0; mx,my=(X-dx*dirx).astype(np.float32),(Y-dy).astype(np.float32); m=cv2.remap(M[g],mx,my,1,borderMode=2); num+=cv2.remap(I,mx,my,cv2.INTER_CUBIC,borderMode=2)*m[:,:,None]; den+=m
        f=np.maximum(num,0)/np.maximum(den,.02)[:,:,None]; k=np.clip(den*4,0,1)[:,:,None]; f=(f*k+I*(1-k))*gz[:,:,None]
    if c['agua']:
        s=sum((ag[j]-.5)*np.sin((j+1)*u*(2 if j>1 else 1)+j*2.1+Y/h*(40+17*j)) for j in range(4)); a=c['agua'][1]*amz*(.25+prof*1.6); f2=cv2.remap(f.astype(np.float32),(X+s*a*1.1).astype(np.float32),(Y+s*a*3.).astype(np.float32),1,borderMode=2); f=f*(1-amz[:,:,None])+f2*amz[:,:,None]*(1+.18*s*amz)[:,:,None]
    if c['niebla']:
        n=0
        for j in range(2): # deriva en bucle: dos capas que se relevan
            p=(t/T+j*.5)%1; mm=np.float32([[1,0,(p-.5)*170],[0,1,0]]); n=n+cv2.warpAffine(nb[j],mm,(w,h),borderMode=2)*np.sin(np.pi*p)**2
        z=c['nz']; f=f+(np.clip(n-.38,0,1)*np.exp(-((Y/h-z[0])/z[1])**2)*c['niebla'])[:,:,None]*np.float32(c.get('ncol',[1.,.95,.88]))
    tx,ty,ro=c['mano']*val(cam[0],t),c['mano']*1.3*val(cam[1],t),.0009*c['mano']/5*val(cam[2],t); R=cv2.getRotationMatrix2D((w/2,h/2),np.degrees(ro),1.); R[:,2]+=[tx-(w-W)/2,ty-(h-H)/2]; f=cv2.warpAffine(f.astype(np.float32),R,(W,H),flags=cv2.INTER_CUBIC,borderMode=2)
    if P:
        k=np.zeros((H,W),np.float32)
        for a,b,z,fz,n in P: y=((b+(2+n+2*int(z>.3))*t/T)%1)*(H+60)-30; x=(a*W+(10+30*z)*np.sin(u*n+fz)+(18*np.sin(u+fz)))%W; cv2.circle(k,(int(x*16),int(y*16)),int((.8+3.2*z)*16),float(.75-.45*z),-1,cv2.LINE_AA,4)
        k=cv2.GaussianBlur(k,(0,0),1.1); lz=cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//10,H//10),interpolation=3),(0,0),8),(W,H)); f=f+k[:,:,None]*(lz*1.3+.004)
    f=np.clip(f,0,1)**(1/2.2); g=cv2.GaussianBlur(gr.normal(0,1,(H,W,3)).astype(np.float32),(0,0),.9); g=g*.45+g.mean(2,keepdims=True); L=f.mean(2,keepdims=True)
    return (np.clip(f+g*c['grano']*(.35+1.3*np.sqrt(L))*(1-.6*L)+gr.uniform(-.5,.5,(H,W,1))/255,0,1)*255+.5).astype(np.uint8)
a,m=map(int,sys.argv[4].split(',')) if len(sys.argv)>4 else (0,1); gr=np.random.default_rng(a+1)
if sys.argv[3]!='v': cv2.imwrite(sys.argv[2],np.hstack([cuadro(float(t)) for t in sys.argv[3].split(',')]))
if PR: print('pliegue max',round(plg,2),'(<0.5 bien)')
else:
    n=int(T*FPS); ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[2]],stdin=subprocess.PIPE)
    for k in range(n*a//m,n*(a+1)//m): ff.stdin.write(cuadro(k/FPS).tobytes())
    ff.stdin.close(); ff.wait(); print(q,a,'ok',flush=True)
