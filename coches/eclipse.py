# «¿qué es esto?», revelación: cielo de eclipse total, corona, polvo dorado, faros y anillo de diamante sobre el dibujo del coche (luz lineal RGB)
import numpy as np,cv2,math,json
from numba import njit
from estela import puntos,tramos,color,S0
from paisaje import fbm,sm,direc,_T,_xx,_yy,W,H,FPS,f32
RHO=.069; F0=312; T0=.90; TX=np.stack(_T).astype(f32); c=lambda *k:np.array(k,f32); e3=lambda x:(lambda x:x*x*(3-2*x))(max(0.,min(1.,x)))
def avance(t): s=max(0,t-T0); return -1.3*s*s*(s/(s+.18))
def lee(dp,f):
    from leer import leer
    a=leer(f'{dp}/{f:05d}.exr'); g=lambda k:cv2.resize(np.ascontiguousarray(a[...,k]),(W,H),interpolation=cv2.INTER_LINEAR); al=np.clip(g(2),0,1); m=np.maximum(al,.02); return json.load(open(f'{dp}/{f:05d}.json')),al,g(1)/m,np.clip(g(0)/m,0,1)
def cielo(D,sol,t):
    Z=c(0,0,1); X=np.cross(sol,Z); X/=np.linalg.norm(X); Y=np.cross(X,sol); X,Y=X.astype(f32),Y.astype(f32); el=np.arcsin(np.clip(D[...,2],-1,1)); az=np.arctan2(D[...,0],D[...,1]); da=np.abs(np.mod(az-math.atan2(sol[0],sol[1])+np.pi,2*np.pi)-np.pi); r=np.arccos(np.clip(D@sol,-1,1)); x,y=D@X,D@Y; th=np.arctan2(x,y); rr=r/RHO; e=np.maximum(el,0); ex=lambda a,k:np.exp(-a/k)[...,None]
    S=(ex(e,.034)*c(1.,.45,.12)*1.05+ex(e,.088)*c(.88,.23,.045)*.50+ex(e,.19)*c(.12,.042,.075)*.46+np.exp(-((e-.25)/.12)**2)[...,None]*c(.002,.020,.060)+c(.0018,.0085,.046))*(.58+.78*ex(da,.45))
    n=(sm(fbm(az*1.25+t*.004,el*8.5,6),.47,.76)*sm(rr,1.7,4.2)*sm(e,.42,.10))[...,None]; S=S*(1-.45*n)+n*(ex(e,.13)*c(1.,.36,.12)*.62+ex(e,.4)*c(.055,.045,.085)+ex(r,.20)*c(.55,.50,.55)*.12)
    # corona: pétalos que se afinan hacia fuera, rayos finos, cromosfera y protuberancias
    k=np.maximum(rr-1,0); pe=np.zeros_like(rr)
    for a,w,h in((-1.62,.40,1.),(1.42,.44,1.),(-2.35,.24,.62),(2.25,.28,.7),(-.72,.22,.50),(.62,.25,.55),(3.05,.20,.42),(.02,.14,.34)): pe+=h*np.exp(-((np.mod(th-a+np.pi,2*np.pi)-np.pi)/(w/(1+.55*k)))**2)
    cs,sn=np.cos(th),np.sin(th); tw=th+.16*k*np.sin(3*th+1.)+.10*np.minimum(k,1.5)*(fbm(cs*1.4+2,sn*1.4+k*.5,3)-.5); ca,sa=np.cos(tw),np.sin(tw); ra=fbm(ca*4.5+3+k*.12,sa*4.5+9,4)*.62+fbm(ca*17+k*.22+1,sa*17+5,3)*.38; ra=np.clip((ra-.28)/.44,0,1.2); I=.95*np.exp(-k/.045)+.62*np.exp(-k/.20)*(.40+.50*ra+.60*pe)+.36*np.exp(-k/.60)*(.05+pe*(.40+.85*ra))+.060*np.exp(-k/1.8)*(.35+1.2*pe)
    C=I[...,None]*(c(1.,.93,.84)*np.exp(-k/.9)[...,None]+c(1.,.80,.58)*(1-np.exp(-k/.9)[...,None])); C+=(np.exp(-k/.013)*(.35+1.2*fbm(cs*5+2,sn*5+7,3)))[...,None]*c(1.,.16,.22)*1.1
    for a,h,w in((-1.05,.070,.050),(-.93,.040,.030),(1.95,.055,.040),(2.75,.045,.050),(.95,.030,.035)): C+=(np.exp(-((np.mod(th-a+np.pi,2*np.pi)-np.pi)/w)**2-(k/h)**2)*(.5+1.*ra))[...,None]*c(1.,.17,.24)*2.6
    den=sm(rr,1+1.3/184,1-1.3/184)[...,None]; mar=fbm(x*9+4,y*9+2,4)[...,None]; return S,C,den,mar,r,rr,th,da,el,az
