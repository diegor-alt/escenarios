import sys,cv2,numpy as np,subprocess,json; sys.path.insert(0,'/home/user/calma'); from ver import lee
cv2.setNumThreads(2); W,H,FPS=1080,1920,30; q=sys.argv[1]; sal=sys.argv[2]; solo=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 and sys.argv[3]!='v' else None
C=json.load(open('/home/user/calma/conf.json')); c={**C['_'],**C[q]}; T=c['T']; rg=np.random.default_rng(c.get('sem',5)); X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def ns(esc,s=0,oct=1,ay=1.,w=W,h=H):  # ruido suave a escala en píxeles, 0..1
    r=np.random.default_rng(1000+s); o=np.zeros((h,w),np.float32); a=1.;t=0
    for k in range(oct):
        e=max(esc/2**k,2.); g=r.random((max(int(h/(e*ay))+4,4),int(w/e)+4),np.float32); M=np.float32([[e,0,-e*r.random()-e],[0,e*ay,-e*r.random()-e]]); o+=a*cv2.warpAffine(g,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); t+=a; a*=.55
    return o/t
p=lee(c.get('placa',q)); cb=[k for k in p if 'Combined' in k][0]; I=p[cb].astype(np.float32); Z=p[[k for k in p if 'Depth' in k][0]].astype(np.float32); V=p[[k for k in p if 'viento' in k][0]].astype(np.float32); G=p[[k for k in p if 'agua' in k][0]].astype(np.float32)
r=lambda a,i=cv2.INTER_LANCZOS4:cv2.resize(a,(W,H),interpolation=i) if a.shape[:2]!=(H,W) else a
I=np.maximum(r(I),0); _y=np.arange(I.shape[0])[:,None,None]/I.shape[0]; _l=np.maximum(I[:,:,:3].max(2,keepdims=True),1e-6); _q=c.get('charco'); I[:,:,:3]*=np.where((_y>c['hor'])&bool(_q),np.minimum(1,(_l/(_q or 1))**-.62),np.minimum(1,c['tope']/_l)); Z=np.minimum(r(Z,0),c['lejos']); V=np.clip(r(V),0,1); G=np.clip(r(G),0,1); A=I[:,:,3:]
# ---- viento
Vm=cv2.GaussianBlur(cv2.dilate(V,np.ones((9,9))),(0,0),5)*np.clip(c['zref']/np.maximum(cv2.erode(Z,np.ones((9,9))),1),.25,2.2)
ond=[]
for k,(lam,am,na,nb,m) in enumerate([(620,5.2,2,3,2),(260,3.2,4,6,3),(110,1.9,7,11,4),(46,.95,12,19,5)]):
    for j in range(m): ond.append((am/m**.5,2*np.pi*(ns(lam,10*k+j)*2.4+X/lam/3.1*rg.uniform(.5,1.2)),2*np.pi*(ns(lam,10*k+j+50)*2.4),rg.integers(na,nb+1)))
def viento(t):
    w=2*np.pi*t/T; dx=np.zeros((H,W),np.float32); dy=np.zeros((H,W),np.float32); g=.62+.38*np.sin(2*w-X/420+.6)
    for am,f1,f2,n in ond: dx+=am*np.sin(f1-n*w); dy+=am*.42*np.sin(f2-n*w)
    k=Vm*g*c['fuerza']; return dx*k,dy*k,dx
bri=[(2*np.pi*ns(26,90+j)*3,rg.integers(14,24)) for j in range(3)]
# ---- cielo
def vuelta(img,vx,vy,t):  # textura que se desplaza en bucle, fundiendo dos copias
    o=0; 
    for k in(0,1):
        u=(t/T+k*.5)%1; w=np.sin(np.pi*u)**2; o=o+w*cv2.warpAffine(img,np.float32([[1,0,vx*T*(u-.5)],[0,1,vy*T*(u-.5)]]),(img.shape[1],img.shape[0]),borderMode=cv2.BORDER_REFLECT)
    return o
