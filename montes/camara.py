# Una foto quieta grabada con una cámara de verdad: gira, avanza y tiene pulso. No cambia la imagen.
# camara.py n salida [t,t,..->hoja | v] [r,m] [previa]
import sys,cv2,numpy as np,subprocess
cv2.setNumThreads(1); q=sys.argv[1]; W,H,FPS=1080,1920,60; D='/home/user/montes/'; G2=np.pi/180
o=cv2.imread(D+f'o{q}.png'); oh,ow=o.shape[:2]; V,U=np.mgrid[0:oh,0:ow].astype(np.float32)
ss=lambda x:(lambda v:v*v*(3-2*v))(np.clip(x,0,1))
def pol(p,b=0,cre=0):
    m=np.zeros((oh,ow),np.uint8); cv2.fillPoly(m,[np.int32(p)],255)
    if cre: m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*cre+1,2*cre+1)))
    m=m.astype(np.float32)/255; return cv2.GaussianBlur(m,(0,0),b) if b else m
# profundidad (inverso de metros) de cada foto: suelo o lago como plano, árboles a su distancia, montaña y cielo en el infinito
if q=='1':
    f,cy,T,vf=445.,257.,12.,57.
    lago=np.clip(V-cy,0,None)/(f*2.0); orilla=np.clip(V-cy,0,None)/(f*1.68)
    arb=lambda v:.0135*ss((v-np.interp(U,[0,60,150,250,330,385,420,493],[125,128,160,185,195,160,130,95])+16)/34)
    ref=np.where(V>cy+6,arb(2*(cy+6)-V),0); 0
    PB=([(-20,650),(-20,592),(8,586),(28,566),(60,558),(92,556),(104,528),(148,512),(185,500),(205,480),(238,456),(268,446),(300,449),(318,442),(345,430),(385,424),(392,404),(404,384),(428,362),(444,352),(462,338),(470,322),(440,303),(405,293),(372,284),(338,276),(342,264),(520,256),(520,650)]); b=pol(PB,9,11); cerca=pol(PB,26,34); k=np.maximum(.12+.70*ss((V-385)/75),cerca*ss((V-300)/60)); w=np.where(V<cy+6,arb(V),ref*(1-k)+lago*k); w=w*(1-b)+orilla*b
if q=='2':
    f,cy,T,vf=414.,289.,11.,50.
    arb=lambda v:.0155*ss((v-np.interp(U,[0,45,100,160,230,310,386],[165,165,160,160,185,185,195])+14)/30)
    w=np.where(V<cy+3,arb(V),arb(2*(cy+3)-V)*.93+np.clip(V-cy-3,0,None)/(f*1.8)*.07)
if q=='3':
    f,cy,T,vf=542.,518.,12.,42.
    far=np.interp(U,[0,120,260,330,400,480,560,626],[.0052,.0056,.007,.010,.0115,.0125,.0125,.012]); top=np.interp(U,[0,60,130,260,330,400,480,520,570,626],[425,428,420,420,398,385,375,335,300,280])
    s_=np.interp(U,[0,120,250,330,420,626],[520,521,524,533,538,543]); w=np.maximum(far*ss((V-top+22)/48),np.clip(V-cy,0,None)/(f*1.7)*(V>s_))
if q=='4':
    f,cy,T,vf=1535.,815.,14.,45.
    far=np.interp(U,[0,500,1000,1500,1900,2300,2576],[.0105,.0100,.0085,.0070,.0050,.0050,.0075]); top=np.interp(U,[0,300,560,800,1150,1400,1700,2000,2300,2480,2576],[430,440,470,500,520,570,600,640,680,660,560])
    w=np.maximum(far*ss((V-top+70)/150),np.clip(V-cy,0,None)/(f*1.7))
w=cv2.GaussianBlur(w.astype(np.float32),(0,0),2.2*max(1,ow/900)); cx=ow/2
fo=H/2/np.tan(vf/2*G2)
def ruido(s,lo,hi,p=1.2,rms=1.): # pulso de la mano: ruido limitado en frecuencia
    n=4096; g=np.random.default_rng(s); fr=np.fft.rfftfreq(n,1/60.); A=np.where((fr>=lo)&(fr<=hi),np.maximum(fr,1e-6)**-p,0); x=np.fft.irfft(A*np.exp(2j*np.pi*g.random(len(fr)))*g.rayleigh(1,len(fr)),n); return x/x.std()*rms
S0=int(q)*100; tt=np.arange(4096)/60.
mano=[ruido(S0+i,.10,.55,1.0,a)+ruido(S0+10+i,.55,2.2,1.1,b)+ruido(S0+20+i,2.2,8.,1.0,c) for i,(a,b,c) in enumerate(((.30,.060,.010),(.26,.065,.012),(.28,.045,.007)))] # guiñada, cabeceo, alabeo en grados
paso=[ruido(S0+30+i,.12,1.0,1.0,a) for i,a in enumerate((.012,.010,.010))]
vel=1+ruido(S0+40,.12,.5,1.0,.13)
def rampa(t,a=.7,b=1.7): # espera un poco, arranca, sigue a su ritmo y frena
    v=ss((tt-a)/b)*ss((T-a*.8-tt)/b)*vel*(tt<T); c=np.cumsum(v); return np.interp(t,tt,c/c[-1])
