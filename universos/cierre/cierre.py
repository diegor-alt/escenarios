# cierre para los vídeos del universo: galaxia -> colapso -> supernova -> "Opus 5.6". python cierre.py dir [f,f,..]
import sys,os,math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
H0=os.path.dirname(os.path.abspath(__file__)); W,H,FPS=1080,1920,30; END=7.0; N=int(END*FPS); SS=2; F=1500.; CY=868.; TB=1.72
rg=np.random.default_rng(3); f32=np.float32
def ss(x,a=0.,b=1.): x=np.clip((x-a)/(b-a),0,1); return x*x*x*(x*(6*x-15)+10)
def font(w,s): return ImageFont.truetype(f'{H0}/Jost-{w}.ttf',s)
def txt(s,w,sz,y,k=1):
    im=Image.new('L',(W*k,H*k),0); ImageDraw.Draw(im).text((W*k/2,y*k),s,font=font(w,sz*k),fill=255,anchor='mm'); return np.asarray(im,f32)/255
T1=txt('Opus 5.6',300,236,CY); T0=txt('Esto es lo que puede crear',400,70,662)
# ---- partículas
nA,nB,nC=420000,1500000,26000
def dirs(n): v=rg.normal(0,1,(n,3)).astype(f32); return v/np.linalg.norm(v,axis=1,keepdims=True)
def galaxia(n):
    r=np.abs(rg.gamma(2.1,.36,n)).astype(f32); r=np.minimum(r,3.6); b=rg.random(n)<.13; arm=rg.integers(0,2,n)*math.pi; sp=rg.normal(0,1,n)*(.20+.13*r)*np.where(rg.random(n)<.34,2.8,1); sp+=.16*np.sin(r*17+arm*3)+.10*np.sin(r*41+1)
    a=arm+2.35*np.log(r+.13)+sp; z=rg.normal(0,1,n)*.035*(1+.5*r); r2=np.where(b,np.abs(rg.normal(0,.16,n)),r); z=np.where(b,rg.normal(0,.10,n),z); a=np.where(b,rg.random(n)*6.283,a)
    c=np.stack([.30+.95*np.exp(-r2*2.6)+.10*r2,.42+.62*np.exp(-r2*2.4),1.05-.45*np.exp(-r2*2.2)],1); hot=rg.random(n)<.035*(r2>.4); c[hot]=(1.7,.35,.75); c*=np.where(rg.random(n)<.012,14,1)[:,None]; po=np.sin(a*2-4.7*np.log(r+.13)-.62)*np.clip(r*2.2,0,1); c*=np.where(b,1,np.clip(1.05-.75*np.clip(po,0,1)*(np.sin(r*23+a*5)*.35+.65),.12,2))[:,None]; c*=(1+1.1*np.clip(r-.6,0,1.6))[:,None]
    return r2.astype(f32),a.astype(f32),z.astype(f32),c.astype(f32)
gr,ga,gz,gc=galaxia(nA+nB)
# destino: las letras
ys,xs=np.nonzero(txt('Opus 5.6',300,236,CY,2)>.5); k=rg.integers(0,len(xs),nA); D=4.0
TG=np.stack([(xs[k]/2+rg.random(nA)*.5-W/2)*D/F,(ys[k]/2+rg.random(nA)*.5-CY)*D/F,rg.normal(0,.012,nA)],1).astype(f32); dA=dirs(nA); rA=(.35+1.5*rg.random(nA)**.7).astype(f32); wA=dirs(nA)
hA=(rg.random(nA)*.42+.34*(TG[:,0]/1.3+.5)).astype(f32)
# seda: láminas esféricas plegadas por un campo suave -> filamentos
dB=dirs(nB); cap=rg.choice(4,nB,p=[.22,.24,.27,.27]); rB=np.array([.62,.82,.98,1.12],f32)[cap]+rg.normal(0,.004,nB).astype(f32)
def campo(p,seed,o=5):
    q=np.random.default_rng(seed); s=np.zeros_like(p); fr=1.5; am=1.
    for i in range(o):
        for j in range(4):
            d=q.normal(0,1,3); d/=np.linalg.norm(d); e=np.cross(d,q.normal(0,1,3)); e/=np.linalg.norm(e); s+=am*.5*np.sin((p@(d*fr).astype(f32))+q.random()*6.28)[:,None]*e.astype(f32)
        p=p+s*.35; fr*=1.9; am*=.52
    return s.astype(f32)
