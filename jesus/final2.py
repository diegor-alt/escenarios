# montaje: python final.py salida.mp4   |   python final.py prueba.jpg esc:f,esc:f...
import os,sys,json,math,subprocess; import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from tono import tono; from leer import leer; import pared,sangre,intermedio
J=os.environ.get('JD','/tmp/claude-0/s/805329790446/scratchpad/jesus/f_'); W,H=1080,1920; FPS=24
RAYOS={'gancho':[(-.03,1.5),(1.22,.9)],'corona':[(.55,1.),(2.45,.6)],'subida':[(.95,1.1),(3.25,.9)],'cruz':[(1.1,.6),(3.9,.7),(5.25,1.5),(6.3,.6)]}
def luzr(v,t):
    r=0.
    for a,k in RAYOS.get(v,[]):
        d=t-a
        if 0<=d<.62: r+=k*(math.exp(-d/.07)+.85*math.exp(-((d-.17)/.035)**2)+.5*math.exp(-max(0,d-.24)/.11)*(d>.24))
    return r if r>.012 else 0.
def sm(x,a=0.,b=1.): x=max(0,min(1,(x-a)/(b-a))); return x*x*(3-2*x)
EXP=dict(gancho=1.7,caliz=1.05,cena=1.35,corona=1.95,subida=1.24,cruz=1.27,charco=1.35,tumba=1.15); KR=dict(gancho=1.45,corona=1.6,subida=1.9,cruz=1.9)
ORDEN=['gancho','caliz','cena','corona','subida','cruz','charco','tumba']; CR={'gancho':3,'caliz':12,'cena':9,'corona':3,'subida':3,'cruz':10,'charco':14} # fotogramas de encadenado con la siguiente
# texto: (escena, desde, hasta, líneas, y, tamaño, cita)
TX=[('gancho',.0,1.9,'Todo empezó|en una cena.',300,104,''),('caliz',.55,3.0,'La última cena.',300,104,''),('cena',.7,3.35,'«Esto es mi cuerpo.»',300,92,'Lucas 22,19'),('cena',3.75,5.9,'«Esta es mi sangre.»',300,92,'Mateo 26,28'),
('corona',.45,2.55,'«Él herido fue|por nuestras rebeliones.»',290,84,'Isaías 53,5'),('subida',.5,4.4,'«Y él, cargando su cruz,|salió…»',235,84,'Juan 19,17'),('cruz',.8,3.6,'«Padre, perdónalos.»',300,92,'Lucas 23,34'),('cruz',5.2,6.75,'«Todo está cumplido.»',290,92,'Juan 19,30'),('charco',2.05,3.45,'Pero no terminó ahí.',300,92,''),('tumba',2.6,9.,'«No está aquí.|Ha resucitado.»',270,108,'Lucas 24,6')]
FO={}
def font(k,s): return FO.setdefault((k,s),ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+f'/Cormorant-{k}.ttf',s))
def texto(o,v,t):
    for e,a,b,s,y,sz,ci in TX:
        if e!=v or not a<=t<=b: continue
        al=sm(t,a,a+.45)*(1-sm(t,b-.4,b)); im=Image.new('L',(W,H)); d=ImageDraw.Draw(im); L=s.split('|')
        for i,l in enumerate(L): d.text((W/2,y+i*sz*1.02),l,font=font('600-normal' if '«' not in l and '»' not in s else '500-italic',sz),fill=255,anchor='mm')
        if ci: d.text((W/2,y+len(L)*sz*1.02-sz*.10),ci,font=font('500-normal',44),fill=205,anchor='mm')
        m=np.asarray(im,np.float32)/255; m=cv2.GaussianBlur(m,(0,0),.1+7*(1-sm(t,a,a+.45))) if t<a+.45 else m; sh=cv2.GaussianBlur(m,(0,0),22)*1.7+cv2.GaussianBlur(m,(0,0),5)*.5; o=o*(1-.62*np.clip(sh,0,1)*al)[...,None]; o=o*(1-(m*al)[...,None])+(m*al)[...,None]*np.array([.90,.965,1.],np.float32)
    return o
def sinbrillos(a): # la sangre de la mano: fuera los puntitos blancos, queda un brillo húmedo suave
    a=a.astype(np.float32); K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)); op=cv2.morphologyEx(cv2.GaussianBlur(a,(0,0),.6),cv2.MORPH_OPEN,K); g,r=op[...,1],op[...,2]
    m=((r>.25)&(r>g*3.2)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),2.)[...,None]
    me=cv2.GaussianBlur(np.stack([cv2.medianBlur(op[...,i],5) for i in range(3)],-1),(0,0),1.); br=cv2.GaussianBlur((a-op).max(2),(0,0),5.)[...,None]*.22; return a*(1-m)+(me+br)*m
