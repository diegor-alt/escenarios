# Cámara fija: la foto entera tal cual y solo se mueven un poco nubes, niebla, pinos, hierbas y agua.
# quieto.py foto salida [t,t,... | v] [cada]
import sys,cv2,numpy as np,subprocess
cv2.setNumThreads(1); q=int(sys.argv[1]); T,FPS,TX,PRE=15.,30,4.6,96; N=int(T*FPS); D='/home/user/montes/f/'; pi2=2*np.pi
B0=np.load(D+f'b{q}.npy').astype(np.float32); H,W=B0.shape[:2]; E=W/1080.; V,U=np.mgrid[0:H,0:W].astype(np.float32)
KX={1:493/490.}.get(q,1.) # la 1 va recortada 3 px por la derecha (borde manchado)
ss=lambda x:(lambda v:v*v*(3-2*v))(np.clip(x,0,1)); G=lambda z,s:cv2.GaussianBlur(z,(0,0),s)
def li(p): p=np.float32(p)*KX; return np.interp(np.arange(W),p[:,0],p[:,1]).astype(np.float32)
def pol(p,b): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(np.float32(p)*KX)],255); return G(m.astype(np.float32)/255,b)
def modos(n,l0,l1,vx,s,df=.05,an=1.,pw=.7): # suma de ondas periódica en T, arrastrada por el viento a vx px/s
    r=np.random.default_rng(s); l=np.exp(r.uniform(np.log(l0),np.log(l1),n)); a=r.uniform(0,pi2,n); kx=pi2/l*np.cos(a); ky=pi2/l*np.sin(a)*an; f=kx*vx/pi2+r.uniform(-1,1,n)*df; A=l**pw; return kx,ky,pi2*np.round(f*T)/T,r.uniform(0,pi2,n),A/np.sqrt((A**2).sum()/2)
def campo(M,t,g,y0=0,y1=None):
    kx,ky,w,p,a=M; y1=H if y1 is None else y1; x=np.arange(0,W+2*g,g); y=np.arange(y0,y1+2*g,g); X=np.exp(1j*np.outer(x,kx)); Y=np.exp(1j*(np.outer(y,ky)+p-w*t))*a; c=(Y@X.T).real.astype(np.float32); return cv2.remap(c,U[:y1-y0]/g,V[:y1-y0]/g,1)
def serie(t,ms,s): r=np.random.default_rng(s); a=1/np.sqrt(len(ms)/2); return sum(a*np.cos(pi2*m*t/T+r.uniform(0,pi2)) for m in ms)
def guiada(m,I,r,e):
    b=lambda z:cv2.blur(z,(2*r+1,2*r+1)); mi,mm=b(I),b(m); a=(b(I*m)-mi*mm)/(b(I*I)-mi*mi+e); return b(a)*I+b(mm-a*mi)
def recorte(yl,arriba=True,ba=13): # separa cielo y montaña con la silueta aproximada + color real
    d=(yl[None]-V)*(1 if arriba else -1); tr=np.where(d>ba,cv2.GC_FGD,np.where(d<-ba,cv2.GC_BGD,np.where(d>0,cv2.GC_PR_FGD,cv2.GC_PR_BGD))).astype(np.uint8); far=np.abs(d)>230; I=B0.clip(0,255).astype(np.uint8); c=d>-230; ys=np.where(c.any(1))[0]; a,b=ys[0],ys[-1]+1
    z=tr[a:b].copy(); cv2.grabCut(I[a:b],z,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK); m=np.zeros((H,W),np.float32); m[a:b]=((z==1)|(z==3)); g=cv2.cvtColor(I,6).astype(np.float32)/255; m=guiada(m,g,3,2e-4); return ss((m-.06)/.88)
def rellena(I,m): # cielo prolongado por detrás de la montaña
    ok=(cv2.erode((m>.99).astype(np.uint8),np.ones((13,13),np.uint8))).astype(np.float32); F=I.copy(); hecho=ok>0; pend=~hecho
    for s in(4,8,16,32,64):
        w=G(ok,s); f=G(I*ok[...,None],s)/np.maximum(w,1e-6)[...,None]; z=pend&(w>.12); F[z]=f[z]; pend&=~z
    F[pend]=I[pend]; k=(~hecho).astype(np.float32); return F*(1-G(k,1.5)[...,None])+G(F,1.5)*G(k,1.5)[...,None]