@njit(fastmath=True,cache=True)
def bocanadas(X,Y,Sg,Dn,Di,Ox,Oy,Kt,dis,tx,O): # borlas de polvo con textura y profundidad
    h,w=dis.shape
    for i in range(X.shape[0]):
        s=Sg[i]; r=int(2.4*s)+1; a,b=int(X[i]),int(Y[i]); q=1/(2*s*s); u=15./s
        if a+r<0 or b+r<0 or a-r>=w or b-r>=h: continue
        for y in range(max(0,b-r),min(h,b+r+1)):
            for x in range(max(0,a-r),min(w,a+r+1)):
                dx,dy=x-X[i],y-Y[i]; g=math.exp(-(dx*dx+dy*dy)*q)
                if g<.06: continue
                p=(dis[y,x]-Di[i])/.45+.5
                if p<=0: continue
                n=tx[Kt[i],int(dy*u+Oy[i])&255,int(dx*u+Ox[i])&255]*.62+.42
                if n<=0: continue
                O[y,x]+=Dn[i]*(g-.06)*n*min(1.,p)
def polvareda(q,t,al,iv,n=9000): # las ruedas de atrás levantan la arena
    r=np.random.default_rng(21); te=(T0-.30)+(5.3-T0+.30)*np.arange(n)/n; k=int(np.searchsorted(te,t)); O=np.zeros((H//4,W//4),f32); R=r.random((n,9)); G=r.normal(size=(n,3))
    if k<8: return O
    te,R,G=te[:k],R[:k],G[:k]; a=t-te; yy=np.array([avance(x) for x in te]); la=np.where(R[:,0]<.5,-1.,1.); pat=1.1*np.exp(-np.maximum(te-T0,0)/.8)+.80; tau=.85; f=tau*(1-np.exp(-a/tau)); v=np.stack([la*(.10+1.9*R[:,1]**1.4)*pat+G[:,0]*.30,(.9+2.3*R[:,2])*pat,(.35+2.7*R[:,3]**1.5)*pat],1); p=np.stack([la*(.98+.12*R[:,4]),yy+1.62+.10*G[:,1],.05+.10*R[:,5]],1)+v*f[:,None]; p+=np.array([.16,.10,.10])*a[:,None]
    rk=np.random.default_rng(4); K=rk.normal(size=(7,3)); fz=rk.random(7)*6.28
    for j in range(7): s=2.**(j/1.7)*.75; w=np.sin(p@K[j]*s+fz[j]+t*(.5+.35*j)); p=p+np.stack([w*(j%3==0),w*(j%3==1),w*(j%3==2)+w*.35*(j%2)],1)*(.34*np.minimum(a*1.1,1.6)/2.**(j/2.2))[:,None]
    p[:,2]=np.abs(p[:,2])+.03; M=np.array(q['M']); F=q['l']/36*H; x=(p-M[:3,3])@M[:3,:3]; z=-x[:,2]; ok=z>.5; z=np.maximum(z,.5); px=x[:,0]/z*F+W/2; py=H/2-x[:,1]/z*F; d=np.linalg.norm(x,axis=1); sz=(.085+.40*a**.72)*(.7+.7*R[:,6]); de=.030*(.35+1.3*R[:,7])*np.exp(-a/2.4)*np.minimum(a/.05,1)*pat*(.115/(.03+sz**1.45)); s4=sz*F/z/4
    ok&=s4>.3; o=np.argsort(-d[ok]); g=lambda u:u[ok][o].astype(f32); dis=cv2.resize(np.where(al>.5,1/np.maximum(iv,1e-4),1e5).astype(f32),(W//4,H//4),interpolation=cv2.INTER_NEAREST); bocanadas(g(px/4),g(py/4),np.maximum(g(s4),.8),g(de),g(d),g(R[:,8]*256),g(R[:,5]*256),(R[:,4][ok][o]*3).astype(np.int64)%3,dis,TX,O); return O
def granos(q,t,al,iv,sol): # granos de arena que pasan volando junto a la cámara
    r=np.random.default_rng(9); n=5200; M=np.array(q['M']); F=q['l']/36*H; B=np.array([16.,60.,2.6]); p0=r.random((n,3))*B; vv=np.stack([.9+.9*r.random(n),.4+.5*r.random(n),.10*r.normal(size=n)],1); C=M[:3,3]; P=[]; D=[]
    for dt in(-.0105,0.,.0105): cy=C[1]+(avance(t+dt)-avance(t)); a=p0+vv*(t+dt+20); a[:,2]+=.05*np.sin(a[:,0]*3+t*4); b=np.mod(a-np.array([C[0]-8,C[1]-6,0]),B)+np.array([C[0]-8,C[1]-6,0]); x=(b-np.array([C[0],cy,C[2]]))@M[:3,:3]; z=np.maximum(-x[:,2],.05); P.append(np.stack([x[:,0]/z*F+W/2,H/2-x[:,1]/z*F],1)); D.append(-x[:,2]); u=b[:,2]
    P=np.stack(P,1); D=np.stack(D,1); ok=(D.min(1)>.35)&(np.abs(P[:,0]-P[:,2]).max(1)<400); v=np.stack([(P[:,1,0]-W/2)/F,(H/2-P[:,1,1])/F,-np.ones(n)],-1); v/=np.linalg.norm(v,axis=1,keepdims=True); co=v@(M[:3,:3].T@sol); lu=(.05+2.6*np.exp(-np.arccos(np.clip(co,-1,1))/.22))*np.exp(-u/.8)*(.2+1.5*r.random(n)**3); sg=np.clip(.0016*F/np.maximum(D,.2)*(.6+.9*r.random(n))[:,None],.55,5.); ln=np.linalg.norm(P[:,0]-P[:,2],axis=1); L=((lu*9/(1+ln*.22))[:,None]*c(1.,.62,.28)).astype(f32); O=np.zeros((H,W,3),f32)
    return P,D,L,sg,ok,O
def compone(f,L,dp):
    t=(f-F0)/FPS; q,al,iv,gr=lee(dp,f); M,F,D=direc(q); C0=np.array(q['M'])[:3,3]; sol=np.array(q['sol'],f32); sol/=np.linalg.norm(sol); A=al[...,None]; dis=1/np.maximum(iv,2e-5); S,C,den,mar,r,rr,th,da,el,az=cielo(D,sol,t); kd=e3((t-4.05)/.80); ex=lambda a,k:np.exp(-np.maximum(a,0)/k)[...,None]
    # estrellas y dos planetas junto al sol
    E=np.zeros((H,W,3),f32); d,mg,T=S0; v=d@M[:3,:3]; zz=-v[:,2]; ok=zz>.05; zz=np.maximum(zz,1e-3); px,py=v[:,0]/zz*F+W/2,H/2-v[:,1]/zz*F; ok&=(px>-5)&(px<W+5)&(py>-5)&(py<H+5); at=np.clip((d@c(0,0,1)-.06)/.30,0,1)**1.3; tapa=((al>.5)|(rr<1)).astype(f32); puntos(px[ok].astype(f32),py[ok].astype(f32),(color(T[ok])*(mg*at)[ok,None]*5.*(1-.75*kd)).astype(f32),np.clip(.72+.15*np.sqrt(mg[ok]),.72,1.6).astype(f32),tapa,E)
    for a,b,m in((-.155,-.052,34.),(.215,.105,20.)): s=sol+a*np.cross(sol,[0,0,1.])+b*np.array([0,0,1.]); s=M[:3,:3].T@(s/np.linalg.norm(s)).astype(f32); puntos(np.array([s[0]/-s[2]*F+W/2],f32),np.array([H/2-s[1]/-s[2]*F],f32),np.array([[m,m*.95,m*.85]],f32),np.array([1.35],f32),tapa,E)
    # anillo de diamante
    tb=.66; Z=c(0,0,1); X=np.cross(sol,Z); X/=np.linalg.norm(X); Y=np.cross(X,sol); b=sol+RHO*.997*(math.sin(tb)*X+math.cos(tb)*Y); b=(b/np.linalg.norm(b)).astype(f32); sb=M[:3,:3].T@b; bx,by=sb[0]/-sb[2]*F+W/2,H/2-sb[1]/-sb[2]*F; rb=np.hypot(_xx-bx,_yy-by)/F; ar=np.exp(-((np.mod(th-tb+np.pi,2*np.pi)-np.pi)/(.10+.55*kd))**2-(np.abs(rr-1)/.022)**2)[...,None]*9*kd
    fl=(ex(rb,.0032)*60+ex(rb,.012)*5+ex(rb,.050)*.62+ex(rb,.22)*.17)*kd**1.6; ang=np.arctan2(_xx-bx,by-_yy); pu=sum(np.exp(-np.abs(np.sin(ang-a))*rb/w_)*np.exp(-rb/l_)*g_ for a,w_,l_,g_ in((.35,.0016,.050,1.5),(1.13,.0011,.030,.9),(1.92,.0015,.060,1.3),(2.71,.0011,.028,.8)))[...,None]*kd
    ta=4.05+.42*np.exp(-dis/45); ola=np.clip((t-ta)/.12,0,1)[...,None]; ola=ola*ola*(3-2*ola); L=L*(1+(2.7/(2.7+4.4*e3((t-4.0)/.45))-1)*(1-ola)*gr[...,None]) if t>4 else L
    Sk=(S+E+C)*(1-den)+den*mar*c(.0016,.0022,.0042)
    # bruma: el horizonte enciende las dunas lejanas
    ho=(c(1.,.42,.135)*.72*ex(np.zeros_like(da),1)*(.55+.75*ex(da,.42))+c(.05,.028,.030)); fo=(1-np.exp(-np.maximum(dis-9,0)/330))[...,None]; L=L*(1+gr[...,None]*(c(1.20,.92,.62)-1)); Lg=L*(1-fo*.9)+fo*ho*.80*(1+.9*kd)
    P=C0[None,None].astype(f32)+D*np.minimum(dis,4000)[...,None]; g_=gr[...,None]*A; ve=sm(fbm(P[...,0]*.62-t*.95,P[...,1]*.085-t*.16,5),.55,.84)*np.exp(-np.maximum(dis-3,0)/60)*sm(dis,1.5,8); Lg=Lg+g_*ve[...,None]*c(1.,.47,.17)*.085*(1+.6*kd)*(.35+1.1*ex(da,.6))
    O=Lg*A+Sk*(1-A)
    # polvo a contraluz
    Dn=cv2.resize(polvareda(q,t,al,iv),(W,H),interpolation=cv2.INTER_CUBIC).clip(0)*(1-.93*den[...,0]*(1-al)*(1-kd)); co=np.clip(D@sol,-1,1); fa=(1-.62**2)/(1+.62**2-2*.62*co)**1.5/6.; Tr=np.exp(-Dn)[...,None]
    if __name__=='__main__': print('polvo',round(float(Dn.max()),3),round(float(Dn.mean()),4))
    O=O*Tr+(1-Tr)*(c(1.,.55,.22)*(.62*(1+2.4*kd))*fa[...,None]*np.exp(-.30*Dn)[...,None]+c(.085,.045,.032))
    # haces del sol entre el polvo y la silueta
    ss=M[:3,:3].T@sol; sx,sy=ss[0]/-ss[2]*F+W/2,H/2-ss[1]/-ss[2]*F; src=((C*.10+(fl+ar)*.10*c(1,.86,.62))*(1-den)*(1-A)).mean(2); src=np.minimum(cv2.resize(src,(W//4,H//4),interpolation=cv2.INTER_AREA),1.2); gx,gy=np.meshgrid(np.arange(W//4,dtype=f32),np.arange(H//4,dtype=f32)); hz=src.copy()
    for z in(.985,.970,.94,.885,.78): hz=(hz+cv2.remap(hz,sx/4+(gx-sx/4)*z,sy/4+(gy-sy/4)*z,cv2.INTER_LINEAR)*.97)*.5
    O=O+cv2.resize(hz,(W,H),interpolation=cv2.INTER_CUBIC).clip(0)[...,None]*c(1.,.72,.42)*(.34+1.5*kd)*(1-.96*den)*(1-A*(.15+.80*np.exp(-dis/45))[...,None])
    # faros: halo frío que contrasta con el oro
    for x in(-.63,.63):
        h=M[:3,:3].T@(np.array([x,q['y']-2.36,.615])-C0); 
        if -h[2]<.3: continue
        hx,hy=h[0]/-h[2]*F+W/2,H/2-h[1]/-h[2]*F; ta=1.9/-h[2]; rh=np.hypot((_xx-hx)*.8,_yy-hy)/H/min(ta,.75); O=O+(np.exp(-rh/.055)*.34+np.exp(-rh/.19)*.055)[...,None]*c(.70,.85,1.)*(.35+.65*e3(t/.8))
    # haces de los faros en el polvo
    hx4=np.zeros((H//4,W//4),f32); Hs=[]
    for x in(-.63,.63):
        for j in range(44):
            l=.12+.16*j*(1+.030*j); p=np.array([x*(1+.05*l),q['y']-2.42-l,.60-.035*l]); h=M[:3,:3].T@(p-C0)
            if -h[2]<.8: continue
            v=C0-p; v/=np.linalg.norm(v); g=.72; ph=(1-g*g)/(1+g*g+2*g*v[1])**1.5/4.; w=.10+.23*l; s=w*F/-h[2]/4; Hs.append((h[0]/-h[2]*F/4+W/8,H/8-h[1]/-h[2]*F/4,s,.0065*ph/w*(.16+.030*.32*j)/.16*math.exp(-l/7.)))
    for a,b,s,k_ in Hs:
        x0,x1,y0,y1=int(max(0,a-3*s)),int(min(W//4,a+3*s+1)),int(max(0,b-3*s)),int(min(H//4,b+3*s+1))
        if x1>x0 and y1>y0: yy,xx=np.mgrid[y0:y1,x0:x1]; hx4[y0:y1,x0:x1]+=k_*np.exp(-((xx-a)**2+(yy-b)**2)/(2*s*s)).astype(f32)
    O=O+cv2.resize(hx4,(W,H),interpolation=cv2.INTER_CUBIC).clip(0)[...,None]*c(.72,.86,1.)*(.75+.5*fbm(_xx/900+t*.3,_yy/900-t*.1,4)[...,None])
    P_,D_,Lx,sg,ok,G=granos(q,t,al,iv,sol); inv=np.where(al>.5,iv,0).astype(f32)
    try: tramos(P_[ok].astype(f32),D_[ok].astype(f32),Lx[ok],sg[ok].astype(f32),inv,G) if False else None
    except Exception: pass
    m=P_[ok].reshape(-1,2); mx=np.repeat(Lx[ok]/3,3,0); iD=np.repeat(1/D_[ok][:,1],3); xi,yi=np.clip(m[:,0],0,W-1).astype(int),np.clip(m[:,1],0,H-1).astype(int); vi=inv[yi,xi]<iD; puntos(m[vi,0].astype(f32),m[vi,1].astype(f32),mx[vi].astype(f32),sg[ok].reshape(-1)[vi].astype(f32),np.zeros((H,W),f32),G); O=O+G
    O=O+((fl+pu)*c(1.,.84,.58)+ar*c(1.,.9,.74))*(1-.92*den*(1-.55*kd))*(1-.85*A*(1-ex(rb,.10))) if kd>0 else O
    w=e3((t-4.45)/.50); O=O*(1+.5*w)*(1-.55*w)+w**1.6*c(1.,.50,.15)*1.35
    # la luna, negra: se descuenta el velo que añadirá el resplandor del acabado
    s=cv2.resize(O.astype(f32),(W//4,H//4),interpolation=cv2.INTER_AREA); hi=np.clip(s-.55,0,1.1)*2.2; b=.5*cv2.GaussianBlur(hi,(0,0),5)+.35*cv2.GaussianBlur(hi,(0,0),16)+.3*cv2.GaussianBlur(hi,(0,0),42); lu=den*(1-A)*(1-w); return O-lu*(1-.75*kd*ex(rb,.05))*(.80*np.minimum(O,.25)+cv2.resize(.86*.62*b+.8*cv2.GaussianBlur(np.clip(s-.8,0,.24),(0,0),sigmaX=46,sigmaY=1.3)*c(.5,.85,1.5),(W,H)))
if __name__=='__main__': # prueba: python eclipse.py <prof> <imágenes> <salida> f,f,..
    import sys,time; dp,di,o,fs=sys.argv[1:5]; I=[]; yy,xx=np.mgrid[0:H,0:W].astype(f32); vig=(1-.42*(((xx/W-.5)**2*1.1+(yy/H-.5)**2)*2)**1.2)[...,None]
    for f in map(int,fs.split(',')):
        a=time.time(); im=cv2.imread(f'{di}/{f:05d}.png',cv2.IMREAD_UNCHANGED); im=im.astype(f32)/65535 if im is not None else cv2.imread(f'{di}/{f:05d}.jpg').astype(f32)/255; im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1); L=compone(f,(im**2.2)[...,::-1],dp)[...,::-1].astype(f32)
        s=cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA); hi=np.clip(s-.55,0,1.1)*2.2; b=.5*cv2.GaussianBlur(hi,(0,0),5)+.35*cv2.GaussianBlur(hi,(0,0),16)+.3*cv2.GaussianBlur(hi,(0,0),42); st=cv2.GaussianBlur(np.clip(s-.8,0,.24),(0,0),sigmaX=46,sigmaY=1.3)*np.array([1.5,.85,.5],f32); L=(L+cv2.resize(b*.62+st*.85,(W,H)))*vig; L=np.where(L<.7,L,.7+.3*np.tanh((L-.7)/.3)); I.append((np.clip(L,0,1)**(1/2.2)*255).astype(np.uint8)); print(f,round(time.time()-a,2),flush=True)
    cv2.imwrite(o,np.hstack([cv2.resize(i,None,fx=float(sys.argv[5]) if len(sys.argv)>5 else .4,fy=float(sys.argv[5]) if len(sys.argv)>5 else .4,interpolation=cv2.INTER_AREA) for i in I]),[1,94])