wB=campo(dB*rB[:,None]*1.7,1,6); w2=campo(dB*3.4+wB*.5+cap[:,None]*3.1,2,5); l=np.linalg.norm(w2,axis=1); l=(l-l.min())/(l.max()-l.min())
PAL=np.array([[1.5,.62,.20],[1.25,.40,.42],[.45,.55,1.25],[.18,.70,1.15]],f32); mz=np.clip(cap[:,None]/3+w2[:,:1]*.22,0,.999)*3; i0=mz[:,0].astype(int); cB=(PAL[i0]*(1-(mz-i0[:,None]))+PAL[np.minimum(i0+1,3)]*(mz-i0[:,None]))*(.20+2.6*l[:,None]**2.4)
dC=dirs(nC); dC[:,2]=-np.abs(dC[:,2]); rC=(2+9*rg.random(nC)).astype(f32); cC=np.where(rg.random((nC,1))<.5,np.array([[1.,.8,.55]]),np.array([[.6,.8,1.3]])).astype(f32)*(.3+2*rg.random((nC,1))**4).astype(f32)
nS=5200; sx=rg.random(nS)*1.2-.1; sy=rg.random(nS)*1.2-.1; sb=(.02+.9*rg.random(nS)**9).astype(f32); sc=(np.array([1,1,1.],f32)+rg.normal(0,.16,(nS,3)).astype(f32))
def giro(p,ax,a):
    c,s=math.cos(a),math.sin(a); o=p.copy(); i,j=[(1,2),(0,2),(0,1)][ax]; o[:,i]=c*p[:,i]-s*p[:,j]; o[:,j]=s*p[:,i]+c*p[:,j]; return o
def splat(B,p,c,g,cam):
    z=p[:,2]+cam; ok=z>.12; x=(p[:,0]*F/np.maximum(z,.1)+W/2)*SS; y=(p[:,1]*F/np.maximum(z,.1)+CY)*SS; ok&=(x>=0)&(x<W*SS)&(y>=0)&(y<H*SS); i=(y[ok].astype(np.int64)*W*SS+x[ok].astype(np.int64)); g=(g[ok] if isinstance(g,np.ndarray) else g)*np.minimum(4,(D/z[ok])**1.0)
    for q in range(3): B[...,q]+=np.bincount(i,weights=c[ok,q]*g,minlength=W*H*SS*SS).reshape(H*SS,W*SS).astype(f32)
yy,xx=np.mgrid[0:H,0:W].astype(f32); vig=(1-.38*np.clip(((xx/W-.5)**2*1.2+(yy/H-.5)**2)*2,0,1.4)**1.2)[...,None]
def gal(t,sel):
    c=float(ss(t,1.02,TB)); r=gr[sel]*(1-c)**1.6*(.55+.45*ss(t,0,1.1))+.002; a=ga[sel]+.55*t+(1.1*t*t*.35+5.5*c*c)/(gr[sel]+.35); p=np.stack([r*np.cos(a),r*np.sin(a),gz[sel]*(1-c)],1).astype(f32); p=giro(p,0,math.radians(64-10*t)); return giro(p,2,-.42+.05*t)
