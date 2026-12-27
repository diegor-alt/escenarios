# Esculpe la cabeza de la serpiente: superficie lisa por costillas, ojos, ceja, boca, narinas, y encima placa a placa.
# Unidades: el largo de la cabeza vale 1. z hacia el hocico, x a su izquierda/derecha, y arriba. v=0 arriba, v=±1 abajo.
import numpy as np, sys, time
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter, map_coordinates
R0=.172
VK=np.array([0,24,45,73,100,114,132,154,180])/180
ZS=np.array([-.24,-.12,0,.10,.22,.34,.46,.58,.70,.80,.88,.95,1.0])
T={ # x de los puntos 1..7 e y de los 0..8 en cada estación a partir de z=.10
'x1':[.078,.095,.115,.125,.122,.102,.080,.068,.058,.050],'x2':[.138,.174,.220,.250,.246,.196,.150,.128,.112,.100],'x3':[.178,.240,.300,.316,.284,.212,.170,.150,.134,.122],
'x4':[.182,.258,.328,.346,.312,.250,.206,.180,.160,.144],'x5':[.168,.242,.310,.328,.298,.242,.200,.172,.150,.134],'x6':[.138,.205,.268,.288,.268,.226,.188,.160,.136,.118],'x7':[.080,.115,.150,.164,.155,.132,.110,.094,.080,.070],
'y0':[.182,.198,.206,.202,.186,.155,.124,.100,.080,.066],'y1':[.166,.186,.202,.207,.192,.158,.124,.098,.077,.062],'y2':[.124,.146,.170,.188,.182,.146,.112,.086,.065,.050],
'y3':[.045,.050,.058,.070,.070,.052,.038,.026,.016,.010],'y4':[-.035,-.042,-.040,-.030,-.024,-.024,-.026,-.028,-.030,-.030],'y5':[-.078,-.086,-.080,-.068,-.061,-.060,-.060,-.060,-.058,-.055],
'y6':[-.118,-.126,-.124,-.114,-.106,-.102,-.097,-.092,-.086,-.080],'y7':[-.158,-.166,-.168,-.160,-.150,-.142,-.133,-.124,-.113,-.103],'y8':[-.172,-.176,-.177,-.170,-.160,-.151,-.141,-.131,-.119,-.108]}
X=np.zeros((len(ZS),9));Y=np.zeros((len(ZS),9))
for i in range(3): X[i]=R0*np.sin(VK*np.pi);Y[i]=R0*np.cos(VK*np.pi)
for k in range(1,8): X[3:,k]=T[f'x{k}']
for k in range(9): Y[3:,k]=T[f'y{k}']
CX=CubicSpline(ZS,X,axis=0);CY=CubicSpline(ZS,Y,axis=0)
ZC,EC,YC=.855,2.7,-.043
def costilla(z,f,v): # z,f: (n,), v en [-1,1]: (m,) → (n,m,3)
    xx=CX(z);yy=CY(z);av=np.abs(v)
    # espejo para que arriba y abajo la curva cierre lisa
    vk=np.concatenate([-VK[:0:-1],VK,2-VK[-2::-1]]);a=np.concatenate([-xx[:,:0:-1],xx,-xx[:,-2::-1]],1);b=np.concatenate([yy[:,:0:-1],yy,yy[:,-2::-1]],1)
    x=CubicSpline(vk,a,axis=1)(av)*np.sign(v)[None,:];y=CubicSpline(vk,b,axis=1)(av)
    f=f[:,None];return np.stack([x*f,YC+(y-YC)*f,np.repeat(z[:,None],len(v),1)],-1)
def eje(t): # t 0..1 → z y encogimiento; la punta va por superelipse
    t=np.asarray(t,float);zi=-.24;tc=.80;z=np.where(t<tc,zi+(ZC-zi)*t/tc,0);f=np.ones_like(t);p=np.clip((t-tc)/(1-tc),0,1)*np.pi/2
    z=np.where(t<tc,z,ZC+(1-ZC)*np.sin(p)**(2/EC));f=np.where(t<tc,1,np.cos(p).clip(0)**(2/EC));return z,f
