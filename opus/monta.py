# monta.py <carpeta> <salida.mp4> [t,t,t... -> hoja]
import sys,os,cv2,numpy as np,subprocess; from motor import *; import escenas as E; from PIL import Image,ImageDraw,ImageFont
D,out=sys.argv[1],sys.argv[2]; ts=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None; FPS=30; cv2.setNumThreads(2)
G=dict(titulo=0.,ciudad=4.93,valle=10.93,tormenta=17.53,nubes=22.93); Z=G['nubes']+E.T0E; FN=Z+12*E.DE-.1; FIN=FN+8.0; G['final']=FN
FT='/tmp/claude-0/s/805329790446/scratchpad/regalo/n/node_modules/@fontsource/'
import glob; SER=E.FT; MON='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
def im(n,g,g0=None):
    k=int(round((g-(G[n] if g0 is None else g0))*FPS)); L=len(os.listdir(f'{D}/{n}')); k=max(0,k)
    while k>0 and not os.path.exists(f'{D}/{n}/{k:04d}.jpg'): k-=1
    return cv2.imread(f'{D}/{n}/{k:04d}.jpg').astype(np.float32)/255
q=im('titulo',0); H,W=q.shape[:2]; YY,XX=np.mgrid[:H,:W].astype(np.float32); NO=cv2.resize(np.tile(np.random.default_rng(3).random((96,54)).astype(np.float32),(3,1)),(W,3*H),interpolation=2)[H:2*H]; NO2=cv2.resize(np.tile(np.random.default_rng(5).random((240,135)).astype(np.float32),(3,1)),(W,3*H),interpolation=2)[H:2*H]
FIRE=np.float32([.10,.42,1.]) # bgr
def pcur(U): c=np.array(U['cur'][:3]); C=np.array(U['cam']).reshape(3,3); v=C@(c-np.array(U['ro'])); z=max(v[2],.1); return W/2+v[0]/z*U['foc']*W/2, H/2-v[1]/z*U['foc']*W/2
def puerta(a,b,u,c,g): # el cursor crece y se abre como una puerta de fuego hacia la escena b
    e=u*u*(3-2*u); hh=H*(.012*(1.9/.012)**(u**.85)); ww=hh*.54; k=suave(u*1.15); cx=np.clip(c[0],W*.2,W*.8)*(1-k)+W/2*k; cy=np.clip(c[1],H*.2,H*.7)*(1-k)+H/2*k
    z=1+.55*u**2.2; a=cv2.warpAffine(a,np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=1,borderMode=1); s=H/1920
    n=(np.roll(NO,int(g*400*s),0)-.5)*34*s*min(1,u*3)+(np.roll(NO2,int(g*900*s),0)-.5)*16*s*min(1,u*3); d=np.maximum(np.abs(XX-cx)-ww,np.abs(YY-cy)-hh)+n*.6
    M_=np.clip(.5-d/(2*s),0,1)[...,None]; ab=np.abs(d); w=(5+20*u)*s; bo=np.exp(-(ab/w)**1.4)[...,None]; gl=np.exp(-np.maximum(d,0)/((40+150*u)*s))[...,None]*.55*(1-M_)+np.exp(-np.maximum(-d,0)/((14+45*u)*s))[...,None]*.5*M_
    ll=1-suave((u-0)/.22); y=a*(1-M_)+(b*(1-ll)+np.float32([.25,.72,1.])*ll)*M_; y=1-(1-np.clip(y,0,1))*(1-np.clip(gl*FIRE,0,1)); return np.clip(y+bo*(FIRE*1.0+np.float32([.35,.45,.3])*np.exp(-(ab/(w*.45))**2)[...,None]),0,1)
CX,CY=W*.44,H*.42
def circulo(a,b,u):
    s=H/1920; R=1.02*math.hypot(W*.6,H*.62)*(u**1.7); d=np.hypot(XX-CX,YY-CY)-R; m=np.clip(.5-d/(2*s),0,1)[...,None]; bo=np.exp(-(np.abs(d)/(9*s))**1.5)[...,None]; gl=np.exp(-np.abs(d)/(60*s))[...,None]*.35*(1-u*.5); return np.clip(a*(1-m)+b*m+gl*FIRE+bo*np.float32([.75,.92,1.]),0,1)
PAL=['de oro','con tinta','de lava','de cristal','con bloques','de neón','un plano','de papel','una vidriera','en 8 bits','de estrellas','código']
fs=ImageFont.truetype(SER,int(W*.115)); fm=ImageFont.truetype(MON,int(W*.058))
def pon(y,capa,al=1.): # capa PIL RGBA
    a=np.asarray(capa).astype(np.float32)/255; A=a[...,3:]*al; return y*(1-A)+a[...,2::-1]*A