hz=c['hor']*H; yy=np.clip((hz-Y)/hz,0,1)[:,:,None]; ci=np.float32(c['cielo_b'])*(1-yy)**c['cae']+np.float32(c['cielo_a'])*(1-(1-yy)**c['cae']); est=[]
if c['estrellas']:
    n=c['estrellas']; ex=rg.uniform(0,W,n); ey=rg.uniform(0,min(hz*1.02,H),n); eb=.05*(1-rg.random(n))**-.62*.5; eb=np.minimum(eb,1.6); lac=np.zeros((H,W,3),np.float32)
    if c['lactea']:
        a,b0,an,f=c['lactea']; d=((X-b0*W)*np.cos(a)+(Y-hz*.45)*np.sin(a))/W; n1=ns(300,3,6); n2=ns(170,4,6); m=np.exp(-(d/an)**2)*(.35+1.1*n1)*(1-.85*np.exp(-((d-.02+.12*(n2-.5))/(an*.22))**2)*np.clip(n2*1.7,0,1)); m=np.clip(m-.22,0,None)*np.clip((hz-Y)/420,0,1); lac=(m[:,:,None]*np.float32([.72,.74,1.])*.5+(m**2.2)[:,:,None]*np.float32([1.,.72,.5])*.6)*f
        k=rg.uniform(0,W,n*5),rg.uniform(0,H,n*5); pr=m[k[1].astype(int),k[0].astype(int)]>rg.random(n*5)*.8; ex=np.r_[ex,k[0][pr]]; ey=np.r_[ey,k[1][pr]]; eb=np.r_[eb,.05*(1-rg.random(pr.sum()))**-.4*.6]
    ci=ci+lac; ec=np.float32([[.75,.85,1.15],[1,1,1],[1.12,.95,.75]])[rg.integers(0,3,len(ex))]; ef=rg.random(len(ex))*6.28; en=rg.integers(6,30,len(ex)); E0=np.zeros((H,W,3),np.float32); tit=[]
    for i in range(len(ex)):
        x,y=int(ex[i]),int(ey[i])
        if 1<x<W-3 and 1<y<H-3:
            fx,fy=ex[i]-x,ey[i]-y; ker=np.exp(-(((np.arange(-1,3)-fx)[None]**2+(np.arange(-1,3)-fy)[:,None]**2)/(.55+.35*min(eb[i],1))))[:,:,None]*ec[i]*eb[i]*np.clip((hz-y)/300,0,1)*c['f_est']; 
            if eb[i]>.10 and len(tit)<700: tit.append((x,y,ker,ef[i],en[i]))
            else: E0[y-1:y+3,x-1:x+3]+=ker
    ci=ci+E0
nub=ns(520,6,7,.45,W*2,H) if c['nubes'] else None
if c['luna']:
    lx,ly,lr,lf=c['luna']; d=np.hypot(X-lx*W,Y-ly*H); cr=ns(lr*.7,8,5); disco=np.clip(lr-d,0,1)*(.62+.6*cr); ci=ci+(disco[:,:,None]*np.float32([1,.96,.86])+np.exp(-d/(lr*3.2))[:,:,None]*np.float32([.6,.75,1])*.10+np.exp(-d/(lr*12))[:,:,None]*np.float32([.4,.55,1])*.035)*lf
nie=[ns(420,20,6,.32,W*2,H),ns(260,21,6,.32,W*2,H)] if c['niebla'] else None
dens=1-np.exp(-np.maximum(Z-c['nz'],0)/c['nl']); dens=cv2.GaussianBlur(dens,(0,0),1.2); ba=np.exp(-np.abs(Y-hz-c['ny'])/c['nh'])
pa=[]; 
if c['nieve']:
    n=c['nieve']; pa=np.stack([rg.random(n),rg.random(n),rg.uniform(.25,1,n)**2,rg.random(n)*6.28,rg.random(n)],1)