C={}
def raw(v,f,p):
    k=(v,f,p)
    if k not in C:
        q=f'{J}{v}/{f:05d}_{p}.exr'; C[k]=np.log2(1+16*np.maximum(pared.corrige(leer(q),f) if v=='cena' else leer(q),0)) if os.path.exists(q) else None
        if v=='cruz' and p=='a' and f<70 and C[k] is not None and C[k].shape[0]<1900: C[k]=sinbrillos(C[k])
        if v=='gancho' and C[k] is not None: C[k]=sangre.parpado(C[k])
        while len(C)>14: del C[next(iter(C))]
    return C[k]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def gris(a): return (np.clip(cv2.cvtColor(a/(1+a)*1.3,cv2.COLOR_BGR2GRAY),0,1)*255).astype(np.uint8)
def warp(b,fl,k=1.):
    h,w=b.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(b,X+k*fl[...,0],Y+k*fl[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
INF={}; PA={}
def pasos(v): # los fotogramas dibujados de verdad
    if v not in PA:
        PA[v]=sorted({int(x[:5]) for x in os.listdir(J+v) if x[5:] in('_a.exr','_b.exr') and x[:5].isdigit()})
    return PA[v]
def capa(v,f,p):
    S=pasos(v); a=raw(v,f,p) if f in S else None
    pr=[k for k in S if k<f]; po=[k for k in S if k>f]; A=raw(v,pr[-1],p) if pr else None; B=raw(v,po[0],p) if po else None
    if a is not None: # estabiliza el grano con los vecinos
        g=gris(a); s=a.copy(); w=np.ones(a.shape[:2]+(1,),np.float32); ab=cv2.GaussianBlur(a,(0,0),1.5)
        for b in(A,B):
            if b is None: continue
            bw=warp(b,dis.calc(g,gris(b),None)); e=np.abs(cv2.GaussianBlur(bw,(0,0),1.5)-ab).max(2); m=np.exp(-(e/.12)**2)[...,None]*.8; s+=bw*m; w+=m
        return s/w
    if A is None or B is None: return A if B is None else B
    i,j=pr[-1],po[0]; u=(f-i)/(j-i); return intermedio.inter(A,B,u,gris,limpia=v=='cruz' and p=='a' and f<45)
def desc(a): return np.maximum(np.exp2(cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4))-1,0)/16
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); vig=(1-.38*((((xx/W-.5)**2*1.1+(yy/H-.5)**2)*2)**1.15))[...,None]
# lluvia por capas: (n, largo px, grosor, velocidad px/s, desenfoque, fuerza)
LL={'gancho':[(150,22,1,620,1.2,.5),(26,40,4,900,6,.55)],'corona':[(130,20,1,520,1.3,.45),(24,38,4,800,6,.5)],'subida':[(620,46,1,1500,.5,.34),(240,80,1,2100,1.0,.5),(24,170,4,3000,6,.45)],'cruz':[(560,40,1,1300,.5,.30),(220,76,1,1900,1.0,.45),(22,160,4,2800,6,.42)],'charco':[(260,60,1,1700,.8,.32)]}
VI={'subida':.20,'cruz':.14,'gancho':.06,'corona':.05,'charco':.05}
def lluvia(v,t,luz):
    o=np.zeros((H//2,W//2),np.float32); vi=VI.get(v,0)
    for q,(n,l,g,ve,bl,k) in enumerate(LL.get(v,[])):
        r=np.random.default_rng(100+q); x=r.random(n)*1.5-.25; y0=r.random(n); s=.75+.5*r.random(n); per=H+400; Y=(y0*per+ve*s*t)%per-200; X=x*W+vi*(Y-H/2); im=np.zeros((H//2,W//2),np.uint8); br=(70+185*r.random(n)).astype(int)
        for a,b,c,d in zip(X,Y,s,br): cv2.line(im,(int((a-vi*l*c)*8),int((b-l*c)*8)),(int(a*8),int(b*8)),int(d),g,cv2.LINE_AA,4)
        o+=cv2.GaussianBlur(im.astype(np.float32)/255,(0,0),bl)*k*(1+bl*.35)
    return cv2.resize(o,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*(np.array([1.,.86,.74],np.float32)*(.055+.55*min(luz,1.4)))
def polvo(v,t):
    if v not in('tumba','cena','caliz'): return 0
    r=np.random.default_rng(7); n=130 if v=='tumba' else 60; im=np.zeros((H//2,W//2),np.uint8); x,y,a,b,z=r.random((5,n)); X=(x+.03*np.sin(t*.5+a*6)+.012*t*(a-.5))%1*W/2; Y=(y+.02*np.cos(t*.4+b*6)-.010*t*b)%1*H/2
    for i in range(n): cv2.circle(im,(int(X[i]*8),int(Y[i]*8)),int((.5+2.2*z[i]**4)*8),int(40+150*b[i]*(.6+.4*math.sin(t*2+a[i]*9))),-1,cv2.LINE_AA,3)
    m=cv2.resize(cv2.GaussianBlur(im.astype(np.float32)/255,(0,0),1.1),(W,H)); return m
def radial(a,cx,cy,k,n=20):
    o=np.zeros_like(a); h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    for i in range(n): z=1-k*i/n; o+=cv2.remap(a,(cx+(X-cx)*z).astype(np.float32),(cy+(Y-cy)*z).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return o/n
def alba(L): # amanecer: oro junto al horizonte, rosa y azul arriba (antes de voltear, arriba = abajo)
    h=np.clip((yy/H-.24)/.62,0,1); h=(h*h*(3-2*h))[...,None]; oro=np.array([.42,1.0,1.75],np.float32)*2.7; ros=np.array([1.15,.92,1.45],np.float32)*1.9; azu=np.array([1.9,1.12,.95],np.float32)*1.35
    g=np.where(h<.45,oro+(ros-oro)*(h/.45),ros+(azu-ros)*((h-.45)/.55)); sx=np.exp(-((xx/W-.5)/.55)**2)[...,None]; ti=np.clip((.24-yy/H)/.12,0,1)[...,None]; tierra=np.array([.80,1.0,1.25],np.float32)*1.35
    return L*(g*(.72+.45*sx*(1-h))*(1-ti)+tierra*ti)
LMAX=.75
ABAJO=np.clip((yy/H-.76)/.06,0,1)[...,None]
def suave(L,k=1.15,t=1.5): # hombro que respeta el tono: el reflejo fuerte del charco se queda dorado, no amarillo verdoso
    m=L.max(2,keepdims=True); return L*(np.where(m>k,k+t*(1-np.exp(-(m-k)/t)),m)/np.maximum(m,1e-6))
def lineal(v,f):
    t=f/FPS; lu=luzr(v,t); lu=LMAX*(1-math.exp(-lu/LMAX)) if v in('cruz','subida') else lu # el fogonazo no llega a lavar la imagen
    if v=='charco':
        T0=.95; d=t-T0
        if d<=.06: L=desc(capa(v,f,'a'))*2.5
        elif d>=1.2: L=(alba(desc(capa(v,f,'b'))) if v=='charco' else desc(capa(v,f,'b')))
        else: # el amanecer se abre con la onda
            a=desc(capa(v,f,'a'))*2.5; b=(alba(desc(capa(v,f,'b'))) if v=='charco' else desc(capa(v,f,'b'))); cx,cy=.5*W,.42*H; R=np.hypot(xx-cx,(yy-cy)*1.7); r0=1900*max(0,d-.04)**1.25; m=1/(1+np.exp((R-r0)/70)); L=a*(1-m[...,None])+b*m[...,None]+(np.exp(-((R-r0)/60)**2)*.35*max(0,1-d))[...,None]*np.array([.35,.65,1.],np.float32)
        L=L[::-1].copy() # el reflejo se ve de pie: la cruz nunca aparece invertida y el «cielo» resulta ser agua
    else:
        L=desc(capa(v,f,'a')); L=suave(L) if v=='subida' else L*(1-ABAJO)+suave(L)*ABAJO if v=='cruz' and f>=112 else L
        if lu>0: L=L+(alba(desc(capa(v,f,'b'))) if v=='charco' else desc(capa(v,f,'b')))*lu*KR.get(v,1) if raw_existe(v,f) else L*(1+lu)
    L=L*EXP[v]*(1+.25*sm(t,1.6,3.2) if v=='corona' else 1-.16*min(1,lu) if v in('cruz','subida') else 1); sq=cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA); hi=np.clip(sq-.65,0,6); b=.30*cv2.GaussianBlur(hi,(0,0),4)+.22*cv2.GaussianBlur(hi,(0,0),14)+.16*cv2.GaussianBlur(hi,(0,0),44)
    if v=='cena': b=b*.35+b.mean(2,keepdims=True)*np.array([.52,.62,.72],np.float32)
    if v=='tumba': gl=np.clip(sq.min(2)*.6+sq.mean(2)*.4-.75,0,3)[...,None]*np.array([.30,.62,1.],np.float32)*(1-.86*sm(t,2.4,4.6)); ys,xs=np.mgrid[0:H//4,0:W//4]; w=gl.sum(2)+1e-5; cx,cy=(xs*w).sum()/w.sum(),(ys*w).sum()/w.sum(); b+=.42*cv2.GaussianBlur(radial(cv2.GaussianBlur(gl,(0,0),3),cx,cy,.60,40),(0,0),3)
    L=L*(.94)+cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)
    if v in LL and not(v=='charco' and t>1.6): L=L+lluvia(v,t,lu)*(1-sm(t,1.0,1.6) if v=='charco' else 1)
    p=polvo(v,t)
    if not np.isscalar(p): L=L+(p*(cv2.resize(cv2.GaussianBlur(sq,(0,0),12).mean(2),(W,H))*1.1+.004))[...,None]*np.array([.55,.8,1.],np.float32)
    return L
def raw_existe(v,f):
    S=pasos(v); n=[k for k in S if k==f] or [k for k in S if k<f][-1:]+[k for k in S if k>f][:1]; return any(os.path.exists(f'{J}{v}/{k:05d}_b.exr') for k in n)
SX,SY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def golpe(o,v,t): # temblor de cámara con el trueno
    k=0; 
    for a,q in RAYOS.get(v,[]):
        d=t-a-.05
        if 0<d<.8: k+=q*(1-d/.8)**2*(1.6 if (v,a)==('cruz',5.25) else .7)
    if k<.01: return o
    z=1-.012*k; return cv2.remap(o,(W/2+(SX-W/2)*z+7*k*math.sin(t*83)).astype(np.float32),(H/2+(SY-H/2)*z+8*k*math.cos(t*71)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
rng=np.random.default_rng(5)
def graba(L,v,t,tx=True):
    o=tono(L*vig); o=np.clip(o+.38*(o-cv2.GaussianBlur(o,(0,0),1.3)),0,1); g=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),.75)*1.7; l=o.mean(2); return np.clip(o+(g*(.010+.022*l*(1-l)))[...,None],0,1)
def escena(v,f): L=golpe(lineal(v,f),v,f/FPS); return L
def N(v): return INF.setdefault(v,json.load(open(f'{J}{v}/info.json')))['N']
def salida(o): return (np.clip(o,0,1)*255+.5).astype(np.uint8)
def plan():
    P=[]
    for i,v in enumerate(ORDEN):
        a=CR.get(ORDEN[i-1],0) if i else 0; b=CR.get(v,0) if i<len(ORDEN)-1 else 0
        for f in range(a,N(v)-b): P.append((v,f,None,0))
        for k in range(b): P.append((v,N(v)-b+k,(ORDEN[i+1],k),(k+1)/(b+1)))
    return P
FOG={b:CR[a] for a,b in zip(ORDEN,ORDEN[1:]) if a in('gancho','corona','subida')}
def cuadro(p):
    v,f,q,u=p; L=escena(v,f)
    if q:
        M=escena(*q)
        if v in('gancho','corona','subida'): # corte por relámpago
            L=(L*(1-u)+M*u)+np.array([1.,.86,.76],np.float32)*2.4*math.sin(math.pi*u)
        elif v=='cena': # dentro del vino
            L=radial(L,W/2,H/2,.30*u,40); L=L*(1-sm(u))+M*sm(u)+np.array([.006,.004,.16],np.float32)*math.sin(math.pi*u)
        elif v=='caliz': s=20*math.sin(math.pi*u); L=cv2.GaussianBlur(L*(1-sm(u))+M*sm(u),(0,0),max(.1,s))
        else: L=L*(1-sm(u))+M*sm(u)
    elif v in FOG and f<FOG[v]+10: k=math.exp(-(f-FOG[v]+1)/1.6); L=L*(1+5*k)+np.array([1.,.86,.76],np.float32)*.55*k # el relámpago del corte se apaga poco a poco sobre la escena nueva
    t=f/FPS
    if v=='tumba' and t>4.6: k=sm(t,4.75,5.33); L=L*(1+3.2*k)+k*k*np.array([.62,.86,1.],np.float32)*2.2
    o=graba(L,v,t); o=texto(o,v,t); 
    if q: o=texto(o,q[0],q[1]/FPS)
    return o
if __name__=='__main__':
    out=sys.argv[1]
    if len(sys.argv)>2:
        cv2.imwrite(out,np.hstack([cv2.resize(salida(cuadro((e.split(':')[0],int(e.split(':')[1]),None,0))),(540,960),interpolation=cv2.INTER_AREA) for e in sys.argv[2].split(',')])); sys.exit()
    P=plan(); a,b=(int(x) for x in os.environ.get('TRAMO',f'0,{len(P)}').split(',')); b=min(b,len(P))
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 15 -maxrate 28M -bufsize 44M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -an {out}',shell=True,stdin=subprocess.PIPE)
    for x in P[a:b]: p.stdin.write(salida(cuadro(x)).tobytes())
    p.stdin.close(); print('MONTAJE',len(P),p.wait())
