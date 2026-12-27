s=open('quieto.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("T,FPS,TX,PRE=15.,30,3.2,96","T,FPS,TX,PRE=15.,30,4.6,96")
# --- nubes: más deriva (más rápida arriba, como una capa real), forma que evoluciona y textura real detrás de las cumbres
r("cie=dict(m=m,v=(1.75,-.15),at=at,ev=2.4,y=(0,500))","cie=dict(m=m,v=(12.,-1.1),at=np.ones((H,W),np.float32),ev=7.,y=(0,500),yh=563*KX,br=.03)")
r("cie=dict(m=m,v=(1.5,-.08),at=np.ones((H,W),np.float32),ev=1.6,y=(0,H))","cie=dict(m=m,v=(8.5,-.5),at=np.ones((H,W),np.float32),ev=5.,y=(0,H),yh=789.,br=.02)")
r("at=ss((cr[None]-22-V)/120)*(1-np.exp(-(r/105)**2)); cie=dict(m=ss((cr[None]-6-V)/12),v=(2.3,-.1),at=at,ev=4.,y=(0,640),br=.035)","at=ss((cr[None]-14-V)/110); cie=dict(m=ss((cr[None]-6-V)/12),v=(15.,-1.),at=at,ev=13.,y=(0,640),br=.05,yh=700.,disco=(313,493))")
r("nie=dict(F=F,k=.34,k2=5.,v=5.)","nie=dict(F=F,k=.5,k2=8.,v=14.)"); r("nie=dict(F=F,k=.42,k2=4.5,v=7.)","nie=dict(F=F,k=.62,k2=7.5,v=17.)")
r("luces=[(313,493,95,.07,(1,2,3),5)]","luces=[]")
r("f=975*KX,h=2.,g=1.55,cx=W/2)","f=975*KX,h=2.,g=(.0021,.0013),kf=.075,bl=.22,cx=W/2)"); r("f=1158.,h=1.6,g=2.0,cx=W/2)","f=1158.,h=1.6,g=(.0026,.0016),kf=.06,bl=.2,cx=W/2)")
i=s.index("# ---------- nubes ----------"); j=s.index("if nie:\n"); s=s[:i]+'''# ---------- nubes ----------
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
'''+s[j:]
i=s.index("if agu:\n    S=np.load"); j=s.index("Ms=modos(10,300*E"); s=s[:i]+'''if agu: # agua: dos mallas de olas con la física real (gravedad + tensión superficial), periódicas en T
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
'''+s[j:]
r("ox,oy=ondas(k,t); dx=dx.copy(); dy=dy.copy(); dx[ya-r0:]+=ox; dy[ya-r0:]+=oy","ox,oy,on,cz=ondas(t); dx=dx.copy(); dy=dy.copy(); dx[ya-r0:]+=ox; dy[ya-r0:]+=oy")
r("    if nie: n=np.tanh(","    if agu: Z=A[ya:]; Zb=cv2.GaussianBlur(Z,(0,0),sigmaX=.7,sigmaY=5.*E); Z=Z+(Zb-Z)*(agu['bl']*cz**2)[...,None]; A[ya:]=Z*(1+agu['kf']*np.tanh(on*.8))[...,None]+(np.maximum(on-.9,0)*2.2)[...,None]\n    if nie: n=np.tanh(")
r("Ms=modos(10,300*E","""if q==4:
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
Ms=modos(10,300*E""")
r("    for x0,y_,r,a,ms,s in luces:","    if q==4: brillo(A,t)\n    for x0,y_,r,a,ms,s in luces:")
open('vivo.py','w').write(s)