_t=np.linspace(0,1,6001);_z,_f=eje(_t);_p=costilla(_z,_f,np.array([.36]))[:,0];_S=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(_p,axis=0),axis=1))]);STOT=_S[-1]
def fila(s): return eje(np.interp(np.asarray(s)*STOT,_S,_t)) # s 0..1 repartido por longitud real
def normales(P): # malla (n,m,3) cerrada en v
    du=np.gradient(P,axis=0);dv=(np.roll(P,-1,1)-np.roll(P,1,1))*.5;n=np.cross(du,dv);l=np.linalg.norm(n,axis=-1,keepdims=True);n/=np.maximum(l,1e-12)
    n[-1]=[0,0,1];n[-2]=(n[-2]+n[-3])*.5;n[-2]/=np.linalg.norm(n[-2],axis=-1,keepdims=True);return n
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
OJO=dict(z=.640,v=.385,r=.0690,sale=.46)
class Cabeza:
    def __init__(s,nu=1536,nv=2048):
        s.nu,s.nv=nu,nv;s.s=np.linspace(0,1,nu);s.v=(np.arange(nv)+.5)/nv*2-1;z,f=fila(s.s);s.z,s.f=z,f;s.P=costilla(z,f,s.v);s.N=normales(s.P);s.rasgos()
    def en(s,A,z,v): # muestra la malla en (z,v), solo zona sin punta
        i=np.interp(z,s.z[:np.searchsorted(s.z,.9999)],np.arange(np.searchsorted(s.z,.9999)));j=(np.asarray(v)+1)/2*s.nv-.5
        return np.stack([map_coordinates(A[...,k],[np.atleast_1d(i),np.atleast_1d(j)%s.nv],order=1,mode='grid-wrap') for k in range(3)],-1)
    def rasgos(s):
        P,N=s.P,s.N;Z=s.z[:,None];av=np.abs(s.v)[None,:];h=np.zeros(P.shape[:2]);s.ojos=[]
        # ceja: cresta que cae hacia el hocico, afilada por debajo
        bz=np.array([.36,.46,.56,.66,.76,.86]);bv=np.array([.235,.232,.244,.272,.318,.36]);ba=np.array([0,.020,.042,.046,.022,0]);vb=np.interp(s.z,bz,bv)[:,None];am=np.interp(s.z,bz,ba)[:,None]
        d=(av-vb);am=gaussian_filter(am,(s.nu/90,0));h+=am*np.where(d<0,np.exp(-(d/.090)**2),np.exp(-(d/.026)**2))
        # músculo de la mandíbula y hendidura delante del ojo
        h+=.016*np.exp(-((Z-.36)/.12)**2-((av-.50)/.12)**2);h-=.012*np.exp(-((Z-.80)/.07)**2-((av-.42)/.07)**2);h-=.016*np.exp(-((Z-.44)/.22)**2-(av/.080)**2)
        P=P+N*h[...,None];N=normales(P)
        # ojos: cuenca y bola
        for sg in (1,-1):
            c=s.en(P,OJO['z'],sg*OJO['v'])[0];n=s.en(N,OJO['z'],sg*OJO['v'])[0];n/=np.linalg.norm(n);r=OJO['r'];cen=c-n*r*(1-OJO['sale']);s.ojos.append((cen,n,r))
            d=np.linalg.norm(P-c,axis=-1);cu=(1-sm(r*.86,r*1.20,d))*sm(-.004,.034,av-np.interp(s.z,bz,bv)[:,None]);P=P-N*(cu*r*.95)[...,None]+N*(.0065*np.exp(-((d-r*1.26)/(r*.17))**2)*sm(.0,.06,av-np.interp(s.z,bz,bv)[:,None]))[...,None]
        # narinas y foseta
        for z,v,dd,rr,bo in ((.935,.33,.030,.0165,.0050),(.792,.455,.020,.0150,.0035)):
            for sg in (1,-1):
                c=s.en(P,z,sg*v)[0];e=P-c;q=np.sqrt((e[...,0]/1.0)**2+(e[...,1]/.80)**2+(e[...,2]/1.15)**2);P=P-N*(dd*np.exp(-(q/rr)**4))[...,None]+N*(bo*np.exp(-((q-rr*1.42)/(rr*.36))**2))[...,None]
        # boca: surco que recorre todo el hocico y sube en la comisura
        vm=.633+.030*np.exp(-((s.z-.30)/.07)**2);med=np.linalg.norm(np.diff(P,axis=1),axis=-1).mean(1)*s.nv/2;dm=(av-vm[:,None])*med[:,None];lar=sm(.27,.36,s.z)[:,None]
        h=-.020*np.exp(-np.abs(dm/.0060)**1.6)*lar;h+=(.0055*np.exp(-((dm+.018)/.014)**2)-.0045*np.exp(-((dm-.016)/.014)**2))*lar
        s.boca=np.exp(-(dm/.0065)**2)*lar;s.dm=dm;P=P+N*h[...,None];s.P=P;s.N=normales(P)