# ---------- cada foto ----------
cie=None; nie=None; agu=None; hier=[]; luces=[]; somb=None; refl=None
if q==1:
    cr=[(0,268),(60,285),(100,262),(120,240),(150,245),(190,245),(215,262),(235,245),(260,235),(290,230),(310,226),(325,245),(350,262),(365,285),(380,300),(392,292),(405,305),(425,330),(440,355),(445,362),(455,362),(478,355),(490,335),(497,305),(503,288),(512,305),(525,300),(540,287),(552,300),(560,310),(580,293),(595,285),(612,310),(630,340),(650,362),(660,375),(668,355),(675,372),(682,400),(700,418),(740,435),(770,448),(800,460),(840,465),(850,440),(873,378),(890,420),(905,450),(910,385),(940,355),(970,385),(985,370),(995,330),(1010,300),(1026,275),(1042,300),(1055,350),(1065,330),(1090,315)]
    m=recorte(li(cr))*(1-pol([(648,392),(656,352),(668,334),(686,342),(700,396),(716,424),(650,424)],2)); at=1-ss((U-800)/80)*ss((V-215)/80); cie=dict(m=m,v=(12.,-1.1),at=np.ones((H,W),np.float32),ev=7.,y=(0,500),yh=563*KX,br=.03)
    top=li([(0,330),(60,380),(145,345),(190,370),(250,395),(300,385),(350,430),(420,445),(480,440),(540,440),(620,450),(645,440),(700,480),(760,470),(830,470),(845,455),(873,385),(905,440),(940,360),(975,385),(1000,310),(1026,278),(1050,330),(1090,320)]); bas=li([(0,560),(150,575),(355,588),(420,575),(840,572),(1090,570)]); amp=li([(0,1.8),(400,1.6),(800,1.3),(850,2.1),(1090,2.7)])/KX; vh=563*KX; refl=vh
    F=pol([(-40,275),(100,300),(130,335),(250,350),(300,395),(420,422),(560,438),(700,432),(830,468),(840,500),(600,482),(420,470),(200,405),(100,405),(-40,390)],20); nie=dict(F=F,k=.5,k2=8.,v=14.)
    P=[(-40,592),(150,590),(355,594),(400,587),(500,581),(700,581),(765,592),(745,601),(800,612),(870,630),(900,650),(1000,668),(1010,690),(1000,712),(970,735),(950,770),(960,790),(920,815),(880,850),(850,880),(860,905),(850,925),(780,940),(720,965),(690,990),(670,988),(640,980),(580,980),(530,1005),(490,1030),(450,1075),(390,1095),(370,1112),(330,1128),(250,1136),(210,1160),(215,1200),(180,1230),(120,1220),(60,1253),(15,1288),(-40,1330)]
    z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[np.int32(np.float32(P)*KX)],1); d=cv2.distanceTransform(z,cv2.DIST_L2,5); xb=np.interp(V[:,0],[590,690,745,800,900,1400],[650,710,700,650,660,660])[:,None]*KX; agu=dict(M=ss((d-2)/16)*(1-.72*ss((U-xb)/80)),f=975*KX,h=2.,g=(.0021,.0013),kf=.075,bl=.22,cx=W/2)
    hier=[(662,1108,100,3.2,.93,16),(492,1176,62,1.9,1.13,9),(781,996,58,1.9,1.07,10),(570,1140,34,1.1,1.2,10)]; luces=[(965,432,120,.035,(2,3,5),11)]
