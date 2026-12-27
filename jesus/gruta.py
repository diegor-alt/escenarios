# el sepulcro por dentro: cámara excavada en la roca con marcas de cincel, boca redonda, piedra que rueda y lecho
import camino; from camino import *; import escenas
CZ=.95; RB=.86; YB=2.0 # centro y radio de la boca, plano de la pared
def _h(i,j,k): return np.modf(np.abs(np.sin(i*127.1+j*311.7+k*74.7)*43758.5453))[0]
def cincel(s,t,celda=.44,paso=.034,sem=0): # golpes de puntero en tandas, cada una con su dirección; 0..1
    n=len(s); Q=np.stack([s,t,0*s+sem*3.1],1); s2=s+.13*fbm(Q*1.9+3,3); t2=t+.13*fbm(Q*1.9+9,3); ci=np.floor(s2/celda); cj=np.floor(t2/celda); best=np.full(n,9.); A=np.zeros(n); O=np.zeros(n)
    for di in(-1,0,1):
        for dj in(-1,0,1):
            i=ci+di; j=cj+dj; d=np.hypot(s2-(i+_h(i,j,sem))*celda,t2-(j+_h(i,j,sem+1))*celda); m=d<best; best=np.where(m,d,best); A=np.where(m,_h(i,j,sem+2),A); O=np.where(m,_h(i,j,sem+3),O)
    an=np.radians(52+44*(A-.5)*2+np.where(O>.78,82,0)); u=s*np.cos(an)+t*np.sin(an); v=-s*np.sin(an)+t*np.cos(an); q=u/(paso*(.75+.6*O))+.13*fbm(Q*5+5,2)+A*17; k=np.floor(q); f=q-k; la=.15+.16*_h(k,np.round(A*991),4); w=v/la+_h(k,np.round(A*991),5)*9; kv=np.floor(w); fv=w-kv
    return np.clip(1-np.abs(2*f-1)**1.7,0,1)*ss(fv,0,.10)*(1-ss(fv,.66,1.))*(.45+.75*_h(k,kv,6))