def sombra(y,A,f): A=cv2.GaussianBlur(A,(0,0),W*.018)[...,None]; return y*(1-f*np.clip(A*1.6,0,1))
def txt(y,g):
    a=g-(G['nubes']+1.15)
    if 0<=a<3.1:
        L=['Cada píxel','es código.']; n=int(min(a/1.05,1)*20.99); al=1-suave((a-2.65)/.4); c=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(c); r=n; yy=H*.20
        for i,l in enumerate(L):
            t=l[:max(0,r)]; x0=(W-d.textlength(l,font=fs))/2; d.text((x0,yy),t,font=fs,fill=(255,250,240,255)); act=(r>=0 and (r<=len(l) or i==1)) 
            if act and not(i==0 and r>len(l)): x=x0+d.textlength(t,font=fs)+W*.014; 
            if (i==0 and r<=len(l)) or (i==1 and r>=0 and n>len(L[0])):
                if a<1.3 or (a*2.2)%1<.6: d.rectangle((x,yy+fs.size*.20,x+W*.045,yy+fs.size*1.08),fill=(255,140,45,255))
            r-=len(l) if r>len(l) else 99; yy+=fs.size*1.14
        A=np.asarray(c)[...,3].astype(np.float32)/255; y=pon(sombra(y,A*al,.38),c,al)
    a=g-(Z-.95)
    if 0<=a and g<Z+12*E.DE-.02:
        if g<Z: s='hazlo '+PAL[0]; s=s[:int(a/.60*len(s)+1)]
        else:
            i=min(int((g-Z)/E.DE),11); b=(g-Z)-i*E.DE; p=PAL[i]
            if i<11 and b>E.DE-.20: q_=PAL[i+1]; b2=b-(E.DE-.20); p=p[:int(len(p)*(1-b2/.07))] if b2<.07 else q_[:int(len(q_)*(b2-.07)/.12+1)]
            s='hazlo '+p
        c=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(c); wt=W*.78; x0,y0=(W-wt)/2,H*.795; h=fm.size*2.05; al=suave(a/.15); d.rounded_rectangle((x0,y0,x0+wt,y0+h),h*.28,fill=(14,12,14,214),outline=(255,150,70,150),width=max(1,int(W/540))); d.text((x0+W*.035,y0+h*.24),'›',font=fm,fill=(255,140,50,255)); d.text((x0+W*.09,y0+h*.24),s,font=fm,fill=(255,250,242,255)); x=x0+W*.096+d.textlength(s,font=fm); d.rectangle((x,y0+h*.26,x+W*.028,y0+h*.76),fill=(255,140,45,255)); y=pon(y,c,al)
    return y
def fr(g):
    if g<G['ciudad']: y=im('titulo',g)
    elif g<G['ciudad']+.30: u=(g-G['ciudad'])/.30; w=np.float32([.30,.72,1.]); a=im('titulo',min(g,5.1)); b=im('ciudad',g); p=math.sin(min(u*1.25,1)*math.pi/1.)**1 if u<.8 else 0; k=suave(u); y=(a*(1-k)+b*k); f=1-abs(u-.35)/.35 if u<.35 else 1-(u-.35)/.65; y=1-(1-y)*(1-w*np.clip(f,0,1))
    elif g<G['valle']: y=im('ciudad',g)
    elif g<G['valle']+.6: y=puerta(im('ciudad',g),im('valle',g),(g-G['valle'])/.6,pcur(E.ciudad(g-G['ciudad'])),g)
    elif g<G['tormenta']: y=im('valle',g)
    elif g<G['tormenta']+.6: y=puerta(im('valle',g),im('tormenta',g),(g-G['tormenta'])/.6,pcur(E.valle(g-G['valle'])),g)
    elif g<G['nubes']: y=im('tormenta',g)
    elif g<G['nubes']+.4: k=suave((g-G['nubes'])/.4); y=im('tormenta',g)*(1-k)+im('nubes',g)*k
    elif g<Z: y=im('nubes',g)
    elif g<FN:
        i=min(int((g-Z+1e-6)/E.DE),11); g0=Z+i*E.DE; b=im(f'e{i+1:02d}',g,g0)
        if g-g0<E.WI: a=im('nubes',g) if i==0 else im(f'e{i:02d}',g,g0-E.DE); b=circulo(a,b,(g-g0+1/FPS)/E.WI) if g-g0<E.WI-1/FPS else b
        y=b
    else:
        y=im('final',g)
        if g<FN+.5: k=suave((g-FN)/.5); y=np.maximum(im('e12',g,Z+11*E.DE)*(1-k)**1.5,y*k)
        if g>FIN-.35: k=suave((g-FIN+.35)/.33); y=y*(1-k)+im('titulo',0)*k
    y=txt(y,g); v=1-.16*np.clip(np.hypot((XX/W-.5)*1.1,(YY/H-.5)*1.2)-.32,0,1)[...,None]*1.6; y=y*v; rg=np.random.default_rng(int(g*FPS)); gr=rg.normal(0,1,(H,W)).astype(np.float32); gr=cv2.GaussianBlur(gr,(0,0),.7*W/1080+.01) if W>700 else gr; return np.clip((y+gr[...,None]*.0105*(1-abs(y-.45)))*255+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    if ts: 
        R=[cv2.resize(fr(t),(270,480),interpolation=3) for t in ts]; c=8; R+= [R[0]*0]*((-len(R))%c); cv2.imwrite(out,np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]),[1,90]); sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','slow' if W>700 else 'veryfast','-crf','16','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
    _n=int(round(FIN*FPS)); _r,_m=map(int,os.environ.get('TR','0,1').split(','))
    for k in range(_n*_r//_m,_n*(_r+1)//_m): p.stdin.write(fr(k/FPS).tobytes())
    p.stdin.close(); p.wait(); print('HECHA',FIN)
