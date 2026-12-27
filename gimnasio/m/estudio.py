# estudio.py: animación por poses, cámara, letras y efectos de cómic
import sys,os; sys.path.insert(0,'/home/user/gimnasio/m'); sys.path.insert(0,'/home/user/gimnasio')
from escena0 import *
from escena0 import _V
import random
W=int(os.environ.get('ANCHO','1080')); H=W*16//9; Q=W/1080; FPS=30; SS=float(os.environ.get('SS','1.5' if W>=1000 else '1'))
TI='/home/user/gimnasio/tipos/'; TINTA='#120c0d'; CREMA='#f7ecd4'; ROJO='#cf2f2b'
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); mix=lambda a,b,t:a+(b-a)*t; sm=lambda x:(lambda v:v*v*(3-2*v))(cl(x)); sal=lambda x,p=3:1-(1-cl(x))**p; ent=lambda x,p=3:cl(x)**p
def reb(x,s=1.7): x=cl(x); return 1+(s+1)*(x-1)**3+s*(x-1)**2
def mue(x,f=2.6,d=5.): return 1-math.exp(-d*x)*math.cos(2*math.pi*f*x) if x>0 else 0.
EA=dict(ss=sm,lin=cl,sal=sal,ent=ent,reb=reb,mue=lambda x:mue(x*1.),sal5=lambda x:sal(x,5),ent4=lambda x:ent(x,4),hold=lambda x:float(x>=1),ant=lambda x:cl(x)**2*(2.7*cl(x)-1.7))
def ru(t,s=0): return (math.sin(t*1.7+s*3.1)+math.sin(t*2.9+s*5.7)*.6+math.sin(t*5.3+s*1.3)*.3)/1.9
tem=lambda t,a,s=0:v3(a*ru(t*19,s),a*ru(t*23,s+9),a*ru(t*21,s+4))
def dos(t,f=15): return math.floor(t*f+1e-6)/f # tiempo «a doses»
def pista(cla): # [(t,{valores},entrada)] → valor de cada cosa en t
    tr={}
    for k in cla:
        for n,v in k[1].items(): tr.setdefault(n,[]).append((k[0],v,k[2] if len(k)>2 else 'ss'))
    def lee(t):
        o={}
        for n,L in tr.items():
            a=None
            for i,(tk,v,e) in enumerate(L):
                if tk<=t: a=i
            if a is None: o[n]=L[0][1]; continue
            v0=L[a][1]
            if a==len(L)-1: o[n]=v0; continue
            t1,v1,e=L[a+1]
            if isinstance(v0,(str,type(None))) or isinstance(v1,(str,type(None))) or e=='hold': o[n]=v0; continue
            u=EA[e]((t-L[a][0])/max(1e-6,t1-L[a][0])); o[n]=tuple(np.asarray(v0,float)+(np.asarray(v1,float)-np.asarray(v0,float))*u) if np.ndim(v0) else v0+(v1-v0)*u
        return o
    return lee
CARA=('ojos','mira','cejas','boca','parp','barba','aire','largo'); FO=('gordo','mus','defi','cuello','alto','cabeza','rojo','mand','fem','cabezon','nin')
def separa(d): return {k:v for k,v in d.items() if k not in CARA and k not in FO},{k:v for k,v in d.items() if k in CARA},{k:v for k,v in d.items() if k in FO}
def actor(E,d,ropa,cinta=None,parpadeo=None,t=0.,**k): # d: todo junto (pose, cara y forma)
    p,c,f=separa(d)
    if parpadeo is not None and any(0<=t-x<.12 for x in parpadeo): c['parp']=.97
    return persona(E,pose=p,forma=f,cara=c,ropa=ropa,cinta=cinta,**k)