def capas(t):
    B=np.zeros((H*SS,W*SS,3),f32); u=t-TB
    if u<=0:
        c=float(ss(t,1.02,TB)); a=float(ss(t,.02,.75)); g=.030*a*(1+1.2*c)*SS*SS; splat(B,gal(t,slice(None)),gc,g,D*1.12-.75*t+ .2*c); return B
    k=float(1-math.exp(-u/.33)); R=.10+1.55*k+.13*u; cam=D+.0
    # letras
    s=ss(u,.30+hA,1.05+hA)[:,None].astype(f32); e=dA*(rA*(1-math.exp(-u/.16))*1.25)[:,None]*np.array([1,1.25,1],f32)+wA*.10*u; tw=(1-s)*s*1.6; q=TG+np.stack([-(TG[:,1]),TG[:,0],0*TG[:,0]],1)*tw+wA*(.05*(1-s)**2)
    p=e*(1-s)+q*s; fin=float(1-ss(u,1.7,2.6)); ca=np.array([1.15,.80,.50],f32)*(1-s)+np.array([1.,.93,.86],f32)*s; splat(B,p,ca,.075*SS*SS*(.12+.88*fin)*min(1,u/.05)*(1+2.5*math.exp(-u/.12)),cam)
    # seda
    am=.10+.34*k+.05*u; P=dB*(rB*R)[:,None]+wB*(am*R*.95)+w2*(.17*R*k); P[:,1]*=1.22; P=giro(P,1,.35+.10*u); P=giro(P,2,.3+.03*u); P[:,2]+=1.15; splat(B,P,cB,.085*SS*SS*(1.*math.exp(-u/.8)+.50)*(1+2*math.exp(-u/.10)),cam)
    return B
def _ciudades():
    n=2048; T=np.zeros((n,n),f32); q=np.random.default_rng(8)
    for s,a in((90,1.),(34,.8),(13,.6),(5,.45)): z=cv2.GaussianBlur(q.normal(0,1,(n,n)).astype(f32),(0,0),s); T+=a*z/z.std()
    T/=T.std(); tie=1/(1+np.exp(-(T-.15)*7)); C=np.zeros((n,n),f32); red=np.zeros((n,n),np.uint8); pc=[]
    for i in range(2600):
        x,y=q.integers(0,n,2)
        if tie[y,x]<.6: continue
        g=q.random()**5; m=int(14+900*g); e=3+26*g; X=(x+q.standard_t(3,m)*e*.5).astype(int)%n; Y=(y+q.standard_t(3,m)*e*.5).astype(int)%n; np.add.at(C,(Y,X),.35+q.random(m)); pc.append((x,y))
    pc=np.array(pc)
    for i in range(len(pc)):
        d=np.hypot(*(pc-pc[i]).T)
        for j in np.argsort(d)[1:3]:
            if d[j]<120: m_=(pc[i]+pc[j])//2+q.integers(-9,9,2); cv2.polylines(red,[np.array([pc[i],m_,pc[j]],np.int32)],False,255,1,cv2.LINE_AA)
    C=cv2.GaussianBlur(C,(0,0),.55)+cv2.GaussianBlur(C,(0,0),3)*.6+red.astype(f32)/255*.10*tie; nu=cv2.GaussianBlur(np.clip(T*.5+.2,0,1),(0,0),2); return C,nu
CIU,NUB=_ciudades()
def chispas(t):
    B=np.zeros((H*SS,W*SS,3),f32); K=26; q=[]
    for i in range(K):
        u=t-TB+(i/K-.3)*.9/FPS
        if u>.004: q.append(dC*(rC*(1-math.exp(-u/.55)))[:,None]*np.array([.8,1.1,1],f32))
    if q: splat(B,np.concatenate(q),np.tile(cC,(len(q),1)),2.6*SS*SS*math.exp(-max(0,t-TB)/.5)/K,D)
    return B