# ---------- placas ----------
NC=22;CW=2*np.pi*R0/NC;RS=.0465
def semillas(C,rng):
    S=[];I=[];K=[];n=[0];C.reja={}  # posición, placa, montado (cuánto pisa a la siguiente)
    def pon(p,i,k): S.append(np.asarray(p));I.append(i);K.append(k)
    def nueva(): n[0]+=1;return n[0]-1
    P=C.P;zok=C.z<.9995
    # reja del cuello (igual que la del cuerpo) y placas del vientre
    f=int(np.ceil(.36/RS))
    for r in range(-6,int(.085/RS)+1):
        z=r*RS
        for c in range(NC):
            v=((c+.5*(r%2))/NC*2+1)%2-1
            if abs(v)>.79: continue
            a=v*np.pi;q=C.en(P,z,v)[0] if z>=-.235 else np.array([R0*np.sin(a),R0*np.cos(a),z]);i=nueva();C.reja[i]=(r,c+.5*(r%2));pon(q,i,1.)
        i=nueva();C.reja[i]=(r,None)
        for v in (.87,.935,1.,-.935,-.87):
            a=v*np.pi;q=C.en(P,z,v)[0] if z>=-.235 else np.array([R0*np.sin(a),R0*np.cos(a),z]);pon(q,i,1.2)
    # del labio, por longitud desde la punta
    def labio(vv,paso,ini,fin,k):
        for sg in (1,-1):
            i0=np.searchsorted(C.z,.30);L=np.arange(C.nu-2,i0,-1);j=int((sg*vv[0]+1)/2*C.nv);l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P[L,j],axis=0),axis=1))]);a=ini
            while a<l[-1]-fin:
                q=L[np.searchsorted(l,a+rng.normal(0,.002))];i=nueva()
                for w in vv: pon(P[q,int((sg*w+1)/2*C.nv)],i,k)
                a+=paso*(1+.18*a)
    labio((.603,.572),.066,.082,.0,.1);labio((.660,.695),.074,.085,.0,.1)
    # rostral y mental
    q=C.nu-1-np.array([26,52]);i=nueva()
    for a in q:
        for v in (0.,.30,-.30): pon(P[int(a*.0+C.nu-1-(C.nu-1-a)*1.0),int((v+1)/2*C.nv)%C.nv],i,0)
    i=nueva()
    for a in q[:1]:
        for v in (1.,.86,-.86): pon(P[int(a),int((v+1)/2*C.nv)%C.nv],i,0)
    # supraocular: una sola placa larga sobre cada ojo
    for sg in (1,-1):
        i=nueva()
        for z,v in ((.49,.212),(.54,.216),(.59,.225),(.64,.240),(.69,.258),(.735,.280)): pon(C.en(P,z,sg*v)[0],i,0)
    # anillo de escamas del ojo
    for sg,(cen,no,r) in zip((1,-1),C.ojos):
        pon(cen+no*r*.2,-1-(sg<0),0);t1=np.cross(no,[0,1,0]);t1/=np.linalg.norm(t1);t2=np.cross(t1,no)
        for a in np.linspace(0,2*np.pi,12,endpoint=False)+.2:
            if np.sin(a)>.50: continue
            q=cen+no*r*.30+(t1*np.cos(a)+t2*np.sin(a))*r*1.42;pon(q,nueva(),.1)
    # resto de la cabeza: puntos separados según el tamaño que toca en cada zona
    zz,vv=np.meshgrid(np.linspace(.06,.999,700),np.linspace(.004,.996,500),indexing='ij');s1=np.interp(zz.ravel(),C.z,np.arange(C.nu));PP=np.stack([map_coordinates(P[...,k],[s1,(vv.ravel()+1)/2*C.nv-.5],order=1) for k in range(3)],-1)
    zz=zz.ravel();vv=vv.ravel()
    arr=np.interp(zz,[.06,.2,.34,.48,.62,.76,.90,1.],[.040,.046,.062,.076,.080,.070,.056,.048]);lad=np.interp(zz,[.06,.2,.4,.6,.8,1.],[.042,.050,.054,.046,.046,.046]);aba=np.interp(zz,[.06,.3,.6,.9],[.05,.066,.072,.060])
    ta=np.where(vv<.19,arr,np.where(vv<.30,arr+(lad-arr)*(vv-.19)/.11,np.where(vv<.62,lad,aba)))
    o=rng.permutation(len(zz));fijas=[np.array(S)];eje=[];acep=[];T1=cKDTree(fijas[0]);d0=T1.query(PP,workers=4)[0];o=o[(d0[o]>ta[o]*.80)]
    acP=np.zeros((900,3));na=0
    for q in o:
        p=PP[q];rmin=ta[q]*.93
        if na and np.min(((acP[:na]-p)**2).sum(1))<rmin*rmin: continue
        if p[0]<rmin*.5:
            if p[0]>rmin*.22 or vv[q]>.5: continue
            p=p.copy();p[0]=0
        acP[na]=p;na+=1;k=sm(.34,.10,zz[q])*1.0
        i=nueva();pon(p,i,k)
        if p[0]>0: pon(p*[-1,1,1]+rng.normal(0,.0035,3),nueva(),k)
    return np.array(S),np.array(I),np.array(K),n[0]