# los cuatro cuerpos del protagonista
F1=dict(gordo=1.,mus=.12,defi=0.); F2=dict(gordo=.18,mus=.45,defi=.12); F3=dict(gordo=.34,mus=1.25,defi=.34); F4=dict(gordo=0.,mus=1.2,defi=1.)
R1=dict(sup='camiseta',csup='#8d9198',manga=.52,inf='#3a4152',zap='#6f747c'); R3=dict(sup='tirantes',csup='#c4302b',inf='#1b1d24'); R4=dict(sup='stringer',csup='#23252c',inf='#1b1d24')
def mezF(a,b,u): return {k:mix(a.get(k,FORMA.get(k,0)),b.get(k,FORMA.get(k,0)),u) for k in set(a)|set(b)}
# ciclos
def anda(f,A=.27,alto=.10,y=.965,br=26,codo=28,bote=.018,ancho=.10,abre=9): # f en vueltas; un ciclo = dos pasos
    d={}
    for s,L,o in((1,'I',0.),(-1,'D',.5)):
        p=(f+o)%1
        if p<.5: u=p/.5; z=A-2*A*u; h=0; gx=mix(-20,0,cl(u/.22)) if u<.22 else mix(0,28,cl((u-.62)/.38))
        else: u=(p-.5)/.5; z=-A+2*A*sm(u); h=alto*math.sin(math.pi*u); gx=mix(28,-20,sm(u))
        ty=.075+h+(.045*cl(gx/28) if p<.5 else .045*(1-u)*(1-u)); d['pie'+L]=v3(s*ancho,ty,z); d['pi'+L]=(s*8.,gx); w=math.cos(2*math.pi*(f+o)); d['br'+L]=(abre,-br*w+4,-6,codo+12*max(0,-w)); d['hom'+L]=(0.,-.35*w)
    d['raiz']=v3(.012*math.sin(2*math.pi*f),y-bote*math.cos(4*math.pi*f-.5),0); d['torsion']=-7*math.cos(2*math.pi*f); d['gira']=5*math.cos(2*math.pi*f); d['lado']=2.4*math.sin(2*math.pi*f); return d
def corre(f,A=.40,alto=.30,y=.93,bote=.050,inc=11,codo=92,br=48):
    d={}
    for s,L,o in((1,'I',0.),(-1,'D',.5)):
        p=(f+o)%1
        if p<.36: u=p/.36; z=A*.62-A*1.45*u; h=0; gx=mix(-12,40,sm((u-.35)/.65))
        else: u=(p-.36)/.64; z=mix(-A*.83,A*.62,sm(u)); h=alto*math.sin(math.pi*u**.75)*(1-.25*u)+.02; gx=mix(46,-14,sm(u))
        d['pie'+L]=v3(s*.075,.085+h+.05*cl(gx/40)*(p<.36),z); d['pi'+L]=(s*4.,gx); w=math.cos(2*math.pi*(f+o)-.35); d['br'+L]=(13,-br*w+12,-14,codo+10*w); d['hom'+L]=(.1,-.45*w)
    d['raiz']=v3(0,y+bote*math.cos(4*math.pi*f-1.9),0); d['incl']=inc; d['espalda']=4; d['torsion']=-13*math.cos(2*math.pi*f-.35); d['gira']=8*math.cos(2*math.pi*f-.35); return d
# estelas de tinta en 3D: el rastro de un puño o de un brazo rápido
def estela(E,p0,p1,rad,mats_,n=16,sem=0,largo=(.45,1.),gr=(.004,.013),capa=1,ini=0.):
    R=random.Random(sem); p0,p1=np.asarray(p0,float),np.asarray(p1,float); d=p0-p1; L=np.linalg.norm(d)
    if L<1e-3: return
    a,_=eje(p1,p0); x,z=a[:3,0],a[:3,2]; M=E.nm
    for i in range(n):
        an=R.uniform(0,2*math.pi); r=rad*math.sqrt(R.random()); o=x*math.cos(an)*r+z*math.sin(an)*r; l=R.uniform(*largo); q=R.uniform(*gr); j=ini+R.uniform(0,.12); E.cono(E.grupo(),M[R.choice(mats_)] if isinstance(mats_[0],str) else R.choice(mats_),0,p1+o+d*j,p1+o*R.uniform(.6,1.15)+d*l,q,q*.12,0,capa=capa)
# ---------- 2D (skia): todo en coordenadas 1080x1920
_ft={}
def fuente(n,t):
    if n not in _ft: _ft[n]=skia.Typeface.MakeFromFile(TI+n+'.ttf')
    f=skia.Font(_ft[n],t); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); return f