def planeta(L,t):
    u=t-TB; r=float(ss(u,.25,2.7)); top=2230-840*r-14*max(0,u-2.4); Rp=2350.; d=np.hypot(xx-W/2,yy-(top+Rp))-Rp; amb=float(ss(u,.2,2.4)); hx=np.exp(-((xx-W/2)/430)**2)+.10*np.exp(-((xx-W/2)/900)**2)
    m=1/(1+np.exp(np.clip(d/.9,-30,30))); L=L*(1-m)[...,None]
    o=np.maximum(d,0); i=np.maximum(-d,0); at=(np.exp(-o/7)[...,None]*np.array([.75,.92,1.25],f32)*1.25+np.exp(-o/30)[...,None]*np.array([.16,.42,1.1],f32)*.62+np.exp(-o/110)[...,None]*np.array([.10,.17,.42],f32)*.35)*(1-m)[...,None]+(np.exp(-i/16)[...,None]*np.array([.18,.44,1.],f32)*.62+np.exp(-i/75)[...,None]*np.array([.03,.10,.30],f32)*.5)*m[...,None]
    L=L+at*(hx*amb)[...,None]
    nx=np.clip((xx-W/2)/Rp,-1,1); ny=np.clip((top+Rp-yy)/Rp,-1,1); nz=np.sqrt(np.clip(1-nx*nx-ny*ny,0,1)); la=np.arcsin(np.clip(ny*.80-nz*.60,-1,1)); lo=np.arctan2(nx,ny*.60+nz*.80); K=1500.; X=((lo*K+900)%2048).astype(f32); Y=((-la*K+t*9+1700)%2048).astype(f32)
    ci=cv2.remap(CIU,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); nu=cv2.remap(NUB,(X+400)%2048,(Y+t*3)%2048,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); L=L+(ci*m*(1-np.exp(-i/45))*amb*(1-.6*nu))[...,None]*np.array([1.25,.72,.32],f32)*1.15+(nu*m*np.exp(-i/120)*hx*amb)[...,None]*np.array([.10,.17,.30],f32)+(nu*m*amb*.012)[...,None]*np.array([.6,.8,1.2],f32)
    s=float(ss(u,1.5,2.7)); ry=np.hypot(xx-W/2,(yy-top)*1.0); an=np.arctan2(yy-top,xx-W/2)
    sol=np.exp(-ry/16)*9+np.exp(-ry/62)*.9+np.exp(-ry/230)*.13; ra=(np.abs(np.cos(an*2+.62))**2200+.55*np.abs(np.cos(an*3+.2))**1600+.35*np.abs(np.cos(an*7+1.1))**700)*np.exp(-ry/120)*1.0; st=np.exp(-np.abs(yy-top)/2.6)*np.exp(-np.abs(xx-W/2)/330)*1.5; occ=1-.86*m*(1-np.exp(-i/26))
    return L+((sol+ra)*occ)[...,None]*np.array([1.,.86,.66],f32)*s+(st*s)[...,None]*np.array([.55,.75,1.2],f32),top
def nave(t,f):
    fast=(TB-.35<t<TB+.75); n=5 if fast else 2; B=sum(capas(t+(i/n-.25)*.55/FPS) for i in range(n))/n
    if TB<t<TB+2.6: B+=chispas(t)
    L=cv2.resize(B,(W,H),interpolation=cv2.INTER_AREA); L=cv2.GaussianBlur(L,(0,0),.62)
    z=1+.02*t; S=np.zeros((H,W,3),f32); X=(((sx-.5)*z+.5)*W); Y=(((sy-.45)*z+.45)*H); ok=(X>1)&(X<W-2)&(Y>1)&(Y<H-2); X,Y,b,c=X[ok],Y[ok],sb[ok]*(.85+.15*np.sin(t*5+sx[ok]*99)),sc[ok]; x0=X.astype(int); y0=Y.astype(int); fx,fy=X-x0,Y-y0
    for dx,dy,wg in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)): np.add.at(S,(y0+dy,x0+dx),c*(b*wg)[:,None])
    L+=cv2.GaussianBlur(S,(0,0),.8)*2.6*float(ss(t,.0,.5)); u=t-TB
    # núcleo y fogonazo
    r=np.hypot(xx-W/2,yy-CY); co=float(ss(t,1.15,TB)) if u<0 else math.exp(-u/.16)
    L+=(np.exp(-r/(10+20*co))*14*co+np.exp(-r/130)*1.5*co+np.exp(-np.abs(yy-CY)/3.)*np.exp(-np.abs(xx-W/2)/(420*co+20))*3*co)[...,None]*np.array([1.,.93,.88],f32)
    if u>0:
        L+=(np.array([1.,.90,.78],f32)*3.4*np.exp(-r/900)[...,None]+np.array([.45,.6,1.],f32)*.5)*math.exp(-u/.07); q=2300*u**.8; w=9+34*u; L+=np.stack([np.exp(-((r-q+j*w*.8)/w)**2)+.10*np.exp(-np.clip(q-r,0,9e9)/(90+260*u))*(r<q) for j in(-1,0,1)],-1)*.8*max(0,1-u/.75)**2*np.array([.75,.9,1.2],f32); L,top=planeta(L,t)
    return L
