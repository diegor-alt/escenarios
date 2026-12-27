# texturas de la cena nueva: la noche de Pascua tras la ventana (luna llena sobre Jerusalén) y los muros de sillería
import numpy as np,cv2,os,math
A=os.path.dirname(os.path.abspath(__file__))+'/tex/'; rg=np.random.default_rng(12)
def fb(w,h,cx,cy,o=6,g=.55,sem=0): # ruido fractal suave (rejillas interpoladas): cx,cy = celdas de la primera octava
    r=np.random.default_rng(sem); a=np.zeros((h,w),np.float32); k=1.; t=0
    for i in range(o):
        nx,ny=max(2,int(cx*2**i))+3,max(2,int(cy*2**i))+3; n=r.random((ny,nx)).astype(np.float32); X=np.linspace(1,nx-2,w,dtype=np.float32); Y=np.linspace(1,ny-2,h,dtype=np.float32); a+=k*cv2.remap(n,np.repeat(X[None],h,0),np.repeat(Y[:,None],w,1),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); t+=k; k*=g
    return a/t
def ss(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
X0,X1,Z0_,Z1=-3.2,3.2,.2,6.6; PM=520 # metros del plano y píxeles por metro
def noche():
    W,H=int((X1-X0)*PM),int((Z1-Z0_)*PM); xs=np.linspace(X0,X1,W,dtype=np.float32); zs=np.linspace(Z1,Z0_,H,dtype=np.float32); X,Z=np.meshgrid(xs,zs); mx,mz,mr=-.14,1.16,.74
    # cielo
    h=np.clip((Z-.8)/4.7,0,1)[...,None]; c0=np.array([.115,.085,.085],np.float32); c1=np.array([.030,.046,.105],np.float32); c2=np.array([.0055,.011,.036],np.float32); a=ss(h,0,.30); b=ss(h,.22,1.); S=((c0*(1-a)+c1*a)*(1-b)+c2*b)*.62
    # estrellas
    st=np.zeros((H,W),np.float32); n=900; px=rg.integers(4,W-4,n); py=rg.integers(4,int(H*.82),n); m=.12+1.5*rg.random(n)**7; r=.9+1.1*rg.random(n)**5
    for q in range(n): cv2.circle(st,(int(px[q]*16),int(py[q]*16)),int(r[q]*16),float(m[q]),-1,cv2.LINE_AA,4)
    st=cv2.GaussianBlur(st,(0,0),.9); D=np.hypot(X-mx,Z-mz); S=S+(st*np.clip((D-mr*1.6)/2.2,0,1)*ss(Z,1.2,2.8))[...,None]*np.array([.85,.92,1.],np.float32)
    # luna: mapa de la NASA proyectado en la cara visible, girada como cuando sale por Jerusalén
    T=cv2.imread(os.environ.get('LUNA',A+'luna.jpg')).astype(np.float32).mean(2)/255; T=cv2.GaussianBlur(T,(0,0),.8); th=math.radians(38); u=(X-mx)/mr; v=(Z-mz)/mr; U=u*math.cos(th)+v*math.sin(th); V=-u*math.sin(th)+v*math.cos(th); q=np.sqrt(np.clip(1-U*U-V*V,0,1)); lon=np.arctan2(U,q); la=np.arcsin(np.clip(V,-1,1)); t=cv2.remap(T,((lon/(2*np.pi)+.5)*1024).astype(np.float32),((.5-la/np.pi)*512).astype(np.float32),cv2.INTER_CUBIC)
    big=cv2.GaussianBlur(t,(0,0),9); t=np.clip(.74+2.5*(big-.55)+.85*(t-big),.16,1.25); e=1/(1+np.exp((D-mr)/(.0045))); ba=np.array([1.,.52,.19],np.float32); al=np.array([1.,.75,.42],np.float32); k=ss(Z,mz-mr,mz+mr*.5)[...,None]; LU=(ba*(1-k)+al*k)*(t*(.86+.14*q))[...,None]*(1.06+.44*k)
    # nubes finas iluminadas por detrás
    n1=fb(W,H,3.2,8.5,7,.56,3); n2=fb(W,H,2.0,5.,6,.55,8); cl=ss(n1,.50,.74)*.85; cl2=ss(n2,.52,.78); gl=np.exp(-(D/1.05)**2)*.55+np.exp(-(D/2.6)**2)*.20; borde=np.clip(cl*(1-cl)*4,0,1); banda=ss(Z,.8,1.3)*(1-.6*ss(Z,3.1,5.2)); cl=cl*banda; cl2=cl2*banda
    G=np.exp(-(np.maximum(D-mr,0)/.30)**1.)*.22+np.exp(-(np.maximum(D-mr,0)/.95)**1.2)*.105
    I=S*(1-.55*cl[...,None])+G[...,None]*np.array([1.,.80,.56],np.float32); I+=(cl*(gl*.50+.006)+borde*gl*.40*banda)[...,None]*np.array([1.,.84,.64],np.float32)+(cl2*gl*.10)[...,None]*np.array([.75,.85,1.],np.float32)
    lu=e[...,None]; tr=(1-.62*cl*(.55+.45*ss(Z,mz-mr,mz)))[...,None]; I=I*(1-lu)+(LU*tr+borde[...,None]*.10*np.array([1.,.86,.66],np.float32))*lu
    # colinas y ciudad en tres planos
    def capa(alt,col,vent=None,velo=0.):
        nonlocal I
        m=1/(1+np.exp((Z-alt[None])/.0022)); m=m[...,None]; c=np.array(col,np.float32)*(1+velo*np.exp(-((X-mx)/1.1)**2)[...,None]*np.array([1.4,1.1,.8],np.float32)); prox=np.exp(-np.clip(alt[None]-Z,0,9)/.055)[...,None]*np.exp(-((X-mx)/1.3)**2)[...,None]*np.array([.075,.055,.035],np.float32); I=I*(1-m)+(c+prox*velo)*m
        if vent is not None: I+=vent[...,None]*m*np.array([1.,.52,.18],np.float32)
    f1=lambda k,s:fb(W,2,k,1,6,.5,s)[0]
    capa(.90+.30*(f1(2.2,21)-.5)+.010*f1(260,22)+.012*(f1(900,23)>.60),(.050,.048,.070),velo=1.)
    PAL=[]
    def casas(base,amp,an,sem,col,velo,temp=False,pv=.5,arb=0):
        r=np.random.default_rng(sem); lin=base+amp*(f1(1.6,sem+1)-.5); al=lin.copy(); x=X0; ve=np.zeros((H,W),np.float32)
        while x<X1:
            w=an*(.5+1.1*r.random()); hh=an*(.25+.85*r.random()**1.6); i0,i1=int((x-X0)*PM),int(min(W,(x+w-X0)*PM))
            if i1>i0:
                b=lin[i0:i1].mean(); top=b+hh; al[i0:i1]=np.maximum(al[i0:i1],top); p=int(.012*an/.16*PM)+1; al[i0:i0+p]=np.maximum(al[i0:i0+p],top+.05*an); al[max(i0,i1-p):i1]=np.maximum(al[max(i0,i1-p):i1],top+.05*an)
                if r.random()<.22: q0=i0+int((i1-i0)*.3); q1=q0+int((i1-i0)*.4); th_=np.linspace(-1,1,max(2,q1-q0)); al[q0:q1]=np.maximum(al[q0:q1],top+np.sqrt(np.clip(1-th_**2,0,1))*w*.18)
                if r.random()<pv:
                    for _ in range(1+int(r.random()*2)):
                        vx=x+w*(.2+.6*r.random()); vz=b+hh*(.2+.55*r.random()); vw,vh=an*.045,an*.075; cv2.rectangle(ve,(int((vx-vw-X0)*PM),int((Z1-vz-vh)*PM)),(int((vx+vw-X0)*PM),int((Z1-vz+vh)*PM)),float(.35+1.0*r.random()),-1)
            x+=w*(.75+.3*r.random())
        if temp: # torres de la muralla
            for cx,w,hh in((1.30,.13,.20),(-1.62,.15,.17),(.74,.09,.13)):
                i0,i1=int((cx-w/2-X0)*PM),int((cx+w/2-X0)*PM); al[i0:i1]=np.maximum(al[i0:i1],base+hh); q=np.arange(i0,i1); al[i0:i1]+=.012*(((q-i0)*PM**0*7//(i1-i0))%2==0)
        for _ in range(arb): # cipreses y palmeras
            cx=X0+(X1-X0)*r.random(); b=lin[int(np.clip((cx-X0)*PM,0,W-1))]; hh=an*(1.1+.9*r.random())
            if r.random()<.6: wd=hh*.13; q=np.arange(max(0,int((cx-wd-X0)*PM)),min(W-1,int((cx+wd-X0)*PM))); u=(q/PM+X0-cx)/wd; al[q]=np.maximum(al[q],b+hh*np.clip(1-np.abs(u)**1.5,0,1)*(.93+.07*np.sin(q*1.7+cx*9)))
            else: PAL.append((cx,b,hh,col))
        capa(al,col,cv2.GaussianBlur(ve,(0,0),1.2)*1.1+cv2.GaussianBlur(ve,(0,0),9)*.55,velo)
    casas(.715,.09,.085,31,(.026,.026,.041),.8,True,.35,9); casas(.53,.09,.15,41,(.012,.013,.022),.45,False,.45,7); casas(.22,.10,.28,51,(.0045,.005,.0095),.2,False,.4,3)
    pm_=np.zeros((H,W),np.float32); rp=np.random.default_rng(77) # palmeras: tronco y penacho
    for cx,b,hh,col in PAL:
        pt=lambda x,z:(int((x-X0)*PM*8),int((Z1-z)*PM*8)); top=b+hh*1.15; cv2.line(pm_,pt(cx,b-.05),pt(cx+hh*.05,top),1.,max(1,int(hh*.035*PM)),cv2.LINE_AA,3)
        for a in np.linspace(-.35,np.pi+.35,11):
            L_=hh*(.30+.08*rp.random()); P=[(cx+hh*.05+L_*q*math.cos(a),top+L_*q*math.sin(a)*.8-L_*.75*q*q) for q in np.linspace(0,1,9)]
            for (x0,z0_),(x1,z1_) in zip(P,P[1:]): cv2.line(pm_,pt(x0,z0_),pt(x1,z1_),1.,max(1,int(hh*.022*PM)),cv2.LINE_AA,3)
    pm_=cv2.GaussianBlur(pm_,(0,0),.8)[...,None]; I=I*(1-pm_)+np.array([.010,.011,.019],np.float32)*pm_
    ne=np.exp(-((Z-.80)/.12)**2)*(.35+.65*fb(W,H,3,14,5,.5,61))*(.035+.07*np.exp(-((X-mx)/1.2)**2)); I=I+ne[...,None]*np.array([.95,.80,.68],np.float32) # bruma del valle
    I*=1+.012*rg.normal(size=(H,W,1)).astype(np.float32); return np.clip(I,0,8).astype(np.float32)
def muro(an,al,sem,arco=None,PX=380): # sillería herodiana: sillares con reborde labrado y almohadilla; arco con dovelas
    W,H=int(an*PX),int(al*PX); X,Z=np.meshgrid(np.linspace(-an/2,an/2,W,dtype=np.float32),np.linspace(al,0,H,dtype=np.float32)); r=np.random.default_rng(sem)
    X_=X+.020*(fb(W,H,an*1.3,al*1.3,3,.5,sem+1)-.5)+.010*(fb(W,H,an*9,al*9,4,.6,sem+21)-.5); Z_=Z+.022*(fb(W,H,an*1.1,al*1.1,3,.5,sem+2)-.5)+.010*(fb(W,H,an*9,al*9,4,.6,sem+22)-.5); d=np.full((H,W),9.,np.float32); idt=np.zeros((H,W),np.int32); z=0.; n=1
    while z<al:
        h=.27+.12*r.random(); f=(Z_>=z)&(Z_<z+h); dv=np.minimum(Z_-z,z+h-Z_); x=-an/2-.5*r.random()
        while x<an/2: w=h*(1.15+1.5*r.random()); q=f&(X_>=x)&(X_<x+w); d[q]=np.minimum(dv,np.minimum(X_-x,x+w-X_))[q]; idt[q]=n; n+=1; x+=w
        z+=h
    if arco:
        a,z0,zc,b=arco; R=np.hypot(X_,Z_-zc); th=np.arctan2(Z_-zc,X_); q=(Z_>=zc)&(R<a+b); nd=11; k=np.clip((th/np.pi*nd).astype(int),0,nd-1); fr=th/np.pi*nd-k; da=np.minimum(fr,1-fr)*np.pi/nd*R; d[q]=np.minimum(np.minimum(np.abs(R-a),a+b-R),da)[q]; idt[q]=n+k[q]; n+=nd
        q=(Z_<zc)&(Z_>=z0)&(np.abs(X_)<a+b)&(np.abs(X_)>=a-.03); hj=(zc-z0)/4; k=np.clip(((Z_-z0)/hj).astype(int),0,3); fz=(Z_-z0)-k*hj; d[q]=np.minimum(np.minimum(fz,hj-fz),np.minimum(a+b-np.abs(X_),np.abs(np.abs(X_)-a)+.02))[q]; idt[q]=(n+k+4*(X_>0))[q]; n+=8
        q=(Z_<z0)&(Z_>=z0-.16)&(np.abs(X_)<a+b+.10); d[q]=np.minimum(np.minimum(z0-Z_,Z_-z0+.16),a+b+.10-np.abs(X_))[q]; idt[q]=n; n+=1
    F_=lambda k,o,g,q:fb(W,H,an*k,al*k,o,g,sem+q); tono_=.66+.62*r.random(n+2); cal=r.random(n+2); des=r.random(n+2); ta=tono_[idt]; ca=cal[idt]; de=des[idt]
    n1=F_(2.2,7,.6,3); n2=F_(14,6,.62,4); n3=F_(60,3,.6,5); n4=F_(6,6,.66,8); n5=F_(1.1,5,.6,9); n6=F_(110,2,.6,10)
    # cantos gastados y desportillados: la distancia a la junta se rompe a varias escalas
    e=np.clip(d+.030*(n4-.5)*(.4+1.2*de)+.020*(n2-.5)+.006*(n3-.5),0,9); hueco=np.exp(-(e/.0085)**1.3); canto=np.exp(-e/.026); lleno=ss(n5+.35*(n4-.5),.36,.60) # tramos con argamasa y polvo
    alt=-(.0165-.0105*lleno)*hueco-.0090*canto*(.6+.8*de)                      # junta y canto redondeado
    alt+=.0050*ss(e+.030*(n4-.5),.030,.085)*(.25+.9*ca)                        # almohadilla muy suave
    alt+=.0110*(n1-.5)*(.5+de)+.0085*(n4-.5)+.0052*(n2-.5)+.0020*(n3-.5)+.0009*(n6-.5) # piedra picada y erosionada
    po=np.clip((F_(19,4,.62,6)-.57)/.24,0,1)**1.8*(1-hueco); alt-=.0050*po # oquedades
    c0=np.array([.425,.320,.222],np.float32); c1=np.array([.345,.225,.145],np.float32); c2=np.array([.375,.298,.230],np.float32); w=np.clip(ca*.75+.9*(n1-.42),0,1)[...,None]; C=c0*(1-w)+c1*w; w=ss(n5,.50,.72)[...,None]*.6; C=C*(1-w)+c2*w
    C*=(ta*(.70+.60*n1)*(.72+.56*n2)*(.88+.24*n3)*(.93+.14*n6))[...,None]
    C*=(1-.30*canto*(1-.6*lleno))[...,None]; arg=np.array([.36,.295,.205],np.float32)*(.72+.56*n2)[...,None]; q=(hueco*lleno*.85)[...,None]; C=C*(1-q)+arg*q; C*=(1-.52*hueco*(1-lleno))[...,None]*(1-.28*po)[...,None]
    cho=np.repeat(fb(W,2,an*7,1,5,.6,sem+14)[:1],H,0); C*=(1-.30*ss(cho,.55,.80)*ss(Z,al*.25,al*.9)*(.4+n5))[...,None] # chorreras
    hum=ss(Z,al*.42,al)*(.35+.9*F_(.8,5,.55,7)); C*=(1-.62*np.clip(hum,0,1))[...,None]; C*=(1-.35*(1-ss(Z,0,.7))*(.4+n1))[...,None]
    return np.clip(C,0,1).astype(np.float32),alt.astype(np.float32)
def guarda_exr(p,I):
    import OpenEXR,Imath; I=np.atleast_3d(I).astype(np.float16); h,w,c=I.shape; H_=OpenEXR.Header(w,h); H_['compression']=Imath.Compression(Imath.Compression.ZIP_COMPRESSION); hf=Imath.Channel(Imath.PixelType(Imath.PixelType.HALF)); N='RGB' if c==3 else 'Y'; H_['channels']={k:hf for k in N}; o=OpenEXR.OutputFile(p,H_); o.writePixels({k:I[...,i].tobytes() for i,k in enumerate(N)}); o.close()
if __name__=='__main__':
    import sys
    if 'muros' not in sys.argv: I=noche(); guarda_exr(A+'noche.exr',I); v=np.clip(I/(1+I*.35)*1.15,0,1)**(1/2.2); cv2.imwrite(A+'noche_vista.jpg',cv2.resize((v[...,::-1]*255).astype(np.uint8),None,fx=.36,fy=.36,interpolation=cv2.INTER_AREA),[1,93])
    for nm,an,sem,ar in(('fondo',5.4,5,(.62,.95,2.05,.27)),('lado',9.4,9,None)):
        C,h=muro(an,3.6,sem,ar); cv2.imwrite(A+f'muro_{nm}.png',(np.clip(C[...,::-1],0,1)**(1/2.2)*255+.5).astype(np.uint8)); guarda_exr(A+f'muro_{nm}_h.exr',(h+.02)*20); cv2.imwrite(A+f'muro_{nm}_v.jpg',np.vstack([(np.clip(C[...,::-1],0,1)**(1/2.2)*255).astype(np.uint8),np.repeat(np.clip((h[...,None]+.02)*6000,0,255).astype(np.uint8),3,2)]),[1,85]); print(nm,C.shape,h.min(),h.max())