_col=lambda s,a=255:skia.Color(*hexa(s)[::-1],int(a)); pin=lambda s,a=255,w=0:skia.Paint(Color=_col(s,a),AntiAlias=True,Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap)
class Papel: # capa 2D transparente
    def __init__(s): s.a=np.zeros((H,W,4),np.uint8); s.sf=skia.Surface(s.a,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType); s.c=s.sf.getCanvas(); s.c.scale(Q,Q)
    def sobre(s,f,op=1.): al=s.a[...,3:].astype(np.float32)/255; b=s.a[...,:3].astype(np.float32); return np.clip(f.astype(np.float32)*(1-al*op)+b*op,0,255).astype(np.uint8)
def letras(c,s,x,y,tam=120,f='knewave',col=CREMA,borde=TINTA,gr=.17,rot=0.,esc=1.,op=1.,sombra=(.05,.06),inter=.98,csom=None): # texto centrado con filo de tinta
    if esc<=.01 or op<=0: return
    L=s.split('\n'); fo=fuente(f,tam); c.save(); c.translate(x,y); c.rotate(rot); c.scale(*(esc if isinstance(esc,(tuple,list)) else (esc,esc))); m=fo.getMetrics(); al=tam*inter; y0=-al*(len(L)-1)/2-(m.fAscent+m.fDescent)/2
    B=[skia.TextBlob.MakeFromString(q,fo) for q in L]; X=[-fo.measureText(q)/2 for q in L]; a=255*op
    if sombra:
        for i,b in enumerate(B): c.drawTextBlob(b,X[i]+tam*sombra[0],y0+al*i+tam*sombra[1],pin(csom or borde,a,tam*gr)); c.drawTextBlob(b,X[i]+tam*sombra[0],y0+al*i+tam*sombra[1],pin(csom or borde,a))
    for i,b in enumerate(B): c.drawTextBlob(b,X[i],y0+al*i,pin(borde,a,tam*gr))
    for i,b in enumerate(B): c.drawTextBlob(b,X[i],y0+al*i,pin(col,a))
    c.restore()
def _globo(w,h,n,cola,sem=0,pinchos=0): # contorno a mano del bocadillo; cola: vector hasta la punta
    R=random.Random(sem*31+n%3); P=[]; N=44; ac=math.atan2(cola[1]/h,cola[0]/w) if cola else None
    for i in range(N):
        a=2*math.pi*i/N; ca,sa=math.cos(a),math.sin(a); e=.62 if not pinchos else 1.; r=1+R.uniform(-.012,.012)
        if pinchos: r*=1.0+(.20 if i%2 else -.02)+R.uniform(-.04,.04)
        P.append((w*math.copysign(abs(ca)**e,ca)*r,h*math.copysign(abs(sa)**e,sa)*r))
    p=skia.Path()
    if pinchos: p.addPoly([skia.Point(*z) for z in P],True)
    else:
        M=[((P[i][0]+P[(i+1)%N][0])/2,(P[i][1]+P[(i+1)%N][1])/2) for i in range(N)]; p.moveTo(*M[-1]); [p.quadTo(*P[i],*M[i]) for i in range(N)]; p.close()
    if cola:
        bx,by=w*math.cos(ac)*.80,h*math.sin(ac)*.80; nx,ny=-math.sin(math.atan2(cola[1],cola[0])),math.cos(math.atan2(cola[1],cola[0])); g=min(w,h)*.26; q=skia.Path(); q.moveTo(bx+nx*g,by+ny*g); q.quadTo((bx+cola[0])/2+nx*g*.2+g*.3,(by+cola[1])/2+ny*g*.2,*cola); q.quadTo((bx+cola[0])/2-nx*g*.5,(by+cola[1])/2-ny*g*.5,bx-nx*g,by-ny*g); q.close(); p=skia.Op(p,q,skia.PathOp.kUnion_PathOp) or p
    return p