if q==2:
    vh=789.; refl=vh
    cr=[(0,405),(15,415),(40,430),(65,432),(85,410),(100,398),(140,400),(155,380),(175,352),(200,342),(240,345),(300,345),(340,335),(370,330),(400,335),(405,315),(425,312),(443,305),(460,330),(480,350),(492,340),(500,362),(515,365),(520,380),(540,395),(552,410),(560,385),(575,390),(590,415),(610,440),(630,465),(640,490),(650,492),(690,480),(705,450),(722,420),(725,385),(740,380),(765,395),(780,375),(793,362),(810,380),(820,398),(833,398),(845,370),(862,362),(880,355),(900,372),(910,400),(930,420),(960,455),(975,465),(990,460),(1008,447),(1020,480),(1035,520),(1060,535),(1080,545)]
    ce=[(0,1165),(20,1165),(50,1145),(75,1160),(90,1185),(125,1180),(150,1205),(170,1235),(250,1240),(300,1245),(370,1252),(405,1265),(415,1275),(460,1275),(465,1245),(490,1240),(505,1225),(520,1195),(545,1165),(570,1190),(600,1160),(620,1135),(650,1120),(665,1090),(690,1095),(705,1110),(720,1130),(735,1180),(755,1195),(790,1185),(805,1212),(830,1190),(855,1180),(870,1205),(890,1218),(915,1210),(930,1175),(950,1140),(975,1110),(1000,1100),(1030,1115),(1040,1085),(1060,1060),(1080,1050)]
    m=np.maximum(recorte(li(cr)),recorte(li(ce),False,16)); cie=dict(m=m,v=(8.5,-.5),at=np.ones((H,W),np.float32),ev=5.,y=(0,H),yh=789.,br=.02)
    top=li([(0,440),(60,470),(130,465),(200,530),(275,468),(340,540),(385,505),(445,475),(520,540),(600,515),(645,505),(690,545),(735,570),(775,505),(830,570),(868,510),(930,590),(990,555),(1030,525),(1080,545)]); bas=li([(0,785),(1080,792)]); amp=li([(0,2.3),(540,2.7),(1080,2.3)])
    ori=li([(0,822),(330,824),(500,830),(1080,834)]); agu=dict(M=ss((V-ori-2)/22),f=1158.,h=1.6,g=(.0026,.0016),kf=.06,bl=.2,cx=W/2)
if q==3:
    cr=li([(0,650),(150,640),(195,600),(245,510),(270,492),(345,495),(405,515),(440,590),(483,600),(520,545),(545,520),(600,488),(640,455),(680,460),(740,478),(885,485),(920,528),(975,528),(1030,503),(1080,495)]); r=np.hypot(U-313,V-493); at=ss((cr[None]-14-V)/110); cie=dict(m=ss((cr[None]-6-V)/12),v=(15.,-1.),at=at,ev=13.,y=(0,640),br=.05,yh=700.,disco=(313,493))
    top=li([(0,770),(60,780),(130,735),(165,745),(215,750),(270,725),(310,740),(375,700),(460,720),(520,730),(550,690),(610,700),(650,660),(700,680),(745,660),(790,640),(840,650),(890,690),(940,600),(1000,540),(1080,505)]); bas=li([(0,900),(200,903),(300,905),(460,900),(520,912),(620,885),(720,895),(770,910),(885,898),(950,840),(1000,850),(1080,850)]); amp=li([(0,2.4),(600,2.8),(850,2.7),(960,1.9),(1080,1.8)]); vh=894.
    F=pol([(-60,560),(150,600),(200,540),(255,505),(300,525),(420,540),(470,600),(500,560),(560,530),(640,490),(720,475),(880,495),(910,560),(880,602),(740,602),(600,570),(500,650),(430,690),(300,690),(150,690),(-60,745)],24); nie=dict(F=F,k=.62,k2=7.5,v=17.); luces=[]
if q==4:
    top=li([(0,440),(100,500),(200,430),(260,460),(340,460),(420,520),(490,420),(560,470),(620,490),(700,520),(750,500),(820,505),(900,560),(960,520),(1050,520),(1110,530),(1200,590),(1320,560),(1400,580),(1520,590),(1600,600),(1700,640),(1850,640),(1950,640),(2050,660),(2200,680),(2330,660),(2450,680),(2520,660),(2576,560)]); bas=li([(0,808),(560,795),(860,815),(1320,812),(1600,812),(1800,820),(2576,825)]); amp=li([(0,3.7),(1200,3.6),(1800,2.8),(2576,3.1)]); vh=815.
    somb=pol([(-60,828),(1480,826),(1600,842),(950,905),(-60,945)],14)*3.2; luces=[(1842,465,150,.03,(2,3,5),4)]
# ---------- pinos: cada uno oscila a su ritmo, empujado por la misma racha ----------
al=(bas[None]-V)/np.maximum(bas-top,1)[None]; so=(26 if q<4 else 48)*E; perf=np.where(V>=top[None],np.clip(al,0,1)**1.6,np.exp(-((top[None]-V)/so)**2*.9))*amp[None]*E; perf=np.where(V>bas[None]+2,0,perf)
arb=np.where(V>=top[None],ss(al*4),np.exp(-((top[None]-V)/so)**2*.9)); arb=np.where(V>bas[None],0,arb).astype(np.float32)
if refl: # el reflejo de los pinos acompaña
    yy=2*refl-V; dentro=(yy>=0)&(yy<refl)&(V>refl+8); Y=np.clip(yy,0,H-1).astype(np.float32); perf=np.where(dentro,cv2.remap(perf.astype(np.float32),U,Y,1)*.9,perf); arb=np.where(dentro,cv2.remap(arb,U,Y,1)*.5,arb)
