# «¿qué es esto?»: cielos, arena, espuma, estrellas, corona y niebla alrededor de la chapa (luz lineal RGB)
import numpy as np,cv2,math,json,os
from estela import puntos,color,S0
f32=np.float32; W,H,FPS=1080,1920,24; CO=[0,3.0,5.8,8.4,10.8,13.0]
_r=np.random.default_rng(7); _T=[cv2.GaussianBlur(np.tile(_r.normal(size=(256,256)),(3,3)).astype(f32),(0,0),1.6)[256:512,256:512] for _ in range(3)]; _T=[(t-t.mean())/t.std() for t in _T]
def fbm(x,y,o=5,k=0): # ruido suave 0..1
    s=np.zeros(np.broadcast(x,y).shape,f32); a=1.; z=0.
    for i in range(o): X=np.mod(x*2**i*8+37*i,256).astype(f32); Y=np.mod(y*2**i*8+91*i,256).astype(f32); s+=a*cv2.remap(np.pad(_T[(i+k)%3],((0,2),(0,2)),mode='wrap'),*np.broadcast_arrays(X,Y),cv2.INTER_LINEAR) if s.ndim==2 else a*cv2.remap(np.pad(_T[(i+k)%3],((0,2),(0,2)),mode='wrap'),np.broadcast_to(X,s.shape).reshape(1,-1).copy(),np.broadcast_to(Y,s.shape).reshape(1,-1).copy(),cv2.INTER_LINEAR).ravel(); z+=a; a*=.5
    return np.clip(.5+s/z*.42,0,1)
def sm(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def lee(dp,f):
    from leer import leer
    a=leer(f'{dp}/{f:05d}.exr'); al=np.clip(cv2.resize(np.ascontiguousarray(a[...,2]),(W,H),interpolation=cv2.INTER_LINEAR),0,1); iv=cv2.resize(np.ascontiguousarray(a[...,1]),(W,H),interpolation=cv2.INTER_LINEAR); return json.load(open(f'{dp}/{f:05d}.json')),al,iv/np.maximum(al,.02)
_yy,_xx=np.mgrid[0:H,0:W].astype(f32); _yy+=.5; _xx+=.5
def direc(q): M=np.array(q['M'],f32); F=q['l']/36*H; X=(_xx-W/2)/F; Y=(H/2-_yy)/F; n=1/np.sqrt(X*X+Y*Y+1); R=M[:3,:3]; return M,F,np.stack([(R[i,0]*X+R[i,1]*Y-R[i,2])*n for i in range(3)],-1)
def pix(q,x,y): M=np.array(q['M']); F=q['l']/36*H; v=M[:3,:3]@np.array([(x-.5)*W/F,(.5-y)*H/F,-1.]); return v/np.linalg.norm(v)
def cierra(a): # tapa las juntas de la silueta del planeta
    q=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA); q=cv2.copyMakeBorder(q,60,60,60,60,cv2.BORDER_REPLICATE); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(111,111)))[60:-60,60:-60]; return np.maximum(a,cv2.resize(cv2.GaussianBlur(q,(0,0),1.2),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1))