gota=np.stack([rg.random(c['ngota']),rg.random(c['ngota']),rg.random(c['ngota'])**1.8,rg.random(c['ngota'])],1) if c['lluvia'] else []; salp=[(rg.random(),rg.random(),rg.random(),int(rg.integers(16,30))) for _ in range(c['nsalp'])]
lu=[(ns(60,70+j)*6.28,rg.integers(9,22)) for j in range(3)]
if c['luciernagas']: lz=rg.random((c['luciernagas'],8))
ss_=lambda x:(lambda v:v*v*(3-2*v))(np.clip(x,0,1))
def cuadro(t):
    w=2*np.pi*t/T; dx,dy,sw=viento(t); mx=X-dx; my=Y-dy
    if c['ondas'] and G.max()>.1:
        pr=np.clip((Y-hz)/(H-hz),.004,1); lg=np.log(pr); s=0;sy=0
        for j,(f,n) in enumerate(((95,9),(150,13),(230,17),(61,5))): s=s+np.sin(lg*f*.42+X/W*(1.5+j*2.2)/pr**.55*.6+agf[j]*5+n*w*(1 if j%2 else -1)); sy=sy+np.sin(lg*f*.55+agf[3-j]*6-n*w)
        k=G*c['ondas']*(1.2+9*pr**.8); mx=mx+s*k*.45; my=my+sy*k*1.5
    f=cv2.remap(I,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); f=np.maximum(f,0); a=np.clip(f[:,:,3:],0,1); f=f[:,:,:3]
    s=sum(np.sin(b-n*w) for b,n in bri)/3; f*=(1+c['brillo']*V*s)[:,:,None]
    if c['ondas'] and G.max()>.1: f*=(1+G*.16*np.sin(lu[0][0]*3+Y*.5/np.clip((Y-hz)/500,.05,3)-lu[0][1]*w))[:,:,None]
    S=ci.copy()
    if c['camino']:
        k,x0=c['camino']; v=np.clip((Y-hz)/(H*.17),0,1.2); f=f+(G*k*np.exp(-((X-x0*W)/(26+190*v))**2)*(.10+1.5*np.clip(vuelta(agl[0],30,0,t)[:,:W]+vuelta(agl[1],-34,0,t)[:,:W]-1.06,0,1)*3)*np.exp(-v*.8))[:,:,None]*np.float32([.8,.88,1.])
    if c['estrellas']:
        for x,y,k,ph,n in tit: S[y-1:y+3,x-1:x+3]+=k*(1+.42*np.sin(ph+n*w))
    if c['aurora']:
        for j,(y0,am,hh,fc,co) in enumerate(c['aurora']):
            xb=X/W; yb=(y0+am*np.sin(xb*3.1+j*2.4+.7*np.sin(w))+am*.30*np.sin(xb*8.3-w+j)+am*.10*np.sin(xb*19+2*w))*H; u=(yb-Y)/(hh*H); ra=.55+.45*vuelta(ray[j],14-9*j,0,t); e=np.where(u>0,np.exp(-np.maximum(u,0)*2.6*(1.7-ra))*ss_(u*5.5),0)*ra**1.6*(.6+.4*np.sin(xb*4+j*3-w)); S+=e[:,:,None]*(np.float32(co)*np.clip(1-u*.9,0,1)[:,:,None]+np.float32([.45,.10,.55])*np.clip(u*.9-.25,0,1)[:,:,None])*fc
    if nub is not None: n=np.clip(vuelta(nub,c['nubes'][1],0,t)[:,:W]-c['nubes'][2],0,1)*c['nubes'][3]; n=np.clip(n,0,1)[:,:,None]; S=S*(1-n*c['nubes'][4])+n*np.float32(c['nubes'][0])
    f=f+S*(1-a)
    if c['refl'] and G.max()>.1: R=cv2.remap(S*(1-I[:,:,3:]),mx,2*hz-my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); f=f+R*(G*c['refl']*np.clip(1.05-.65*(Y-hz)/(H-hz),.2,1))[:,:,None]
    if nie is not None:
        n=.5*vuelta(nie[0],c['nv'],0,t)[:,:W]+.5*vuelta(nie[1],c['nv']*1.7,0,t)[:,:W]; d=np.clip(c['niebla']*(dens*(.35+1.3*n)+ba*c['nb']*np.clip(n*2.2-.55,0,1.2)*np.clip((Z-2)/10,0,1)),0,.96)[:,:,None]; f=f*(1-d)+d*nieC
    for x,y,rr,co,fu,ti in c['halos']:
        d=np.hypot(X-x*W,Y-y*H); pu=1+ti*(np.sin(7*w)+.6*np.sin(17*w+1)+.5*np.sin(29*w+2))/2; f=f+(np.exp(-d/rr)*fu*pu+np.exp(-d/(rr*4.5))*fu*.10)[:,:,None]*np.float32(co)
    f=f*c['expo']
    if len(pa):
        k=np.zeros((H//1,W),np.float32)
        for a0,b0,z,ph,v in pa:
            n=1+int(z*3.99*c['nvel']); yv=((b0+n*t/T)%1)*(H+60)-30; xv=((a0+(.02+.10*z)*np.sin(ph+w)+.03*np.sin(ph*3+3*w))%1)*(W+40)-20+c['nlat']*yv*z; R=.7+3.4*z*c['ntam']; cv2.circle(k,(int((xv%W)*16),int(yv*16)),int(R*16),float(.20+.6*z*v),-1,cv2.LINE_AA,4)
        k=cv2.GaussianBlur(k,(0,0),1.1); f=f+k[:,:,None]*(np.float32(c['ncol'])+cv2.GaussianBlur(cv2.resize(f,(W//8,H//8),interpolation=3),(0,0),9)[...,:].repeat(8,0).repeat(8,1)*1.6)
    if c['lluvia']:
        lz_=cv2.resize(cv2.GaussianBlur(cv2.resize(np.minimum(f,1.2),(W//12,H//12),interpolation=3),(0,0),7),(W,H),interpolation=cv2.INTER_LINEAR)
        k=np.zeros((H,W),np.float32)
        for a0,b0,z,ph in gota:
            nv=int(9+12*z); yv=((b0+nv*t/T)%1)*(H+300)-150; L=22+95*z; xv=(a0*(W+200)-100)-.05*yv; cv2.line(k,(int(xv*16),int(yv*16)),(int((xv-.05*L)*16),int((yv+L)*16)),float(.10+.34*z),1 if z<.75 else 2,cv2.LINE_AA,4)
        k=cv2.GaussianBlur(k,(0,0),.8); f=f+k[:,:,None]*(lz_*1.5+np.float32(c['llcol']))*c['lluvia']
        k=np.zeros((H,W),np.float32)
        for a0,v0,ph,n in salp: # salpicaduras y ondas en el suelo
            u=(ph+n*t/T)%1; y=hz+(H-hz)*(.02+v0**1.6*.98); e=(y-hz)/(H-hz); x=a0*W
            if G.max()>.1 and G[min(int(y),H-1),min(int(x),W-1)]>.5:
                R=(3+44*e)*u**.6*1.0; cv2.ellipse(k,(int(x*16),int(y*16)),(int(R*16),int(R*(.10+.16*e)*16)),0,0,360,float((1-u)**1.5*.55),1,cv2.LINE_AA,4)
            elif u<.25:
                v=u/.25; h=(2+15*e)*np.sin(np.pi*v); w_=(1.5+8*e)*v
                for q_ in(-1,-.3,.4,1): cv2.circle(k,(int((x+q_*w_)*16),int((y-h*(1-.3*abs(q_)))*16)),int((.5+1.1*e)*16),float((1-v)*.55),-1,cv2.LINE_AA,4)
        f=f+cv2.GaussianBlur(k,(0,0),.7)[:,:,None]*(lz_*1.6+np.float32(c['llcol']))*c['lluvia']
    if c['luciernagas']:
        for z in lz:
            x=(z[0]+.05*np.sin(w+z[2]*6.3)+.025*np.sin(3*w+z[3]*6.3))*W; y=(c['luy'][0]+z[1]*c['luy'][1]+.012*np.sin(2*w+z[4]*6.3)+.008*np.sin(5*w+z[5]*6.3))*H; b=max(0,np.sin((2+int(z[6]*3))*w+z[7]*6.3))**3
            if b>.02:
                x0,y0=int(x)-26,int(y)-26
                if x0>0 and y0>0 and x0+53<W and y0+53<H: d=np.hypot(X[y0:y0+53,x0:x0+53]-x,Y[y0:y0+53,x0:x0+53]-y); f[y0:y0+53,x0:x0+53]+=((np.exp(-(d/2.0)**2)*1.1+np.exp(-d/6.5)*.16)*b*np.clip(1-d/26,0,1))[:,:,None]*np.float32([.85,1,.25])
    # película: brillo de luces, viñeta, curva y grano
    m=cv2.resize(np.maximum(f-.55,0),(W//6,H//6),interpolation=3); f=f+cv2.resize(cv2.GaussianBlur(m,(0,0),9),(W,H))*.35; f=f*vin; f=np.maximum(f,0); f=f*f/(f+c['toe']); f=1-np.exp(-f*1.25); f=np.clip(f,0,1)**(1/2.2)
    g=cv2.GaussianBlur(gr.normal(0,1,(H,W)).astype(np.float32),(0,0),.7)*c['grano']; return (np.clip(f+g[:,:,None]*(1-.5*f)+gr.uniform(-.5,.5,(H,W,1))/255,0,1)*255+.5).astype(np.uint8)
gr=np.random.default_rng(1); vin=(1-.42*np.clip(np.hypot((X-W/2)/W*1.15,(Y-H*.47)/H)-.25,0,1)*1.6)[:,:,None]; agl=[ns(34,80+j,3,.13,W*2,H) for j in range(2)]; agf=[ns(330,40+j,2,.35) for j in range(4)]; ray=[cv2.resize(np.random.default_rng(30+j).random((1,W//9+2),np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*.6+cv2.resize(np.random.default_rng(60+j).random((1,W//60+2),np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*.4 for j in range(3)]; nieC=np.float32(c['ncielo'])
if c.get('nluz'): nieC=nieC+sum(np.exp(-np.hypot((X-x*W),(Y-y*H))/r_)[:,:,None]*np.float32(co)*fu for x,y,r_,co,fu in c['nluz'])
if solo is not None: cv2.imwrite(sal,np.hstack([cuadro(t) for t in solo])[:,:,::-1])
else:
    r_,m_=map(int,sys.argv[4].split(',')) if len(sys.argv)>4 else (0,1); n=int(T*FPS)
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sal],stdin=subprocess.PIPE)
    for k in range(n*r_//m_,n*(r_+1)//m_): ff.stdin.write(cuadro(k/FPS).tobytes())
    ff.stdin.close(); ff.wait(); print(q,r_,'ok',flush=True)