if q==4: # solo se mueve lo que es árbol: la roca, la nieve y el cielo de detrás se quedan quietos
    b_,g_,r_=cv2.split(G(B0,1.)); l_=.114*b_+.587*g_+.299*r_; MA=(((r_-b_>-6)&(l_<112))|(l_<46)).astype(np.uint8); MA=cv2.morphologyEx(cv2.medianBlur(MA*255,5),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)).astype(np.float32)/255; roca=pol([(-40,300),(60,300),(135,420),(135,490),(60,470),(-40,450)],3); MA=ss((G(MA,4)-.28)/.45)*(1-roca); MA=np.where(V<li([(0,425),(250,419),(430,412),(480,424),(560,452),(620,480),(700,489),(800,499),(1000,499),(1060,493),(1100,500),(1300,535),(1420,560),(1700,592),(1950,610),(2300,640),(2480,600),(2576,490)])[None],0,MA).astype(np.float32); MA=G(cv2.dilate(MA,cv2.getStructuringElement(2,(11,11))),6); perf=perf*MA; arb=arb*MA
perf=G(perf.astype(np.float32),2.5*E if q<4 else 2.); arb=G(arb.astype(np.float32),3*E if q<4 else 2.); R=np.random.default_rng(40+q); sep=46*E; xt=np.arange(-sep,W+sep,sep)+R.uniform(-.3,.3,len(np.arange(-sep,W+sep,sep)))*sep; nt=len(xt); m0=R.integers(3,7,nt); fa=R.uniform(0,pi2,(nt,3)); aa=R.rayleigh(.75,(nt,3)); wx=np.exp(-((np.arange(W)[:,None]-xt[None])/(sep*.62))**2); wx=(wx/wx.sum(1,keepdims=True)).astype(np.float32)
Mg=modos(9,420*E,1500*E,85*E,60+q,.04,0.); Mh=modos(60,17*E,60*E,9*E,70+q,.75,1.,.4); Mv=modos(60,17*E,60*E,-6*E,90+q,.75,1.,.4)
mv_=(perf>.004)|(arb>.004)
if somb is not None: mv_|=somb>.004
fl=np.where(mv_.any(1))[0]; r0=max(0,int(fl[0])-4); r1=H if (agu or hier) else min(H,int(fl[-1])+4); perf=perf[r0:r1]; arb=arb[r0:r1]
def racha(t): kx,_,w,p,a=Mg; return (a*np.cos(np.outer(np.arange(W),kx)-w*t+p)).sum(1).astype(np.float32) # -2..2
def pinos(t):
    g=racha(t); o=sum(aa[:,i]*np.cos(pi2*(m0-1+i)*t/T+fa[:,i]) for i in range(3)); fu=.62+.38*np.tanh(g); tip=(wx@o.astype(np.float32))*.62*fu+.55*g*.6; tip=1.55*np.tanh(tip/1.55); hj=(.35+.25*np.clip(g,-1,1.5))*E
    return perf*tip[None]+arb*hj[None]*campo(Mh,t,5*max(1,round(E)),r0,r1),arb*hj[None]*.7*campo(Mv,t,5*max(1,round(E)),r0,r1)
# ---------- nubes ----------
def pintado(n,h): # cielo entero generado a partir de la propia foto; solo se usa lo que tapa la montaña
    o=cv2.imread(f'/home/user/montes/f/cie{n}_o.png'); o=cv2.resize(o,(1080,568),interpolation=cv2.INTER_CUBIC).astype(np.float32); z=np.zeros((h,W,3),np.float32); k=min(h,568); z[:k]=o[:k]; return z