B={}
def base(dp,i): # referencia fija de cada plano: ejes del paisaje, y la cresta en 3D en cinco momentos
    if i not in B:
        fs=[round((CO[i]+(CO[i+1]-CO[i])*k)*FPS) for k in(.02,.25,.5,.75,.97)]; fs=[f for f in fs if os.path.exists(f'{dp}/{f:05d}.exr')] or [int(sorted(x for x in os.listdir(dp) if x.endswith('.exr') and CO[i]*24<=int(x[:5])<CO[i+1]*24)[0][:5])]; C=[]
        for f in fs if i<2 else []:
            q,al,iv=lee(dp,f); M=np.array(q['M']); F=q['l']/36*H; P=[]
            for x in range(3,W-2,3):
                c=np.flatnonzero(al[:,x]>.5)
                if len(c) and c[0]>4: y=min(c[0]+3,H-1); d=1/max(iv[y,x],1e-3); v=np.array([(x-W/2)/F,(H/2-y)/F,-1.]); P.append([x/W,y/H,*(M[:3,3]+M[:3,:3]@(v/np.linalg.norm(v)*d))])
            P=np.array(P); k=np.argmin(P[:,1]) if i==0 else np.argmax(P[4:,1]-P[:-4,1]); a,b=(max(0,k-14),len(P)-1) if i==0 else (max(0,k-170),k); s=np.linspace(a,b,200); C.append(np.stack([np.interp(s,np.arange(len(P)),P[:,j]) for j in(2,3,4)],-1))
        f=fs[len(fs)//2]; q,_,_=lee(dp,f); B[i]=dict(q=q,R=np.array(q['M'])[:3,:3],C=np.array(C),T=np.array(fs)/FPS)
    return B[i]
def particulas(b,q,t,al,iv,n,viento,sube,g,vida,turb,sem): # nacen en la cresta y se las lleva el viento
    r=np.random.default_rng(sem); lu=r.random(n)*198.99; vi=vida*(.45+.75*r.random(n)); fa=r.random(n); e=np.mod(fa+(t+40)/vi,1)*vi; X,Y,Z=b['R'].T; ra=r.random(n); C=b['C']; k=np.interp(t-e,b['T'],np.arange(len(C))); k0=np.minimum(k.astype(int),len(C)-1); k1=np.minimum(k0+1,len(C)-1); fk=(k-k0)[:,None]; j0=lu.astype(int); fj=(lu-j0)[:,None]; q_=lambda k:C[k,j0]*(1-fj)+C[k,j0+1]*fj; c=q_(k0)*(1-fk)+q_(k1)*fk
    w=X*viento[0]+Y*viento[1]+Z*viento[2]; p=c+w*(e*(.55+.9*ra))[:,None]+Y*(sube*e*(.4+1.2*r.random(n))-g*e*e/2)[:,None]; k=r.normal(size=(6,3)); fz=r.random(6)*6.28
    for j in range(6): s=2.**(j/1.6)*9; o=np.sin(p@k[j]*s+fz[j]+t*(2.+j)); p=p+(X*(j%3==0)+Y*(j%3==1)+Z*(j%3==2)+Y*.4*(j%2))*(o*turb*np.minimum(e*2.,1.4)/2.**(j/2.4))[:,None]
    p=p+r.normal(size=p.shape)*(.003+.012*e[:,None]*turb/.03); M=np.array(q['M']); F=q['l']/36*H; v=(p-M[:3,3])@M[:3,:3]; z=-v[:,2]; ok=z>.06; z=np.maximum(z,.06); x=v[:,0]/z*F+W/2; y=H/2-v[:,1]/z*F; ok&=(x>2)&(x<W-3)&(y>2)&(y<H-3); xi,yi=np.clip(x,0,W-1).astype(int),np.clip(y,0,H-1).astype(int); d=np.linalg.norm(v,axis=1); ok&=~((al[yi,xi]>.5)&(iv[yi,xi]*d>1.01)); fd=np.sin(np.pi*np.clip(e/vi,0,1))**.7; return x[ok],y[ok],d[ok],fd[ok],r.random(n)[ok],r.random(n)[ok]
def polvo(O,b,q,t,al,iv,sol,cg,cv,n,fg,fv,ang,**k): # granos sueltos que brillan + velo suave; más brillo cerca del sol
    M,F=np.array(q['M']),q['l']/36*H; s=M[:3,:3].T@sol; nu=np.zeros((H,W),f32)
    def luz(x,y): v=np.stack([(x-W/2)/F,(H/2-y)/F,-np.ones_like(x)],-1); v/=np.linalg.norm(v,axis=1,keepdims=True); a=np.arccos(np.clip(v@s,-1,1)); return .10+1.5*np.exp(-a/ang)
    x,y,d,a,u,h=particulas(b,q,t,al,iv,n,**k); L=luz(x,y)*a; br=(.12+.88*(.5+.5*np.sin(t*(9+22*u)+h*40))**5)*(h**2*1.6+.15); sg=np.clip(.62+.55*u**3+np.abs(d-.55)/d*2.4,.6,4.5); G=np.zeros((H,W,3),f32); puntos(x.astype(f32),y.astype(f32),((L*br*fg)[:,None]*np.array(cg)[None]).astype(f32),sg.astype(f32),nu,G)
    k=dict(k,sem=k['sem']+50); x,y,d,a,u,h=particulas(b,q,t,al,iv,2600,**k); V=np.zeros((H//4,W//4,3),f32); puntos((x/4).astype(f32),(y/4).astype(f32),((luz(x,y)*a*fv*(.4+.6*u))[:,None]*np.array(cv)[None]).astype(f32),(2.2+5.5*h*a+3*u).astype(f32),nu[:H//4,:W//4],V); return O+G+cv2.resize(V,(W,H),interpolation=cv2.INTER_CUBIC).clip(0)
def compone(f,L,dp): # L: imagen lineal RGB sobre negro
    t=f/FPS; i=max(k for k in range(5) if CO[k]<=t+1e-6); u=(t-CO[i])/(CO[i+1]-CO[i]); q,al,iv=lee(dp,f); al=cierra(al) if i==2 else al; b=base(dp,i); M,F,D=direc(q); X,Y,Z=b['R'].T; A=al[...,None]; dis=1/np.maximum(iv,.05)
    x,y,z=D@X.astype(f32),D@Y.astype(f32),-(D@Z.astype(f32)); az=np.arctan2(x,z); el=np.arcsin(np.clip(y,-1,1)); an=lambda s:np.arccos(np.clip(D@s.astype(f32),-1,1)); c=lambda *k:np.array(k,f32); ex=lambda a,k:np.exp(-np.maximum(a,0)/k)[...,None]
    hz=lambda yy:math.asin(float(pix(b['q'],.5,yy)@Y))
    if i==0: # duna
        s=pix(b['q'],.665,.535+.012*u); r=an(s); e=el-hz(.735); g2=ex(r,.26)*c(1,.40,.13)*.75; S=ex(e,.13)*c(1.05,.36,.095)+ex(e,.40)*c(.30,.10,.085)+c(.018,.015,.036); n=sm(fbm(az*.9+t*.004,el*6.5,6),.50,.74)[...,None]*ex(e,.30); S=S*(1-.30*n)+n*(c(.75,.25,.085)*.40+g2*.9); S+=g2+ex(r,.055)*c(1,.56,.22)*1.7+sm(r,.0335,.0305)[...,None]*c(1,.80,.52)*13
        for h_,fr,sd,co in((.075,1.1,3.3,c(.60,.205,.070)),(.040,1.9,8.1,c(.30,.095,.040))): m=sm(h_*(fbm(az*fr+sd,np.zeros_like(az)+sd,4)*1.7-.35)-e,0,.0022)[...,None]; S=S*(1-m)+m*(co*(.65+.5*ex(np.abs(az-math.atan2(s@X,-(s@Z))),.25))+g2*.35)
        fo=(1-np.exp(-np.maximum(dis-.42,0)/1.5))[...,None]; L=L*(1-fo*.8)+A*fo*c(.95,.33,.10)*.55+A*(g2*.22+ex(r,.055)*c(1,.5,.2)*.35); O=L+S*(1-A); return polvo(O,b,q,t,al,iv,s,(1.,.62,.30),(1.,.47,.19),15000,34.,.36,.24,viento=(.17,.012,-.03),sube=.030,g=.028,vida=1.5,turb=.016,sem=1)
    if i==1: # ola
        lu=(L@c(.2,.6,.2))[...,None]; L=lu*(c(.03,.30,.42)*(1-sm(lu,.05,.8))+c(.62,.95,1.02)*sm(lu,.05,.8))*1.05; s=pix(b['q'],.80,.40); r=an(s); e=el-hz(.63); n=fbm(az*.8+t*.012,el*2.6-t*.004,6,1)[...,None]; S=(ex(e,.15)*c(.15,.36,.42)*.62+ex(e,.5)*c(.016,.052,.072)+c(.002,.006,.011))*(.20+1.5*n**1.6)+ex(r,.17)*c(.34,.66,.74)*.30*(.2+1.5*n)+ex(r,.030)*c(.9,1.,.95)*.75*(.3+n)
        m=sm(.010*(fbm(az*5+t*.1,np.zeros_like(az)+4,4)-.5)-e,0,.004)[...,None]; gl=sm(fbm(az*9,np.log(np.maximum(-e,.002))*2.2+t*.9,3),.60,.80)[...,None]*ex(np.abs(az-math.atan2(s@X,-(s@Z))),.16); S=S*(1-m)+m*(c(.012,.050,.064)+ex(-e,.05)*c(.05,.13,.15)+gl*c(.7,1.,1.)*.9); O=L*(1-.0)+A*ex(r,.20)*c(.3,.6,.65)*.12+S*(1-A)
        return polvo(O,b,q,t,al,iv,s,(.80,1.,1.),(.50,.80,.88),30000,16.,1.05,.36,viento=(-.15,.05,.02),sube=.15,g=.21,vida=1.25,turb=.014,sem=3)
    if i==2: # planeta
        s=pix(b['q'],.860,.606-.088*u); r=an(s); bl=lambda k:cv2.resize(cv2.GaussianBlur(cv2.resize(al,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),k/4),(W,H))[...,None]; ce=np.exp(-r/.40)[...,None]; S=np.zeros((H,W,3),f32)
        d,mg,T=S0; v=d@M[:3,:3]; zz=-v[:,2]; ok=zz>.05; zz=np.maximum(zz,1e-3); px,py=v[:,0]/zz*F+W/2,H/2-v[:,1]/zz*F; ok&=(px>-5)&(px<W+5)&(py>-5)&(py<H+5); puntos(px[ok].astype(f32),py[ok].astype(f32),(color(T[ok])*mg[ok,None]*7.5).astype(f32),np.clip(.72+.15*np.sqrt(mg[ok]),.72,1.6).astype(f32),(al>.5).astype(f32),S)
        S+=(bl(10)*c(.55,.80,1.)*1.7+bl(34)*c(.16,.42,1.)*.95)*(.05+1.25*ce)*(1-A)**2+(ex(r,.018)*c(1,.95,.88)*2.2+ex(r,.13)*c(.55,.70,1.)*.16)+sm(r,.0115,.0098)[...,None]*c(1,.97,.92)*18; return L+A*(ex(r,.05)*c(1,.86,.7)*.35)+S*(1-A)
    if i==3: # eclipse
        C4=(np.array([1.12,1.314,.384])-M[:3,3])@M[:3,:3]; cx,cy=C4[0]/-C4[2]*F+W/2,H/2-C4[1]/-C4[2]*F; R0=.4165/-C4[2]*F; dx,dy=_xx-cx,_yy-cy; rr=np.hypot(dx,dy)/R0; th=np.arctan2(dx,-dy); den=sm(rr,1.0+4/R0,1.0-4/R0)[...,None]; ray=fbm(np.cos(th)*2.4+5,np.sin(th)*2.4+9,5)*.62+fbm(np.cos(th)*8.+3,np.sin(th)*8.+1,3)*.38; k=np.maximum(rr-1,0)
        co=(np.exp(-k/.022)*.95+np.exp(-k/.16)*.60*(.10+2.1*ray**2)+np.exp(-k/.6)*.13*(.1+2.2*ray**2))[...,None]*c(1,.60,.28); th0=.35+.55*u; bx,by=cx+R0*math.sin(th0),cy-R0*math.cos(th0); r=np.hypot(_xx-bx,_yy-by)/H; di=sm(u,.12,.45); fl=(np.exp(-r/.010)*24+np.exp(-r/.035)*2.4+np.exp(-r/.16)*.42)[...,None]*c(1,.80,.56)*di; ray2=sum(np.exp(-np.abs((_xx-bx)*math.sin(a)+(_yy-by)*math.cos(a))/2.6)*np.exp(-r/.11) for a in(.0,.785,1.571,2.356))[...,None]*c(1,.82,.6)*1.7*di
        S=np.zeros((H,W,3),f32); d,mg,T=S0; v=d@M[:3,:3]; zz=-v[:,2]; ok=zz>.05; zz=np.maximum(zz,1e-3); px,py=v[:,0]/zz*F+W/2,H/2-v[:,1]/zz*F; ok&=(px>-5)&(px<W+5)&(py>-5)&(py<H+5); puntos(px[ok].astype(f32),py[ok].astype(f32),(color(T[ok])*mg[ok,None]*4.).astype(f32),np.clip(.72+.15*np.sqrt(mg[ok]),.72,1.6).astype(f32),((al>.5)|(rr<1)).astype(f32),S); return L*(1-den)+(S+co)*(1-A)*(1-den)+co*A*.42*(1-den)+(fl+ray2)*(1-.88*sm(rr,1.,1.-14/R0)[...,None])
    # ojo: noche con algo de bruma; al encenderse el faro, la bruma se ilumina
    en=float(np.interp(t,[12.18,12.22,12.27,12.33,12.40,12.46,12.52,12.9,13.],[0,.8,.1,0,.9,.3,1.,1.7,1.7])); n=fbm(az*.7+t*.02,el*1.6-t*.01,5)[...,None]; e=el-hz(.60); S=(ex(e,.20)*c(.012,.022,.042)+c(.0015,.0025,.006))*(.2+1.8*n); hi=cv2.resize(np.clip(L-.9,0,None),(W//4,H//4),interpolation=cv2.INTER_AREA); br=cv2.resize(cv2.GaussianBlur(hi,(0,0),20)+.7*cv2.GaussianBlur(hi,(0,0),70),(W,H))
    return L+S*(1-A)+br*c(.72,.86,1.)*(.9+.9*n)*en*.35
if __name__=='__main__': # prueba: python paisaje.py <prof> <imágenes> <salida> f,f,..
    import sys,time; dp,di,o,fs=sys.argv[1:5]; I=[]
    for f in map(int,fs.split(',')):
        a=time.time(); im=cv2.resize(cv2.imread(f'{di}/{f:05d}.jpg'),(W,H),interpolation=cv2.INTER_CUBIC).astype(f32)/255; L=compone(f,(im**2.2)[...,::-1],dp)[...,::-1]; hi=np.clip(cv2.resize(L,(270,480),interpolation=cv2.INTER_AREA)-.55,0,None)*2.2; L=L+cv2.resize((.5*cv2.GaussianBlur(hi,(0,0),5)+.35*cv2.GaussianBlur(hi,(0,0),16)+.3*cv2.GaussianBlur(hi,(0,0),42))*.62,(1080,1920)); L=np.where(L<.7,L,.7+.3*np.tanh((L-.7)/.3)); I.append((np.clip(L,0,1)**(1/2.2)*255).astype(np.uint8)); print(f,round(time.time()-a,2),flush=True)
    cv2.imwrite(o,cv2.resize(np.hstack(I),None,fx=.36,fy=.36,interpolation=cv2.INTER_AREA),[1,95])
