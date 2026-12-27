# lienzo.py: escena 3D → dibujo de cómic (usa libtinta.so)
import ctypes as C,numpy as np,cv2,math,os
D=os.path.dirname(os.path.abspath(__file__)); L=C.CDLL(D+'/libtinta.so'); cv2.setNumThreads(1); f4,i4='<f4','<i4'
PR=np.dtype([('tipo',i4),('grupo',i4),('mat',i4),('op',i4),('mus',i4),('hueso',i4),('capa',i4),('pad',i4),('k',f4),('de',f4),('R',f4,9),('T',f4,3),('p',f4,8),('bc',f4,3),('br',f4)])
HU=np.dtype([('R',f4,9),('T',f4,3)]); MA=np.dtype([('c',f4,(5,3)),('n',f4,14),('clase',i4),('tipo',i4)]); CA=np.dtype([('R',f4,9),('T',f4,3),('s',f4,4),('grupo',i4),('tex',i4),('modo',i4),('op',f4)]); CM=np.dtype([('o',f4,3),('R',f4,9),('f',f4),('cx',f4),('cy',f4),('w',i4),('h',i4),('tmax',f4)])
_i=(C.c_int*5)(); L.info(_i); assert list(_i)==[PR.itemsize,HU.itemsize,MA.itemsize,CA.itemsize,CM.itemsize],(list(_i),[x.itemsize for x in(PR,HU,MA,CA,CM)])
PLN=np.dtype([('R',f4,9),('T',f4,3),('sx',f4),('sz',f4),('mat',i4),('clave',i4),('capa',i4),('solo',i4)]); L.infop(_i); assert _i[0]==PLN.itemsize
fp=lambda a:a.ctypes.data_as(C.c_void_p); P_=C.POINTER(C.c_uint8)
# matrices rígidas
def T(x=0,y=0,z=0): m=np.eye(4); m[:3,3]=x,y,z; return m
def RX(a): a=math.radians(a); m=np.eye(4); c,s=math.cos(a),math.sin(a); m[1,1]=c; m[1,2]=-s; m[2,1]=s; m[2,2]=c; return m
def RY(a): a=math.radians(a); m=np.eye(4); c,s=math.cos(a),math.sin(a); m[0,0]=c; m[0,2]=s; m[2,0]=-s; m[2,2]=c; return m
def RZ(a): a=math.radians(a); m=np.eye(4); c,s=math.cos(a),math.sin(a); m[0,0]=c; m[0,1]=-s; m[1,0]=s; m[1,1]=c; return m
def eje(a,b,ref=(0,0,1)): # marco con el eje y de a hacia b
    a,b=np.asarray(a,float),np.asarray(b,float); y=b-a; h=np.linalg.norm(y); y=y/max(h,1e-9); r=np.asarray(ref,float); x=np.cross(y,r)
    if np.linalg.norm(x)<1e-5: x=np.cross(y,(1,0,0))
    x/=np.linalg.norm(x); z=np.cross(x,y); m=np.eye(4); m[:3,0],m[:3,1],m[:3,2],m[:3,3]=x,y,z,a; return m,h