def textura(I,m,F,o=None): # detrás de la montaña: el tono de la foto + textura de nube real
    ok=cv2.erode((m>.99).astype(np.uint8),np.ones((9,9),np.uint8)); h=ok.shape[0]; dis=cv2.distanceTransform(1-ok,cv2.DIST_L2,5)
    if o is not None:
        z=(np.arange(h)[:,None]<560).astype(np.float32); w=G(z*np.ones((1,W),np.float32),44*E)+1e-3; d=o-G(o,44*E)/w[...,None]; k=ss(dis/20.)*ss((548-np.arange(h,dtype=np.float32)[:,None])/40)*(1-(q==1)*ss((U[:h]-600)/110)*ss((V[:h]-250)/60)); cl=(1-ss((np.arange(h,dtype=np.float32)[:,None]-250)/90)*(q==1)); return F+np.maximum(d.clip(-46,46),-46*cl[...,None]-7)*k[...,None]
    e=np.array([(np.argmin(ok[:,x]) if ok[:,x].min()==0 else h) for x in range(W)],np.float32); e=cv2.erode(e[None],np.ones((1,61),np.uint8)); e=cv2.GaussianBlur(e,(0,0),22)[0]-3
    y=np.arange(h,dtype=np.float32)[:,None]*np.ones((1,W),np.float32); yr=np.abs(2*e[None]-y); R_=cv2.remap(I,U[:h],np.clip(yr,0,h-1).astype(np.float32),1); d=R_-G(R_,26*E); k=ss(dis/26.)*(y>e[None]); return F+d*k[...,None]