def caliza(nm='Caliza',cla=(.47,.365,.250),osc=(.29,.215,.145),k=1.):
    m,nt,b=mat(nm,cla,.88,Specular_IOR_Level=.25); L=nt.links.new; R=nd(nt,'TexCoord').outputs['Object']; no=lambda s,d=8,r=.62,e=(1,1,1):(lambda n,mp:(L(R,mp.inputs[0]),L(mp.outputs[0],n.inputs['Vector']),n.outputs[0])[2])(nd(nt,'TexNoise',Scale=s,Detail=d,Roughness=r),(lambda q:(setattr(q.inputs['Scale'],'default_value',e),q)[1])(nd(nt,'Mapping')))
    hu=nd(nt,'Attribute',attribute_name='hueco').outputs['Fac']; c=mezcla(nt,ramp(nt,no(2.3),.36,.64),osc,cla); c=mezcla(nt,ramp(nt,no(1.5,7,.62,(2.6,2.6,.55)),.52,.70,0,.62),c,(.125,.090,.062)); c=mezcla(nt,ramp(nt,no(34,6),.52,.72,0,.40),c,(.60,.49,.36)); c=mezcla(nt,ramp(nt,no(120,4),.56,.70,0,.45),c,(.17,.12,.08)); c=mezcla(nt,ramp(nt,math_(nt,'ADD',hu,math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',no(18,5),.5),.5)),.30,.95,0,.62),c,(.155,.108,.070)); L(c,b.inputs['Base Color'])
    h=math_(nt,'ADD',math_(nt,'MULTIPLY',no(46,7),1.6),math_(nt,'ADD',no(170,5),math_(nt,'MULTIPLY',no(520,3),.4))); bp=nd(nt,'Bump',Strength=.75,Distance=.0040*k); L(h,bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def cuad(nu,nv,cer=False): # caras de una rejilla nv filas x nu columnas
    a=np.arange((nv-1)*nu).reshape(-1,nu); a=(a if cer else a[:,:-1]).ravel(); i=a%nu; j=(i+1)%nu; f=a-i; return np.stack([f+i,f+j,f+nu+j,f+nu+i],1)
def camara(m): # paredes y bóveda
    ph=np.linspace(np.pi,0,400); X=1.50*np.sign(np.cos(ph))*np.abs(np.cos(ph))**.55-.06; Z=1.18+1.02*np.sin(ph)**.66; X=np.r_[X[0]-.05,X,X[-1]+.05]; Z=np.r_[-.12,Z,-.12]; l=np.r_[0,np.cumsum(np.hypot(np.diff(X),np.diff(Z)))]; nu=1000; s=np.linspace(0,l[-1],nu); X,Z=np.interp(s,l,X),np.interp(s,l,Z); X=gauss(X,6); Z=gauss(Z,6); tx,tz=np.gradient(X),np.gradient(Z); q=np.hypot(tx,tz); nx,nz=-tz/q,tx/q
    y=np.r_[np.linspace(-5.6,-3.35,30)[:-1],np.arange(-3.35,2.06,.0052)]; nv=len(y); P=np.stack([np.tile(X,nv),np.repeat(y,nu),np.tile(Z,nv)],1); N=np.stack([np.tile(nx,nv),0*P[:,0],np.tile(nz,nv)],1); S=np.tile(s,nv); g=cincel(P[:,1],S,sem=1); big=.085*fbm(P*.85+3,4)+.030*fbm(P*2.6+8,4); gr=np.clip(.035-np.abs(vn(P*np.array([1.1,1.7,1.4])+21)),0,1)*1.1; d=big+.0105*g+gr+.004*fbm(P*22,3); P=P+N*d[:,None]; P[P[:,0]>0]+=0; return malla('Camara',P,cuad(nu,nv),m,dict(hueco=np.clip(g*.8+gr*22,0,1)))
def gauss(x,s):
    from scipy.ndimage import gaussian_filter1d; return gaussian_filter1d(x,s,mode='nearest')
def boca(m): # pared del fondo con la entrada tallada: perfil (r,y) girado
    na=1300; th=np.arange(na)*2*np.pi/na; fi=np.linspace(0,np.pi/2,16); rf=.06; r=np.r_[np.arange(2.35,RB+rf,-.0052),RB+rf-rf*np.sin(fi),np.full(120,RB),RB+.05*(1-np.cos(fi))]; y=np.r_[np.full(len(np.arange(2.35,RB+rf,-.0052)),0.),rf-rf*np.cos(fi),np.linspace(rf+.004,.60,120),.60+.05*np.sin(fi)]; nr=np.gradient(r); ny=np.gradient(y); q=np.hypot(nr,ny)+1e-9; Nr,Ny=ny/q,-nr/q
    nv=len(r); T=np.tile(th,nv); R=np.repeat(r,na); Y=np.repeat(y,na); irr=.030*fbm(np.stack([np.cos(T)*1.6,np.sin(T)*1.6,0*T],1)+7,4)+.010*fbm(np.stack([np.cos(T)*6,np.sin(T)*6,Y*2],1)+17,3); R2=R+irr*np.exp(-np.clip(R-RB,0,9)/.30); P=np.stack([R2*np.cos(T),YB+Y,CZ+R2*np.sin(T)*1.04],1); N=np.stack([Nr.repeat(na)*np.cos(T),Ny.repeat(na),Nr.repeat(na)*np.sin(T)],1); l=np.r_[0,np.cumsum(np.hypot(np.diff(r),np.diff(y)))].repeat(na); en=ss(Y,.02,.10)
    g=np.where(en>.5,cincel(Y*1.0,T*RB,celda=.30,paso=.036,sem=5),cincel(P[:,0],P[:,2],sem=9)); big=(.060*fbm(P*1.0+13,4)+.022*fbm(P*3.1+8,4))*(1-.6*en)+.013*fbm(P*6.5,3); d=big+.0100*g*(1-.5*en)+.0035*fbm(P*24,3); P=P-N*d[:,None]; return malla('Boca',P,cuad(na,nv,True),m,dict(hueco=np.clip(g*.8,0,1)))
def piedra(m,ro=1.20,gr=.34): # la rueda de piedra: cara tallada, canto gastado y mellado
    na=1300; th=np.arange(na)*2*np.pi/na; b=.045; fi=np.linspace(0,np.pi/2,10); r=np.r_[np.arange(.004,ro-b,.0062),ro-b+b*np.sin(fi),np.full(40,ro),ro-b+b*np.cos(fi),np.linspace(ro-b,.004,30)]; n1=len(np.arange(.004,ro-b,.0062)); y=np.r_[np.full(n1,-gr/2),-gr/2+b-b*np.cos(fi),np.linspace(-gr/2+b+.004,gr/2-b-.004,40),gr/2-b+b*np.sin(fi),np.full(30,gr/2)]; nv=len(r); nr=np.gradient(r); ny=np.gradient(y); q=np.hypot(nr,ny)+1e-9
    T=np.tile(th,nv); R=np.repeat(r,na); Y=np.repeat(y,na); Nr,Ny=np.repeat(ny/q,na),np.repeat(-nr/q,na); P=np.stack([R*np.cos(T),Y,R*np.sin(T)],1); N=np.stack([Nr*np.cos(T),Ny,Nr*np.sin(T)],1); ca=(R>ro-.10); me=np.clip(fbm(np.stack([np.cos(T)*7,np.sin(T)*7,Y*9],1)+3,4)-.12,0,1)*.11*ca; g=np.where((R<ro-b*.5)&(Y<0),cincel(P[:,0],P[:,2],sem=14,paso=.040),cincel(Y,T*ro,celda=.25,sem=17)); d=-.040*fbm(P*1.5+5,4)-.012*fbm(P*5+5,4)-me-.0095*g-.0035*fbm(P*24,3); P=P+N*d[:,None]; o=malla('Piedra',P,cuad(na,nv,True),m,dict(hueco=np.clip(g*.8+me*9,0,1))); o.rotation_mode='XYZ'; return o
def lecho(m,x1=-.66,z1=.50): # banco corrido tallado en la misma roca, con el canto gastado
    b=.05; fi=np.linspace(0,np.pi/2,14); X=np.r_[np.arange(-1.72,x1-b,.0058),x1-b+b*np.sin(fi),np.full(95,x1)]; Z=np.r_[np.full(len(np.arange(-1.72,x1-b,.0058)),z1),z1-b+b*np.cos(fi),np.linspace(z1-b-.005,-.10,95)]; nu=len(X); tx,tz=np.gradient(X),np.gradient(Z); q=np.hypot(tx,tz); y=np.r_[np.linspace(-5.6,-3.3,20)[:-1],np.arange(-3.3,2.05,.0056)]; nv=len(y); P=np.stack([np.tile(X,nv),np.repeat(y,nu),np.tile(Z,nv)],1); N=np.stack([np.tile(-tz/q,nv),0*P[:,0],np.tile(tx/q,nv)],1); S=np.tile(np.r_[0,np.cumsum(np.hypot(np.diff(X),np.diff(Z)))],nv); to=P[:,2]>z1-.02; ll=np.where(to&(P[:,0]<x1-.02),.22,1.)
    g=cincel(P[:,1],S,sem=23,paso=.032)*np.where(to,.35,1.); d=(.020*fbm(P*1.4+31,4)+.008*fbm(P*5+3,4))*ll-.0085*g*np.where(to,.6,1.)+.003*fbm(P*24,3)*np.where(to,.6,1.)-np.where(np.abs(S-S.reshape(nv,nu)[0][np.argmin(np.abs(X-x1)+np.abs(Z-z1))])<.09,np.clip(fbm(P*6.5+9,4)-.16,0,1)*.045,0); P=P+N*d[:,None]; return malla('Lecho',P,cuad(nu,nv),m,dict(hueco=np.clip(g*.8,0,1)))
def alto(x,y): # suelo de la cámara
    Q=np.stack([np.asarray(x,float).ravel(),np.asarray(y,float).ravel(),0*np.asarray(x,float).ravel()],1); return .030*fbm(Q*.9+40,4)+.008*(1-np.sqrt(fbm(Q*2.2+8,4)**2+.02)*2.2)+.0030*fbm(Q*9,4)+.0012*fbm(Q*40,3)-.012
def suelo_g(m):
    x=np.arange(-1.75,1.62,.0062); y=np.r_[np.linspace(-5.6,-3.3,24)[:-1],np.arange(-3.3,2.62,.0062)]; X,Y=np.meshgrid(x,y); z=alto(X,Y); g=cincel(Y.ravel(),X.ravel(),sem=31,paso=.05)*.25; z=z-.004*g; return malla('SueloG',np.stack([X.ravel(),Y.ravel(),z],1),cuad(len(x),len(y)),m,dict(hueco=g))
def suelta(nm,mt,campos,alt,sem=5): # piedras sueltas: campos=[(sub,n,r0,r1,fn_posiciones)]
    g=np.random.default_rng(sem); VV=[];FF=[];TT=[]; k=0
    for sub,n,r0,r1,pos in campos:
        V,F=ico(sub); W=cantos(g,V,12); x,y=pos(g,n); n=len(x); r=r0*(r1/r0)**(g.random(n)**2.5); h=alt(x,y)
        for a in range(n):
            q=g.normal(size=4); q/=np.linalg.norm(q); M=np.array(Quaternion(q.tolist()).to_matrix()); P=(W[a%12]*r[a])@M.T; P[:,2]-=P[:,2].min(); P+=np.array([x[a],y[a],h[a]-P[:,2].max()*(.12+.28*g.random())]); VV.append(P); FF.append(F+k); TT.append(np.full(len(P),g.random())); k+=len(P)
    return malla(nm,np.concatenate(VV),np.concatenate(FF),mt,dict(hueco=np.concatenate(TT)*.5))