hexa=lambda s:(int(s[5:7],16),int(s[3:5],16),int(s[1:3],16)) # bgr
def mat(luz,medio,sombra,hondo,brillo=None,t1=.30,t2=-.02,t3=.42,plumas=.55,plumaf=1.,tex=.10,texf=16.,bri=0.,brt=.965,rim=.8,borde=1.,blando=.05,aniso=.28,emite=0.,clase=0,tipo=0): return dict(c=[hexa(x) for x in(luz,medio,sombra,hondo,brillo or luz)],n=[t1,t2,t3,plumas,plumaf,tex,texf,bri,brt,rim,borde,blando,aniso,emite],clase=clase,tipo=tipo)
class Escena:
    def __init__(s): s.P=[]; s.H=[np.eye(4)]; s.M=[]; s.nm={}; s.K=[]; s.TX=[]; s.ntx={}; s.g=0; s.PL=[]
    def grupo(s): s.g+=1; return s.g
    def hueso(s,m): s.H.append(m); return len(s.H)-1
    def material(s,nombre,**k):
        if nombre not in s.nm: s.nm[nombre]=len(s.M); s.M.append(mat(**k))
        return s.nm[nombre]
    def prim(s,tipo,g,m,h,loc,p,k=0.,op=0,mus=0,de=0.,capa=1): # h: hueso; loc: matriz respecto al hueso
        W=s.H[h]@loc; p=list(p)+[0]*(8-len(p)); c=W[:3,3]
        if tipo==0: r=max(p[:3])
        elif tipo==1: c=c+W[:3,1]*p[0]*.5; r=p[0]*.5+max(p[1],p[2])*max(1,p[3])
        elif tipo==2: r=math.sqrt(p[0]**2*(1+abs(p[4]))**2+p[1]**2+p[2]**2*(1+abs(p[5]))**2)
        elif tipo==3: r=math.hypot(p[0]*max(1,p[3]),p[1])
        elif tipo==4: r=p[0]+p[1]*max(1,p[4])
        elif tipo==6: r=math.hypot(p[0],max(p[1],p[2])*max(1,p[3]))
        else: r=1e5
        s.P.append((tipo,g,m,op,mus,h,capa,0,k,de,W[:3,:3].T.ravel(),W[:3,3],p,c,r))
    def elip(s,g,m,h,c,r,k=.03,rot=None,**o): s.prim(0,g,m,h,T(*c) if rot is None else T(*c)@rot,r,k,**o)
    def cono(s,g,m,h,a,b,r1,r2,k=.03,ez=1.,ref=(0,0,1),**o): M,l=eje(a,b,ref); s.prim(1,g,m,h,M,(max(l,1e-4),r1,r2,ez),k,**o)
    def caja(s,g,m,h,c,r,rr=.01,k=0.,rot=None,tx=0.,tz=0.,**o): s.prim(2,g,m,h,T(*c) if rot is None else T(*c)@rot,(r[0],r[1],r[2],min(rr,min(r)*.999),tx,tz),k,**o)
    def cil(s,g,m,h,c,R,al,rr=.004,k=0.,rot=None,ez=1.,**o): s.prim(3,g,m,h,T(*c) if rot is None else T(*c)@rot,(R,al,min(rr,R*.99,al*.99),ez),k,**o)
    def toro(s,g,m,h,c,R,r,arco=180.,k=0.,rot=None,ez=1.,**o): a=math.radians(arco); s.prim(4,g,m,h,T(*c) if rot is None else T(*c)@rot,(R,r,math.sin(a),math.cos(a),ez),k,**o)
    def corte(s,g,m,h,c,rot,op=2,k=.004,**o): s.prim(5,g,m,h,T(*c)@rot,(0,),k,op=op,**o) # semiespacio lleno bajo su plano
    def tubo(s,g,m,h,a,b,r1,r2,rr=.004,k=0.,ez=1.,ref=(0,0,1),**o): M,l=eje(a,b,ref); s.prim(6,g,m,h,M@T(0,l/2,0),(l/2,r1,r2,ez,rr),k,**o)
    def textura(s,nombre,a=None):
        if nombre not in s.ntx: s.ntx[nombre]=len(s.TX); s.TX.append(np.ascontiguousarray(a,np.uint8))
        return s.ntx[nombre]
    def plano(s,m,mat4,sx=30.,sz=30.,capa=1,solo=0): g=s.grupo(); s.PL.append((mat4[:3,:3].T.ravel(),mat4[:3,3],sx,sz,m,g,capa,solo)); return g # rectángulo: normal = eje y
    def calco(s,g,h,c,tam,tex,rot=None,cara=.05,op=1.): W=s.H[h]@(T(*c) if rot is None else T(*c)@rot); s.K.append((W[:3,:3].T.ravel(),W[:3,3],(*tam,cara),g,tex,0,op))
def camara(ojo,mira,fov=40,W=1080,H=1920,giro=0.,dx=0.,dy=0.,tmax=40.): # fov vertical
    o,m=np.asarray(ojo,float),np.asarray(mira,float); z=m-o; z/=np.linalg.norm(z); x=np.cross(z,(0,1,0)); x/=np.linalg.norm(x); y=np.cross(x,z); c,s=math.cos(math.radians(giro)),math.sin(math.radians(giro)); x,y=c*x+s*y,-s*x+c*y
    return dict(o=o,R=np.stack([x,y,z]),f=H/2/math.tan(math.radians(fov)/2),W=W,H=H,cx=W/2+dx,cy=H/2+dy,tmax=tmax)