if cie:
    y0,y1=cie['y']; I0=B0.copy(); disco=None
    if 'disco' in cie:
        cx,cy=cie['disco']; r_=np.hypot(U-cx,V-cy); w=((r_>46)&(r_<96)).astype(np.float32); f=G(I0*w[...,None],26)/np.maximum(G(w,26),1e-4)[...,None]; kk=1-ss((r_-34)/26); disco=(I0-f)*kk[...,None]; I0=I0-disco
    if q==2:
        a=int(refl); up=textura(I0[:a],cie['m'][:a],rellena(I0,cie['m'])[:a],pintado(2,a)); fl_=lambda z:z[a:][::-1]; I1=fl_(I0); m1_=fl_(cie['m']); hh=I1.shape[0]; low=textura(I1,m1_,fl_(rellena(I0,cie['m'])),pintado(3,hh)); SK=np.concatenate([up,low[::-1]])[y0:y1]
    elif q==1: # las ramas finas de las copas no van en la capa de nubes
        zz=pol([(885,318),(1022,318),(1022,462),(885,462)],7)[...,None]; I1=I0+(G(cv2.morphologyEx(I0,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(17,17))),2.)-I0)*zz; SK=textura(I1,cie['m'],rellena(I1,cie['m']),pintado(1,H))[y0:y1]
    else: SK=textura(I0,cie['m'],rellena(I0,cie['m']))[y0:y1]
    mk=cie['m'][y0:y1,:,None]; Mex=modos(26,90*E,420*E,14,20+q,.12); Mey=modos(26,90*E,420*E,14,30+q,.12); Mbr=modos(14,260*E,800*E,40,33+q,.05); sg=np.where(V>refl,-1.,1.).astype(np.float32)[y0:y1] if (refl and q==2) else 1.
    yf=np.where(V>refl,2*refl-V,V)[y0:y1].astype(np.float32) if q==2 else V[y0:y1]; pf=(.36+.64*np.clip((cie['yh']-yf)/cie['yh'],0,1))*cie['at'][y0:y1]
    def capa(t):
        ex,ey=campo(Mex,t,16,y0,y1),campo(Mey,t,16,y0,y1)
        if q==2: ex,ey=[cv2.remap(z,U[:y1-y0],yf,1) for z in(ex,ey)]
        d=(t-T/2)*E; ev=cie['ev']*.6*E*(.25+.75*min(abs(t-T/2)/(T/2),1.4)); return cv2.remap(SK,(U[y0:y1]-(cie['v'][0]*d+ev*ex)*pf).astype(np.float32),(V[y0:y1]-y0-(cie['v'][1]*d+ev*ey)*pf*sg).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    def nubes(t):
        c=capa(t)
        if t>T-TX:
            w=ss((t-T+TX)/TX); c=c*(1-w)+capa(t-T)*w; k=1/np.sqrt(w*w+(1-w)**2)-1; z=cv2.resize(c,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA); c=c+(c-cv2.resize(G(z,5*E),(c.shape[1],c.shape[0])))*float(k)*.8
        if 'br' in cie:
            b=campo(Mbr,t,24,y0,y1); b=cv2.remap(b,U[:y1-y0],yf,1) if q==2 else b; c=c*(1+cie['br']*b*cie['at'][y0:y1])[...,None]
        c=c-SK
        if disco is not None: c=c+disco[y0:y1]*(serie(t,(1,2,3),5)*.13)
        return c
if nie:
    w=G(nie['F'],38)+1e-3; Lf=G(B0*nie['F'][...,None],38)/w[...,None]; ysn=np.where(nie['F'].max(1)>.01)[0]; n0,n1=ysn[0],ysn[-1]+1; Mn=modos(44,70*E,340*E,nie['v'],50+q,.035,1.9,.9)
if agu: # agua: dos mallas de olas con la física real (gravedad + tensión superficial), periódicas en T
    ya=int(np.where(agu['M'].max(1)>.003)[0][0]); g2=2; u=np.arange(0,W+g2,g2,dtype=np.float32); v=np.arange(ya,H+g2,g2,dtype=np.float32); uu,vv=np.meshgrid(u,v); Zd=agu['f']*agu['h']/np.maximum(vv-vh,3); Xd=(uu-agu['cx'])*Zd/agu['f']; se=np.clip((vv-vh)/agu['f'],0,.6); mu,mv=(U[ya:]/g2).astype(np.float32),((V[ya:]-ya)/g2).astype(np.float32); sig=np.float32([0,1.2,2.4,4.8,9.6,19.2]); fq=np.fft.fftfreq(256)*pi2; Gz=np.stack([np.exp(-.5*(fq*s)**2) for s in sig])[:,:,None]*np.stack([np.exp(-.5*(fq*s*.6)**2) for s in sig])[:,None,:]
    def malla(L,l0,l1,gi,s):
        r=np.random.default_rng(s); k=np.fft.fftfreq(256,L/256)*pi2; KA,KB=np.meshgrid(k,k); K=np.hypot(KA,KB); K[0,0]=1; la=pi2/K; an=np.arctan2(KB,KA)-(-.55-gi); D=np.abs(np.cos(an/2))**5+.05; P=np.sqrt(D)*np.exp(-.5*(np.log(la/np.sqrt(l0*l1))/(np.log(l1/l0)*.42))**2)/K**2; P[0,0]=0; h=(r.normal(size=K.shape)+1j*r.normal(size=K.shape))*P; hc=np.conj(np.roll(h[::-1,::-1],1,(0,1))); w=pi2*np.round(np.sqrt(9.81*K+7.3e-5*K**3)*T/pi2)/T; Q=1j*KA-KB
        X_=Xd*np.cos(gi)+Zd*np.sin(gi); Z_=-Xd*np.sin(gi)+Zd*np.cos(gi); fp=2.*Zd**2/(agu['f']*agu['h'])/(L/256); lv=np.clip(np.log2(np.maximum(fp,.3)/1.2)+1,0,5); lv=np.where(fp<.6,0,lv); WL=np.stack([np.clip(1-np.abs(lv-i),0,1) for i in range(6)]).astype(np.float32); z=np.fft.ifft2(Q*(h+hc)); n=1/z.imag.std()
        return h*n,hc*n,w,Q,(X_/L*256%256).astype(np.float32),(Z_/L*256%256).astype(np.float32),WL,gi
    MA_=[malla(26.,.45,3.6,.31,501+q),malla(6.3,.075,.6,-.42,601+q)]
    r=np.random.default_rng(700+q); n_=16; la=np.exp(r.uniform(np.log(5.),np.log(26.),n_)); a_=r.normal(.5,.55,n_); PZ=(pi2/la*np.cos(a_),pi2/la*np.sin(a_)*.5,pi2*np.round(.85/la*T+r.uniform(-.4,.4,n_))/T,r.uniform(0,pi2,n_)); Xs,Zs=Xd[::4,::4],Zd[::4,::4]
    def ondas(t):
        o=np.zeros((2,)+Zd.shape,np.float32); o2=0
        for (h,hc,w,Q,gx,gz,WL,gi),g in zip(MA_,agu['g']):
            F=Q*(h*np.exp(-1j*w*t)+hc*np.exp(1j*w*t)); A=[np.fft.ifft2(F*Gz[i]) for i in range(6)]; a=sum(WL[i]*cv2.remap(A[i].real.astype(np.float32),gx,gz,1,borderMode=cv2.BORDER_WRAP) for i in range(6)); b=sum(WL[i]*cv2.remap(A[i].imag.astype(np.float32),gx,gz,1,borderMode=cv2.BORDER_WRAP) for i in range(6)); c_,s_=np.cos(gi),np.sin(gi); o[0]+=g*(a*c_-b*s_); o[1]+=g*(a*s_+b*c_); o2=o2+g/sum(agu['g'])*(a*s_+b*c_)
        c=sum(np.cos(PZ[0][i]*Xs+PZ[1][i]*Zs-PZ[2][i]*t+PZ[3][i]) for i in range(n_))/np.sqrt(n_/2); c=cv2.resize((.5+.5*np.tanh(1.2*c)).astype(np.float32),(Zd.shape[1],Zd.shape[0]),interpolation=1); am=.42+.95*c; M=agu['M'][ya:]; f=2*agu['f']; X=lambda z:cv2.remap(z.astype(np.float32),mu,mv,1)*M
        return X(o[0]*se*1.6*am*f),X(o[1]*am*f*np.clip(1.5-1.4*se,.55,1.2)),X(o2*am),X(c)
if q==4:
    hz=828.; ZP=(1000./np.maximum(V-hz,6)).astype(np.float32); XP=((U-1842)*ZP/1000).astype(np.float32); sue=(ss((V-hz-10)/40)*(1-pol([(2230,866),(2440,866),(2440,936),(2230,936)],8))).astype(np.float32); v0=836
    rp=np.random.default_rng(404); NP=512; fx,fy=np.meshgrid(np.fft.fftfreq(NP)*NP,np.fft.fftfreq(NP)*NP)
    def mallaP(s,a,b,an): z=np.random.default_rng(s).normal(size=(NP,NP)); k=np.hypot(fx*an,fy); F_=np.where((k>0),np.exp(-(np.log(np.maximum(k,1e-3)/np.sqrt(a*b))/(np.log(b/a)*.5))**2),0); o=np.fft.ifft2(np.fft.fft2(z)*F_).real; return (o/o.std()).astype(np.float32)
    PA,PB,PC,PD=mallaP(1,10,60,5.),mallaP(2,24,120,7.),mallaP(3,2,9,1.6),mallaP(4,10,48,6.); zp,xp=ZP[v0:],XP[v0:]; cer=1-ss((zp-2.6)/3.); lej=(1-cer)*(1-ss((zp-15)/14)); LZ=(np.float32([25.,23.5,21.5])*(.40+.60*ss((G(B0,60*E)[v0:].mean(2)-120)/90))[...,None]*sue[v0:][...,None]).astype(np.float32)
    def polvo(t): # nieve en polvo a ras de suelo: estelas finas que corren con el viento, periódicas en T
        def m(P,L,v,ph=0.): x=(xp/L*NP+v*t/T*NP)%NP; y=(zp/L*NP+ph+5*np.sin(xp*1.9/L*6.283)+0*x)%NP; return cv2.remap(P,x.astype(np.float32),y.astype(np.float32),1,borderMode=cv2.BORDER_WRAP)
        a=(m(PA,3.2,-6)+.7*m(PB,1.7,-12))*cer+1.25*m(PD,17.,-1,90.)*lej; r_=m(PC,11.,-2); return np.maximum(np.tanh(a*.8)-.02,0)*ss((r_+.8)/2.3)*(cer+lej)
    l_=B0.mean(2); br_=l_-G(l_,2.2); cand=np.where((br_>np.percentile(br_[960:],99.5))&(V>960)); gp=np.random.default_rng(10); ng=1500; pk=gp.choice(len(cand[0]),ng,replace=False); gy,gx=cand[0][pk],cand[1][pk]; gf=gp.integers(2,9,ng); gh=gp.uniform(0,pi2,ng); ga=gp.gamma(2.,.5,ng)
    ni=300; hp=np.random.default_rng(77); hx=hp.normal(1842,360,ni); hy=hp.uniform(290,800,ni); hz_=hp.uniform(.55,1.05,ni); hf=hp.integers(9,30,ni); hq=hp.uniform(0,pi2,ni); hw=hp.integers(1,3,ni); K5=np.mgrid[-4:5,-4:5].astype(np.float32)
    def punto4(A,x,y,s_,a,col):
        xi,yi=int(round(x)),int(round(y))
        if 4<=xi<W-5 and 4<=yi<H-5: A[yi-4:yi+5,xi-4:xi+5]+=(a*np.exp(-((K5[1]+xi-x)**2+(K5[0]+yi-y)**2)/(2*s_*s_)))[...,None]*col
    def brillo(A,t):
        A[v0:]+=polvo(t)[...,None]*LZ; w=(.5+.5*np.cos(pi2*gf*t/T+gh))**10*ga; cb=np.float32([1.,1.,1.])
        for i in np.where(w>.04)[0]: punto4(A,gx[i],gy[i],.85,58*w[i],cb)
        x=hx-46*np.sin(pi2*(hw*t/T)+hq)-22*np.sin(pi2*2*t/T+hq*2); y=290+((hy-290)+520*t/T)%520; g_=(np.maximum(0,np.cos(pi2*hf*t/T+hq)))**16*np.sin(np.pi*np.clip((y-290)/520,0,1))**.7*np.exp(-((x-1842)/420)**2); ch=np.float32([95.,112.,128.])
        for i in np.where(g_>.03)[0]: punto4(A,x[i],y[i],hz_[i],g_[i],ch)
Ms=modos(10,300*E,900*E,40*E,99,.12,0.) if somb is not None else None
gr=np.random.default_rng(1); GR=[G(gr.normal(0,1,(H+64,W+64)).astype(np.float32),.55) for _ in range(5)]; GR=[z/z.std()*1.05 for z in GR]
def cuadro(k,info=False):
    t=k/FPS; A=B0.copy()
    if cie: A[y0:y1]+=mk*nubes(t)
    dx,dy=pinos(t)
    for x0,y_,h,a,f,sx in hier:
        x0,y_,h=x0*KX,y_*KX,h*KX; r=np.random.default_rng(int(x0)); m1=round(f*T); o=sum(.6*np.cos(pi2*(m1+j)*t/T+r.uniform(0,pi2)) for j in(-2,-1,0,1))*.6+.5*np.cos(pi2*2*t/T+x0); z=np.clip((y_-V)/h,0,1)**1.5*np.where(V<y_-h,np.exp(-((y_-h-V)/14)**2),1)*np.exp(-.5*((U-x0+.06*(y_-V))/(sx+.16*np.clip(y_-V,0,h)))**2); dx=dx+(a*o*z)[r0:r1]
    if somb is not None: kx,_,w,p,a=Ms; dx=dx+somb[r0:r1]*(a*np.cos(np.outer(np.arange(W),kx)-w*t+p)).sum(1)[None]
    if agu: ox,oy,on,cz=ondas(t); dx=dx.copy(); dy=dy.copy(); dx[ya-r0:]+=ox; dy[ya-r0:]+=oy
    A[r0:r1]=cv2.remap(A,(U[r0:r1]-dx).astype(np.float32),(V[r0:r1]-dy).astype(np.float32),cv2.INTER_LANCZOS4 if q==4 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    if agu: Z=A[ya:]; Zb=cv2.GaussianBlur(Z,(0,0),sigmaX=.7,sigmaY=5.*E); Z=Z+(Zb-Z)*(agu['bl']*cz**2)[...,None]; A[ya:]=Z*(1+agu['kf']*np.tanh(on*.8))[...,None]+(np.maximum(on-.9,0)*2.2)[...,None]
    if nie: n=np.tanh((campo(Mn,t,10,n0,n1))*.75)[...,None]; f=nie['F'][n0:n1,:,None]; L=Lf[n0:n1]; A[n0:n1]=L+(A[n0:n1]-L)*(1-nie['k']*f*n)+f*n*nie['k2']
    if q==4: brillo(A,t)
    for x0,y_,r,a,ms,s in luces: x0,y_=x0*KX,y_*KX; b=int(r*3); ya_,yb,xa,xb_=max(0,int(y_-b)),min(H,int(y_+b)),max(0,int(x0-b)),min(W,int(x0+b)); g=np.exp(-((U[ya_:yb,xa:xb_]-x0)**2+(V[ya_:yb,xa:xb_]-y_)**2)/r**2); A[ya_:yb,xa:xb_]*=(1+a*serie(t,ms,s)*g)[...,None]
    if info: return A,dx,dy
    i,j=(k*37)%64,(k*53)%64; return (A+GR[k%5][i:i+H,j:j+W,None]).clip(0,255).round().astype(np.uint8)
if __name__=='__main__':
    if sys.argv[3]!='v':
        for s in sys.argv[3].split(','): cv2.imwrite(sys.argv[2]+f'_{s}.png',cuadro(int(round(float(s)*FPS))))
    else:
        a,m=map(int,(sys.argv[4] if len(sys.argv)>4 else '0,1').split(',')); ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p','-c:v','libx264','-preset','medium','-crf','15','-aq-mode','3','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[2]],stdin=subprocess.PIPE)
        for k in range(N*a//m,N*(a+1)//m): ff.stdin.write(cuadro(k).tobytes())
        ff.stdin.close(); ff.wait(); print(q,a,'ok',flush=True)