def bocata(c,s,x,y,tam=64,cola=(0,150),esc=1.,rot=0.,n=0,f='londrina',col=CREMA,tin='#1a1112',pinchos=0,sem=0,gr=9.,op=1.,mx=1.18):
    if esc<=.01: return
    L=s.split('\n'); fo=fuente(f,tam); w=max(fo.measureText(q) for q in L)/2*mx+tam*.55; h=tam*1.02*len(L)/2+tam*.55
    if pinchos: w*=1.12; h*=1.25
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(esc,esc); p=_globo(w,h,n,cola,sem,pinchos); c.save(); c.translate(9,11); c.drawPath(p,pin(TINTA,110*op)); c.restore(); c.drawPath(p,pin(col,255*op)); c.drawPath(p,pin(TINTA,255*op,gr)); m=fo.getMetrics(); al=tam*1.02; y0=-al*(len(L)-1)/2-(m.fAscent+m.fDescent)/2
    for i,q in enumerate(L): c.drawString(q,-fo.measureText(q)/2,y0+al*i,fo,pin(tin,255*op))
    c.restore()
def onom(c,s,x,y,tam=170,cols=('#f2b632','#e8542c'),rot=-8.,esc=1.,n=0,f='bangers',arco=.0,sep=1.02,op=1.,gr=.16): # onomatopeya: letra a letra
    if esc<=.01: return
    fo=fuente(f,tam); R=random.Random(n%3+len(s)); An=[fo.measureText(q)*sep for q in s]; X=-sum(An)/2; c.save(); c.translate(x,y); c.rotate(rot); c.scale(esc,esc); D=[]
    for i,q in enumerate(s):
        u=(i+.5)/len(s)-.5; D.append((X+An[i]/2,arco*tam*(u*u*4)+R.uniform(-3,3),u*arco*-28+R.uniform(-3.4,3.4)+(4 if i%2 else -4),1+.12*(i%2)+.1*(1-abs(u)*2),q)); X+=An[i]
    for k in range(3):
        for i,(dx,dy,r,e,q) in enumerate(D):
            c.save(); c.translate(dx,dy); c.rotate(r); c.scale(e,e); b=skia.TextBlob.MakeFromString(q,fo); w=fo.measureText(q)
            if k==0: c.drawTextBlob(b,-w/2+tam*.055,tam*.36+tam*.07,pin(TINTA,255*op,tam*gr))
            elif k==1: c.drawTextBlob(b,-w/2,tam*.36,pin(TINTA,255*op,tam*gr))
            else:
                p=pin(cols[0],255*op); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-tam*.36),skia.Point(0,tam*.36)],[_col(cols[0],255*op),_col(cols[1],255*op)])); c.drawTextBlob(b,-w/2,tam*.36,p)
            c.restore()
    c.restore()
def destello(c,x,y,r,op=1.,rot=0.,col='#fff3cf'): # brillo de cuatro puntas
    if r<=1: return
    c.save(); c.translate(x,y); c.rotate(rot); p=skia.Path(); p.moveTo(0,-r)
    for i in range(1,5): a=-math.pi/2+i*math.pi/2; b=a-math.pi/4; p.quadTo(math.cos(b)*r*.13,math.sin(b)*r*.13,math.cos(a)*r,math.sin(a)*r)
    p.close(); g=pin(col,90*op); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,r*.16)); c.drawPath(p,g); c.drawPath(p,pin(col,255*op)); c.restore()
def gota(c,x,y,r,ang=0.,op=1.,col='#bfe6f2'): # gota de sudor dibujada
    c.save(); c.translate(x,y); c.rotate(ang); p=skia.Path(); p.moveTo(0,-r*1.75); p.cubicTo(r*.35,-r*.8,r,-r*.35,r,r*.25); p.cubicTo(r,r*.85,r*.5,r*1.1,0,r*1.1); p.cubicTo(-r*.5,r*1.1,-r,r*.85,-r,r*.25); p.cubicTo(-r,-r*.35,-r*.35,-r*.8,0,-r*1.75); c.drawPath(p,pin(col,235*op)); c.drawPath(p,pin(TINTA,255*op,max(2.5,r*.22))); c.drawOval(skia.Rect.MakeXYWH(-r*.5,-r*.1,r*.36,r*.6),pin('#ffffff',220*op)); c.restore()
