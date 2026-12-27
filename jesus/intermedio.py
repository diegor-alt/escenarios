# fotograma intermedio entre dos dibujados: flujo óptico de ida y vuelta, buscado hacia atrás, con los bordes del cuadro extrapolados y pesos según lo fiable que es cada lado
import numpy as np,cv2
D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); D.setVariationalRefinementIterations(8)
RC=lambda a,X,Y:cv2.remap(a,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
RL=lambda a,X,Y:cv2.remap(a,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def bordes(f,c,X,Y,m=1.): # lo que sale del cuadro no tiene pareja: su movimiento se deduce del de dentro (modelo suave + vecinos fiables)
    h,w=c.shape; tx,ty=X+f[...,0],Y+f[...,1]; di=np.minimum.reduce([X,w-1-X,Y,h-1-Y]); mov=np.percentile(np.linalg.norm(f[::8,::8],axis=2),98); ba=mov+14
    ok=(c<m)&(tx>1)&(tx<w-2)&(ty>1)&(ty<h-2); s=6; q=ok[::s,::s]; x=X[::s,::s]/w-.5; y=Y[::s,::s]/h-.5; G=np.stack([np.ones_like(x),x,y,x*x,x*y,y*y],-1); g=G[q]; z=f[::s,::s][q]
    if len(g)<400: return f
    p=np.ones(len(g))
    for _ in range(6): k=np.linalg.lstsq(g*p[:,None],z*p[:,None],rcond=None)[0]; p=1/(1+(np.linalg.norm(z-g@k,axis=1)/1.5)**2)**.5
    M=cv2.resize((G@k).astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR); r=(f-M)*ok[...,None]; e=ok.astype(np.float32); K=4; r_=cv2.resize(r,(w//K,h//K),interpolation=cv2.INTER_AREA); e_=cv2.resize(e,(w//K,h//K),interpolation=cv2.INTER_AREA); n=cv2.GaussianBlur(e_,(0,0),7); v=cv2.GaussianBlur(r_,(0,0),7)/np.maximum(n,1e-3)[...,None]*np.clip(n/.04,0,1)[...,None]; v=M+cv2.resize(v,(w,h),interpolation=cv2.INTER_LINEAR)
    t=np.clip((ba-di)/12,0,1)*(1-cv2.GaussianBlur(e,(0,0),2.)); return f+(v-f)*t[...,None].astype(np.float32)
def inter(A,B,u,gris,limpia=False,it=6):
    ga,gb=gris(A),gris(B); f=D.calc(ga,gb,None); b=D.calc(gb,ga,None); h,w=f.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    ida=lambda p,q:np.linalg.norm(p+RL(q,X+p[...,0],Y+p[...,1]),axis=2)
    ca,cb=ida(f,b),ida(b,f); f,b=bordes(f,ca,X,Y),bordes(b,cb,X,Y); ca,cb=np.minimum(ca,ida(f,b)),np.minimum(cb,ida(b,f))
    def lleva(I,fl,c,k):
        v=fl*k
        for _ in range(it): v=.5*v+.5*RL(fl,X-v[...,0],Y-v[...,1])*k
        sx,sy=X-v[...,0],Y-v[...,1]; r=np.linalg.norm(RL(fl,sx,sy)*k-v,axis=2); fu=np.clip(np.maximum.reduce([-sx,sx-w+1,-sy,sy-h+1])/1.5,0,1).astype(np.float32); return RC(I,sx,sy),(np.exp(-(RL(c,sx,sy)/1.5)**2)*np.exp(-r**2)+.02)*(1-fu)+1e-4
    a1,wa=lleva(A,f,ca,u); b1,wb=lleva(B,b,cb,1-u); w0=np.maximum(wa,wb); wa=cv2.GaussianBlur(wa,(0,0),1.2)*(1-u); wb=cv2.GaussianBlur(wb,(0,0),1.2)*u; q=(wa/(wa+wb))[...,None]; o=a1*q+b1*(1-q)
    if limpia: # restos sueltos junto a un contorno sobre fondo liso
        me=lambda i,k:cv2.resize(cv2.medianBlur(cv2.resize(i.astype(np.float32),None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA),5),(w,h),interpolation=cv2.INTER_LINEAR); k_=(cv2.GaussianBlur(w0,(0,0),1.5)<.35)&(np.abs(a1-b1).max(2)>.10)
        for k in(4,3):
            m=me(o,k); da=np.abs(a1-m).max(2); db=np.abs(b1-m).max(2); c=np.where((da<db)[...,None],a1,b1); g=np.clip((np.minimum(da,db)-.12)/.10,0,1)[...,None]; c=c*(1-g)+m*g; z=(k_&(np.abs(o-m).max(2)>.12)).astype(np.uint8); z=cv2.GaussianBlur(cv2.dilate(z,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.7)[...,None]; o=o*(1-z)+c*z
    return o