BL=((5,.30),(16,.22),(48,.16))
def cuadro(f):
    t=f/FPS; u=t-TB; L=nave(t,f)
    a=float(ss(u,1.25,2.0)); 
    if a>0:
        gx=xx+(yy-CY)*.35; gl=math.fmod(1,2); sw=np.exp(-((gx-(-200+1500*float(ss(u,2.7,3.9))))/70)**2)*(1 if 2.7<u<3.9 else 0); luz=.80+.28*np.clip((yy-CY)/110,-1,1)+1.6*sw; v=np.clip((yy-CY)/90,-1,1)*.5+.5; w_=v*float(ss(u,1.7,2.8)); col=np.stack([luz*(.93+.12*w_),luz*(.965-.03*w_),luz*(1.03-.20*w_)],-1); m=(T1*a)[...,None]; L=L*(1-m)+m*col*1.05
        L*=1-.35*(cv2.GaussianBlur(T1,(0,0),30)*a)[...,None]*(1-m)
    b=float(ss(u,1.55,2.15))
    if b>0: s=cv2.GaussianBlur(T0,(0,0),max(.01,6*(1-b))) if b<1 else T0; m=(s*b)[...,None]; L=L*(1-.6*np.clip(cv2.GaussianBlur(T0,(0,0),24)*1.6,0,1)*b)[...,None]; L=L*(1-m)+m*.93
    q=cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA); hi=np.clip(q-.5,0,8); bl=sum(w*cv2.GaussianBlur(hi,(0,0),s/1.6) for s,w in BL); L=L+cv2.resize(bl,(W,H),interpolation=cv2.INTER_CUBIC).clip(0)
    if 0<u<.6: # golpe de cámara y aberración
        k=(1-u/.6)**2; z=1-.03*k; mx=(W/2+(xx-W/2)*z+12*k*math.sin(u*95)); my=(CY+(yy-CY)*z+12*k*math.cos(u*80)); o=[]
        for c,g in((0,1),(1,0),(2,-1)): e=1+g*.010*k; o.append(cv2.remap(L[...,c],(W/2+(mx-W/2)*e).astype(f32),(CY+(my-CY)*e).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101))
        L=np.stack(o,-1)
    L=L*vig*float(1-ss(t,END-.55,END-.05)); x=L*1.05; o=np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)**(1/2.2)
    g=cv2.GaussianBlur(np.random.default_rng(f).normal(0,1,(H,W)).astype(f32),(0,0),.7)*1.6; l=o.mean(2); o=o+(g*(.004+.03*l*(1-l)))[...,None]
    return (np.clip(o,0,1)*255+np.random.default_rng(f+999).random((H,W,1))).clip(0,255).astype(np.uint8)[...,::-1]
if __name__=='__main__':
    d=sys.argv[1]; os.makedirs(d,exist_ok=True); cv2.setNumThreads(1); a=sys.argv[2]
    F_=range(int(a[1:].split('/')[0]),N,int(a.split('/')[1])) if a[0]=='m' else [int(x) for x in a.split(',')]
    for f in F_:
        p=f'{d}/{f:04d}.png'
        if not os.path.exists(p): cv2.imwrite(p+'.tmp.png',cuadro(f)); os.rename(p+'.tmp.png',p)