def chispas(c,x,y,r0,r1,n=12,sem=0,col=CREMA,w=9,u=0.,a0=0.,a1=360.): # trazos que salen de un golpe
    R=random.Random(sem)
    for i in range(n): a=math.radians(a0+(a1-a0)*(i+R.uniform(.1,.9))/n); l=R.uniform(.55,1.); s0=r0+(r1-r0)*u*.8; s1=r0+(r1-r0)*min(1,u+.45)*l; g=w*R.uniform(.5,1.2)*(1-u*.6); d=(math.cos(a),math.sin(a)); p=skia.Path(); p.addPoly([skia.Point(x+d[0]*s0-d[1]*g/2,y+d[1]*s0+d[0]*g/2),skia.Point(x+d[0]*s0+d[1]*g/2,y+d[1]*s0-d[0]*g/2),skia.Point(x+d[0]*max(s0,s1),y+d[1]*max(s0,s1))],True); c.drawPath(p,pin(TINTA,255,5)); c.drawPath(p,pin(col))
def estrella(c,x,y,r,n=0,col='#ffd35a',col2=CREMA,puntas=11,rot=0.): # fogonazo de cómic
    R=random.Random(77+n%3)
    for k,(e,co) in enumerate(((1.,TINTA),(.93,col),(.60,col2))):
        p=[]; 
        for i in range(puntas*2): a=math.pi*i/puntas+math.radians(rot); q=r*e*((1.+R.uniform(-.14,.16)) if i%2==0 else .56); p.append(skia.Point(x+math.cos(a)*q,y+math.sin(a)*q))
        h=skia.Path(); h.addPoly(p,True); c.drawPath(h,pin(co))
def rayos(f,n,cx=540,cy=960,r0=520,cant=90,col=TINTA,op=1.,gr=1.,sem=0): # líneas de velocidad hacia un punto
    R=random.Random(n*7919+sem); m=np.zeros((H,W),np.uint8); D=1500
    for _ in range(cant):
        a=R.uniform(0,2*math.pi); r=r0*R.uniform(.82,1.5); g=R.uniform(.0035,.017)*gr; p=[(cx+math.cos(a)*r,cy+math.sin(a)*r)]+[(cx+math.cos(a+s*g)*D*1.25,cy+math.sin(a+s*g)*D*1.25) for s in(-1,1)]; cv2.fillPoly(m,[np.int32(np.array(p)*Q*16)],255,cv2.LINE_AA,4)
    al=(m.astype(np.float32)*(op/255))[...,None]; return (f*(1-al)+np.float32(hexa(col))*al).astype(np.uint8)
def rayas(f,n,ang=0.,cant=60,col=TINTA,op=.9,sem=0,largo=(500,1500),gr=(2,11),zona=(0,0,1080,1920)): # líneas paralelas de barrido
    R=random.Random(n*6007+sem); m=np.zeros((H,W),np.uint8); c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    for _ in range(cant):
        x,y=R.uniform(zona[0]-200,zona[2]+200),R.uniform(zona[1],zona[3]); L=R.uniform(*largo); g=R.uniform(*gr); p=[(x-c*L/2,y-s*L/2),(x-s*g/2,y+c*g/2),(x+c*L/2,y+s*L/2),(x+s*g/2,y-c*g/2)]; cv2.fillPoly(m,[np.int32(np.array(p)*Q*16)],255,cv2.LINE_AA,4)
    al=(m.astype(np.float32)*(op/255))[...,None]; return (f*(1-al)+np.float32(hexa(col))*al).astype(np.uint8)
def impacto(f,osc='#141026',cla='#f4e2b0',um=.42): # cuadro de impacto a dos tintas
    g=cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(0,0),1.1*Q+.2).astype(np.float32); d=g-cv2.GaussianBlur(g,(0,0),16*Q)*.55; m=1/(1+np.exp(-(d-112*um)/5.))[...,None]; return (np.float32(hexa(osc))*(1-m)+np.float32(hexa(cla))*m).astype(np.uint8)
def onda(f,cx,cy,t,am=26,la=95,v=760,ro=420):
    cx,cy,t=float(cx),float(cy),float(t)
    y,x=np.mgrid[0:f.shape[0],0:f.shape[1]].astype(np.float32); dx,dy=x-cx*Q,y-cy*Q; r=np.sqrt(dx*dx+dy*dy)/Q+1e-3; fr=v*t; e=np.exp(-((r-fr*.55)/ro)**2)*math.exp(-t*1.5)*(1-np.exp(-r/50)); d=am*Q*np.sin((r-fr)/la*2*np.pi)*e; o=cv2.remap(f,x+dx/(r*Q)*d,y+dy/(r*Q)*d,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101); b=np.clip(np.cos((r-fr)/la*2*np.pi)*e*46,-30,60)[...,None]; return np.clip(o+b*np.float32([1.05,1.,.86]),0,255).astype(np.uint8)