def pose(t): # guiñada, cabeceo (+ arriba), alabeo en grados; posición en metros
    r=rampa(t); n=lambda x:np.interp(t,tt,x); y=yaw[0]+(yaw[1]-yaw[0])*r; p=pit[0]+(pit[1]-pit[0])*ss(r) ; a=(y-yaw[0])*G2
    C=np.array([mov[0]*r+bra*(np.sin(y*G2)-np.sin(yaw[0]*G2)),mov[1]*r,mov[2]*r])+[n(paso[0]),n(paso[1]),n(paso[2])]; return y+n(mano[0]),p+n(mano[1]),n(mano[2])*1.+.25*np.sin(a*6),C
def mapa(t,g=2):
    y,p,r,C=pose(t); y,p,r=y*G2,p*G2,r*G2; X,Y=np.meshgrid((np.arange(W//g)+.5)*g-.5,(np.arange(H//g)+.5)*g-.5); dx,dy=(X-W/2+.5)/fo,(Y-H/2+.5)/fo
    a,b=dx*np.cos(r)-dy*np.sin(r),dx*np.sin(r)+dy*np.cos(r); c=np.ones_like(a); b,c=b*np.cos(p)-c*np.sin(p),b*np.sin(p)+c*np.cos(p); a,c=a*np.cos(y)+c*np.sin(y),-a*np.sin(y)+c*np.cos(y)
    ax,by=a/c,b/c; u=(f*ax+cx).astype(np.float32); v=(f*by+cy).astype(np.float32); i=0
    for k in range(14):
        i=cv2.remap(w,u,v,1,borderMode=cv2.BORDER_REPLICATE); s=1-i*C[2]; u1=(f*(s*ax+i*C[0])+cx).astype(np.float32); v1=(f*(s*by+i*C[1])+cy).astype(np.float32); d=.75 if k>3 else 1.; u=u*(1-d)+u1*d; v=v*(1-d)+v1*d
    return u,v,float(max(np.abs(u-u1).max(),np.abs(v-v1).max()))
def fuera(t): # píxeles que se salen de la foto (0 = todo dentro)
    u,v,_=mapa(t,24); return max(1.5-u.min(),u.max()-(ow-2.5),1.5-v.min(),v.max()-(oh-2.5))
bra=.45
if q=='1': yaw,pit,mov=[-8.5,8.5],[-7.,-4.5],[.10,0.,.50]
if q=='2': yaw,pit,mov=[-7.,7.],[-3.4,8.6],[.12,0.,.3]
if q=='3': yaw,pit,mov=[-16.,16.],[17.2,18.6],[.25,0.,.3]
if q=='4': yaw,pit,mov=[-23.,22.5],[0.,1.],[.10,0.,.25]
def encaja():
    global yaw,pit
    ts=np.linspace(0,T,49)
    for _ in range(60):
        L=[];
        for t in ts: u,v,_c=mapa(t,30); L.append((1.5-u.min(),u.max()-(ow-2.5),1.5-v.min(),v.max()-(oh-2.5),t))
        L=np.array(L); m1=L[:,4]<T/2; k=.02*np.sign(1); ok=True
        if max(L[m1,0].max(),L[m1,1].max())>0: yaw[0]*=.97; ok=False
        if max(L[~m1,0].max(),L[~m1,1].max())>0: yaw[1]*=.97; ok=False
        for m,i in((m1,0),(~m1,1)):
            if L[m,2].max()>0: pit[i]-=.18; ok=False
            if L[m,3].max()>0: pit[i]+=.18; ok=False
        if ok: break
    print(q,'recorrido final: giro',np.round(yaw,1),'inclinación',np.round(pit,1),'encaja' if ok else 'NO ENCAJA',flush=True)
encaja()
if __name__=='__main__':
    ts=np.linspace(0,T,61); e=[fuera(t) for t in ts] if sys.argv[3]!='v' else None
    if e: print(q,'fuera max %.1f px en t=%.1f'%(max(e),ts[int(np.argmax(e))]),'arranque %.1f fin %.1f'%(e[0],e[-1]),'convergencia %.3f px'%max(mapa(t,8)[2] for t in(2,T/2,T-1)),'pliegue min %.2f'%min(min(np.diff(mapa(t,4)[0],axis=1).min(),np.diff(mapa(t,4)[1],axis=0).min())*fo/f/4 for t in(1,T/2,T-.2)),flush=True)
    import os
    pv=len(sys.argv)>5 or not os.path.exists(D+f'g{q}.png'); I=o if pv else cv2.imread(D+f'g{q}.png'); K=I.shape[1]/ow
    def cuadro(t):
        u,v,_=mapa(t); u=cv2.resize(u,(W,H),interpolation=1); v=cv2.resize(v,(W,H),interpolation=1); return cv2.remap(I,(u+.5)*K-.5,(v+.5)*(I.shape[0]/oh)-.5,cv2.INTER_CUBIC if K>1 else 1,borderMode=cv2.BORDER_REFLECT_101)
    if sys.argv[3]!='v': cv2.imwrite(sys.argv[2],np.hstack([cv2.resize(cuadro(float(t)),(360,640),interpolation=3) if len(sys.argv)<=6 else cuadro(float(t)) for t in sys.argv[3].split(',')]))
    else:
        a,m=map(int,sys.argv[4].split(',')); n=int(T*FPS); ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-aq-mode','3','-maxrate','45M','-bufsize','60M','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[2]],stdin=subprocess.PIPE)
        for k in range(n*a//m,n*(a+1)//m): ff.stdin.write(cuadro(k/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print(q,a,'ok',flush=True)