def placas(Q,S,I,K,eje,vec=9,surco=.0034,hs=1.):
    """altura de escama en los puntos Q (n,3); eje: dirección hacia la cabeza en cada punto"""
    d,ix=cKDTree(S).query(Q,k=vec,workers=4);ids=I[ix];i1=ids[:,0];ot=ids!=i1[:,None];j=np.argmax(ot,1);j=np.where(ot.any(1),j,vec-1);a=ix[:,0];b=ix[np.arange(len(Q)),j];db=d[np.arange(len(Q)),j]
    # el borde con la vecina: mínimo entre todas las de otra placa
    D=np.full(len(Q),9.)
    for k in range(1,vec):
        m=ids[:,k]!=i1;e=np.linalg.norm(S[ix[:,k]]-S[a],axis=1);w=(d[:,k]**2-d[:,0]**2)/(2*np.maximum(e,1e-6));D=np.where(m,np.minimum(D,w),D)
    rc=np.linalg.norm(S[b]-S[a],axis=1)*.5;q=np.clip(D/np.maximum(rc,.012),0,1);ax=((Q-S[a])*eje).sum(1)/np.maximum(rc,.012)
    k=K[a];dom=(1-(1-q)**2.4)*rc*.17;mon=-ax*k*rc*.16;sur=-np.exp(-(D/surco)**2)*(.0042-.0012*k);return dict(h=(dom+mon+sur)*hs,D=D,q=q,id=i1,a=a,ax=ax,rc=rc,k=k)
def ruido(sh,s,rng,env=(False,True)):
    n=rng.standard_normal(sh).astype(np.float32);n=gaussian_filter(n,s,mode=('wrap' if env[0] else 'nearest','wrap' if env[1] else 'nearest'));return n/n.std()
def micro(sh,rng,env,esc=1.):
    """arrugas finas a lo largo y a lo ancho, poros y arañazos"""
    a=ruido(sh,(7*esc,1.3*esc),rng,env);b=ruido(sh,(1.3*esc,6*esc),rng,env);c=ruido(sh,(1.1*esc,1.1*esc),rng,env);g=ruido(sh,(26*esc,26*esc),rng,env);w=sm(-.8,.8,ruido(sh,(40*esc,40*esc),rng,env))
    return (a*w+b*(1-w))*.62+c*.30,g