def sacude(f,dx,dy,rot=0.,z=1.): # temblor de la imagen entera
    c,s=math.cos(math.radians(rot))*z,math.sin(math.radians(rot))*z; return cv2.warpAffine(f,np.float32([[c,-s,W/2-c*W/2+s*H/2+dx*Q],[s,c,H/2-s*W/2-c*H/2+dy*Q]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
def latigo(f,px,ang=0.): # desenfoque de barrido
    k=max(3,int(abs(px)*Q)|1); ker=np.zeros((k,k),np.float32); cv2.line(ker,(int(k/2-math.cos(math.radians(ang))*k/2),int(k/2-math.sin(math.radians(ang))*k/2)),(int(k/2+math.cos(math.radians(ang))*k/2),int(k/2+math.sin(math.radians(ang))*k/2)),1.,1); return cv2.filter2D(f,-1,ker/ker.sum(),borderType=cv2.BORDER_REFLECT_101)
def telon(n,cx=.5,cy=.5,z=1.,des=3.,osc=1.,tinte=None,rot=0.): # fondo pintado
    a=encuadra(fondo(n,des),cx,cy,z,W,H,rot)
    if osc!=1 or tinte: a=np.clip(a.astype(np.float32)*osc*(np.float32(tinte) if tinte else 1),0,255).astype(np.uint8)
    return a
def telonh(n,c,hy,z=1.14,des=3.,osc=1.,tinte=None,cx=.5): # fondo pintado con su horizonte (hy, fracción de alto) puesto en el horizonte de la cámara
    d=c['R'][2]; Yh=proy(c,c['o']+np.array([d[0],0.,d[2]]))[1]; a=fondo(n,des); ah,aw=a.shape[:2]; e0=max(W/aw,H/ah); e=max(e0*z,Yh/(hy*ah),(H-Yh)/((1-hy)*ah)); m=W/(2*e*aw); a=encuadra(a,min(max(cx,m),1-m),hy-(Yh-H/2)/(e*ah),e/e0,W,H)
    if osc!=1 or tinte: a=np.clip(a.astype(np.float32)*osc*(np.float32(tinte) if tinte else 1),0,255).astype(np.uint8)
    return a
def telony(n,hy,Yh,z=1.14,des=3.,osc=1.,tinte=None,cx=.5): # como telonh, con la altura del horizonte en pantalla dada a mano (en 1920)
    Yh=Yh*Q; a=fondo(n,des); ah,aw=a.shape[:2]; e0=max(W/aw,H/ah); e=max(e0*z,Yh/(hy*ah),(H-Yh)/((1-hy)*ah) if 0 else 0); m=W/(2*e*aw); a=encuadra(a,min(max(cx,m),1-m),hy-(Yh-H/2)/(e*ah),e/e0,W,H)
    if osc!=1 or tinte: a=np.clip(a.astype(np.float32)*osc*(np.float32(tinte) if tinte else 1),0,255).astype(np.uint8)
    return a
def sompol(f,P,op=.6,bl=16): # sombra de contacto: polígono difuminado (en 1080x1920)
    m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.int32([(x*Q*8,y*Q*8) for x,y in P])],1.,cv2.LINE_AA,3); m=cv2.GaussianBlur(m,(0,0),bl*Q)[...,None]*op; return np.clip(f.astype(np.float32)*(1-m)+np.float32([26,18,16])*m,0,255).astype(np.uint8)
_dg={}
def degr(a,b,c_=None,pos=.5): # fondo liso con luz suave
    k=(a,b,c_,pos)
    if k not in _dg:
        y,x=np.mgrid[0:H,0:W].astype(np.float32); y/=H; x/=W; g=np.exp(-(((x-.5)/.62)**2+((y-pos)/.42)**2))[...,None]; v=np.float32(hexa(b))*(1-g)+np.float32(hexa(a))*g; R=np.random.default_rng(4); q=cv2.resize(cv2.GaussianBlur(R.normal(0,1,(H//6,W//6)).astype(np.float32),(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC); v=v*(1+.055*(q/q.std())[...,None]); _dg[k]=np.clip(v,0,255).astype(np.uint8)
    return _dg[k]
def pinta(E,cam,fondo_,n=0,luz=(.45,.8,.55),contra=(-.85,.3,-.5),**k): k.setdefault('ss',SS); return dibuja(E,cam,luz=luz,contra=contra,fondo=fondo_,n=n,linea=Q**.85,**k)
def contraluz(E,cam,f,n=0,luz=(-.3,.7,.55),contra=(.2,.5,-.85),sol=(.05,.40,-1.),gan=(1,1,1),op=.62,**k): # luz de frente para la figura y sombra echada por un sol que está detrás
    g=dibuja(E,cam,luz=sol,contra=contra,fondo=f,n=n,ss=1.,sombra_op=op,solosom=1,**{a:b for a,b in k.items() if a in('centro','radio')}); PL,E.PL=E.PL,[]; k.setdefault('ss',SS); im=dibuja(E,cam,luz=luz,contra=contra,fondo=None,n=n,linea=Q**.85,**k); E.PL=PL
    return np.clip(g*(1-im[...,3:])+im[...,:3]*np.float32(gan),0,255).astype(np.uint8)
def camx(ojo,mira,fov=40,giro=0.,dx=0.,dy=0.,**k): return camara(ojo,mira,fov,W,H,giro,dx*Q,dy*Q,**k)
def pantalla(cam,p): x,y,z=proy(cam,p); return x/Q,y/Q,z
_V2={}
def final(f,n,resp=.10,vi=1.,gr=3.0,tono=None): # papel, grano, resplandor y viñeta
    if W==1080: return acaba(f,n,gr,vi,resp,tono)
    if 'v' not in _V2: _V2['v']=cv2.resize(_V,(W,H))[...,None]
    f=f.astype(np.float32)*(np.float32(tono) if tono is not None else 1); return np.clip(f*(1-(1-_V2['v'])*vi),0,255).astype(np.uint8)
def hoja(P,fn,ts,nombre,cols=6): # hoja de contactos para revisar
    F=[fn(t,int(round(t*FPS))) for t in ts]; F=[cv2.copyMakeBorder(x,2,2,2,2,cv2.BORDER_CONSTANT) for x in F]
    while len(F)%cols: F.append(np.zeros_like(F[0]))
    cv2.imwrite(nombre,np.vstack([np.hstack(F[i:i+cols]) for i in range(0,len(F),cols)]))

def suda(c,cam,cab,t,sem=0,cad=.11,vida=.5,tam=17,desde=0.): # gotas que saltan de la cabeza
    k=int(max(0,(t-desde))/cad)
    for j in range(max(0,k-int(vida/cad)-1),k+1):
        tb=desde+j*cad; u=t-tb
        if not 0<=u<vida or tb<desde: continue
        R=random.Random(sem*97+j); s=1 if j%2 else -1; p0=(cab@np.r_[s*R.uniform(.07,.11),R.uniform(.10,.24),.05,1])[:3]; v=v3(s*R.uniform(.35,.9),R.uniform(.5,1.2),R.uniform(-.1,.3)); q=p0+v*u+v3(0,-2.6*u*u,0); vy=v+v3(0,-5.2*u,0); x,y,_=pantalla(cam,q); x2,y2,_=pantalla(cam,q+vy*.02); gota(c,x,y,tam*(1-.35*u/vida),math.degrees(math.atan2(y2-y,x2-x))-90,1.-max(0,u/vida-.75)*4)
def golpetazo(f,k): return impacto(f) if k%2==0 else impacto(f,'#f4e2b0','#141026')

def en_punos(w,m=.12): # centro y giro de la barra que pasa por dentro de los dos puños
    z=1.12+.10*m; P=[(w['mano'+l]@np.r_[0,.054*z,.026*z,1])[:3] for l in 'DI']; d=P[1]-P[0]; d=d if d[0]>0 else -d
    return tuple((P[0]+P[1])/2),RY(-math.degrees(math.atan2(d[2],math.hypot(d[0],d[1]))))@RZ(math.degrees(math.atan2(d[1],d[0])))