def proy(cam,p): v=cam['R']@(np.asarray(p,float)-cam['o']); return cam['cx']+cam['f']*v[0]/v[2],cam['cy']-cam['f']*v[1]/v[2],v[2]
_rg=np.random.default_rng(3)
def _campo(s):
    q=np.fft.fftfreq(1024)[:,None]**2+np.fft.rfftfreq(1024)[None]**2; a=np.fft.irfft2(np.fft.rfft2(_rg.normal(0,1,(1024,1024)))*np.exp(-2*(math.pi*s)**2*q),s=(1024,1024)).astype(np.float32); return np.ascontiguousarray(a/a.std())
_N=[_campo(26),_campo(9),_campo(46),_campo(60)]
def campo(i,W,H,ox,oy,esc=1.): # ruido de pantalla que se repite sin costura
    w,h=max(2,int(W/esc)),max(2,int(H/esc)); a=_N[i]; r=np.take(np.take(a,(np.arange(h)+oy)%1024,0),(np.arange(w)+ox)%1024,1); return cv2.resize(r,(W,H),interpolation=cv2.INTER_LINEAR)
def dibuja(E,cam,luz=(.45,.75,.55),contra=(-.8,.35,-.5),rimc='#ffd08a',ss=1.5,centro=(0,1,0),radio=1.6,SN=1024,capa=1,capas=None,esc=None,n=0,linea=1.,fondo=None,hervor=1.,crudo=False,tinta='#120c0d',salto=.012,sombra_op=.80,solosom=0):
    W,H=int(cam['W']*ss),int(cam['H']*ss); P=np.array(E.P,PR); P=P[np.argsort(P['grupo'],kind='stable')]; HH=np.zeros(len(E.H),HU)
    for i,m in enumerate(E.H): HH[i]['R']=m[:3,:3].T.ravel(); HH[i]['T']=m[:3,3]
    MM=np.zeros(max(1,len(E.M)),MA)
    for i,m in enumerate(E.M): MM[i]['c']=m['c']; MM[i]['n']=m['n']; MM[i]['clase']=m['clase'] or i+1; MM[i]['tipo']=m['tipo']
    KK=np.array(E.K,CA) if E.K else np.zeros(1,CA); cm=np.zeros(1,CM); cm['o']=cam['o']; cm['R']=cam['R'].ravel(); cm['f']=cam['f']*ss; cm['cx']=cam['cx']*ss; cm['cy']=cam['cy']*ss; cm['w']=W; cm['h']=H; cm['tmax']=cam['tmax']
    l=np.asarray(luz,float); l/=np.linalg.norm(l); r=np.cross((0,1,0),l); r/=np.linalg.norm(r); u=np.cross(l,r); B=np.float32([r,u,l]); c=np.float32(centro); SZ=np.zeros((SN,SN),np.float32); F=C.c_float
    L.sombra(fp(P),len(P),fp(B),fp(c),F(radio),SN,fp(SZ),2 if capas is None else capas)
    z=np.zeros((H,W),np.float32); nb=np.zeros((H,W,3),np.float32); lb=np.zeros((H,W,3),np.float32); key=np.full((H,W),-1,np.int32); mb=np.full((H,W),-1,np.int32); pl=np.full((H,W),1e6,np.float32); df=np.zeros((H,W),np.float32); vi=np.ones((H,W),np.float32); ao=np.ones((H,W),np.float32); ca=np.zeros((H,W,4),np.float32)
    PLA=np.array(E.PL,PLN) if E.PL else np.zeros(1,PLN); so=np.zeros((H,W),np.float32)
    nt=len(E.TX); tx=(C.c_void_p*max(1,nt))(*[t.ctypes.data for t in E.TX]) if nt else (C.c_void_p*1)(); tw=(C.c_int*max(1,nt))(*[t.shape[1] for t in E.TX]) if nt else (C.c_int*1)(); th=(C.c_int*max(1,nt))(*[t.shape[0] for t in E.TX]) if nt else (C.c_int*1)()
    L.traza(fp(P),len(P),fp(HH),fp(MM),fp(cm),fp(KK),len(E.K),tx,tw,th,fp(B),fp(c),F(radio),SN,fp(SZ),capa,0,H,fp(PLA),len(E.PL),fp(so),fp(z),fp(nb),fp(lb),fp(key),fp(mb),fp(pl),fp(df),fp(vi),fp(ao),fp(ca))
    if solosom: # solo la sombra del suelo, rellena también bajo las figuras
        q=np.where(z>0,cv2.dilate(so,np.ones((9,9),np.uint8)),so) if (so>0).any() else so; q=np.clip(cv2.GaussianBlur(q.astype(np.float32),(0,0),1.3*ss),0,1)*sombra_op; q=(cv2.resize(q,(cam['W'],cam['H']),interpolation=cv2.INTER_LINEAR) if ss!=1 else q)[...,None]; return fondo.astype(np.float32)*(1-q)+np.float32(hexa('#0d0a10'))*q
    out=np.zeros((H,W,3),np.float32); tin=np.zeros((H,W),np.float32); ton=np.ones((H,W),np.float32); l2=np.asarray(contra,float); l2/=np.linalg.norm(l2)
    if esc is None: q=z[z>0]; esc=cam['f']/max(.2,float(np.median(q)) if q.size else 3)/9.5
    L.pinta(fp(MM),fp(cm),fp(np.float32(l)),fp(np.float32(l2)),fp(np.float32(hexa(rimc))),F(esc),F(n%3),0,H,fp(z),fp(nb),fp(lb),fp(mb),fp(pl),fp(df),fp(vi),fp(ao),fp(ca),fp(out),fp(tin),fp(ton))
    bo=np.zeros((H,W),np.uint8); L.bordes(W,H,fp(z),fp(key),fp(nb),fp(bo),F(salto)); hay=(key>=0).astype(np.uint8)
    if crudo: return dict(z=z,nb=nb,key=key,mb=mb,out=out,tin=tin,ton=ton,bo=bo,ao=ao,vi=vi,hay=hay)
    s=ss*linea; ox,oy=[(0,0),(311,97),(173,541)][n%3]; n1=campo(0,W,H,ox,oy,ss*1.1); n2=campo(1,W,H,oy,ox,ss*1.1); to=cv2.GaussianBlur(cv2.erode(ton,np.ones((5,5),np.uint8)),(0,0),3*ss)
    d1=cv2.distanceTransform((bo!=1).astype(np.uint8),cv2.DIST_L2,3); d2=cv2.distanceTransform((bo==0).astype(np.uint8),cv2.DIST_L2,3)
    w1=s*np.clip(1.75+1.35*(1-to)+.62*n1+.26*n2,.35,5); w2=s*np.clip(.95+.8*(1-to)+.5*n1+.22*n2,.1,3.4); ink=np.maximum(np.clip(w1-d1+.6,0,1),np.clip(w2-d2+.6,0,1)); ink=np.maximum(ink,tin)
    al=cv2.GaussianBlur(hay.astype(np.float32),(0,0),.5*ss) if fondo is not None else None
    ik=np.float32(hexa(tinta)); img=out*(1-ink[...,None])+ik*ink[...,None]; a=np.maximum(hay.astype(np.float32),ink)
    im=np.dstack([img*a[...,None],a]); # premultiplicado
    if E.PL and so.any(): # sombra sobre un fondo pintado
        q=np.clip(cv2.GaussianBlur(so,(0,0),1.2*ss)*(1-a)*1.0,0,1)*sombra_op; im=np.dstack([im[...,:3]+np.float32(hexa('#0d0a10'))*q[...,None],a+(1-a)*q])
    if hervor: # pulso de la línea: cada dibujo tiembla un pelo
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); am=.85*ss*hervor; im=cv2.remap(im,xx+am*campo(2,W,H,oy,ox,ss),yy+am*campo(3,W,H,ox,oy,ss),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if ss!=1: im=cv2.resize(im,(cam['W'],cam['H']),interpolation=cv2.INTER_AREA)
    if fondo is None: return im
    return np.clip(fondo.astype(np.float32)*(1-im[...,3:])+im[...,:3],0,255).astype(np.uint8)
