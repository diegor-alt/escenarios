# película final: une los cuatro vídeos con transiciones. python peli.py salida.mp4 [segundos,.. prueba.png]
import sys,math,subprocess,os
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
H0=os.path.dirname(os.path.abspath(__file__)); V=os.environ.get('VID',H0+'/videos/'); W,H,FPS=1080,1920,24
CL=[('coche-pulido',622/24),('la-gota',18.6),('que-es-esto',18.0),('pisa-y-no-sueltes',22.95)]; TR=['oro','onda','blanco']; D=.75; ND=round(D*FPS); CARD=3.2
SX,SY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); CX,CY=W/2,H*.47
rm=lambda a,x,y:cv2.remap(a,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
lin=lambda a:(a.astype(np.float32)/255)**2.2; out8=lambda a:(np.clip(a,0,1)**(1/2.2)*255+.5).astype(np.uint8)
ss=lambda x:(lambda x:x*x*(3-2*x))(max(0.,min(1.,x)))
def rgb(a,k):
    o=a.copy()
    for c,g in((0,1),(2,-1)): z=1+g*k/960; o[...,c]=rm(a[...,c],CX+(SX-CX)*z,CY+(SY-CY)*z)
    return o
def zoomb(a,z0,k,n=12):
    o=np.zeros_like(a)
    for i in range(n): z=z0*(1-k*i/n); o+=rm(a,CX+(SX-CX)*z,CY+(SY-CY)*z)
    return o/n
def trans(kind,a,b,u):
    m=math.sin(math.pi*u)
    if kind=='oro': # el amanecer lo inunda todo y al bajar la luz ya estamos dentro de la gota
        M=ss((u-.44)/.12); r=ss(u/.5); q=1-ss((u-.52)/.48); G=np.array([.30,.68,1.],np.float32); ve=lambda x:np.array([.36*x**6.5,.80*x**4.2,1.25*x**2.7],np.float32) # al apagarse, el oro se va a naranja y a rojo, como una película velada
        fu=.22+1.05*np.exp(-(((SX-W*.80)/900)**2+((SY-H*.26)/820)**2))[...,None]
        g=np.exp(-(np.hypot(SX-W*.78,SY-H*.43)/(260+900*r))**2)[...,None]; A=zoomb(a,1-.25*ss(u),.30*m)*(1+4*r**1.6)*(1+(G-1)*.85*r)+g*G*1.3*r**1.3+ve(r)*fu; B=zoomb(b,1.30-.30*ss((u-.4)/.6),.22*(1-ss((u-.5)/.4)))*(1+6*q**1.7)*(1+(G-1)*.85*q)+ve(q)*fu; return A*(1-M)+B*M
    if kind=='blanco': # el sol asoma tras el eclipse, lo quema todo y al volver la vista ya estamos en el túnel de luz
        M=ss((u-.56)/.12); q=ss((u-.66)/.34); w=ss((u-.40)/.26)*(1-q)**3.2; e=1+11*(1-q)**1.7; z=zoomb(b,1.22-.22*ss((u-.5)/.5),.10*(1-ss((u-.6)/.34)),22); return a*(1-M)+z*M*e+w*1.25*np.array([.93,.97,1.],np.float32) # la vista se acostumbra: el túnel aparece quemado y baja
    if kind=='barrido': # el coche se lleva la imagen por delante
        p=ss(u); x=SX+p*W*1.0; A=rm(a,np.minimum(x,W-1),SY); B=rm(b,np.maximum(x-W,0),SY); M=np.clip((x-W)/60+.5,0,1)[...,None]; o=A*(1-M)+B*M; o=cv2.blur(o,(int(3+520*m**1.5),1),borderType=cv2.BORDER_REFLECT_101)
        g=np.exp(-((SX-(W-p*W))/330)**2)[...,None]*m; return rgb(o,18*m)*(1+.5*m)+g*np.array([.25,.35,.5],np.float32)*.03
    if kind=='onda': # la salpicadura abre una lente de agua que revela la escena siguiente
        cx,cy=W/2,H*.435; R=np.hypot(SX-cx,SY-cy)+1e-3; an=np.arctan2(SY-cy,SX-cx); n=sum(A_*np.sin(k*an+f+u*v) for k,A_,f,v in((2,.030,1.,1.5),(3,.028,.4,-2.),(5,.019,2.1,3.),(8,.011,.9,-4.),(13,.0065,3.3,5.),(21,.0038,1.7,-7.)))
        r0=1480*ss(u)**1.15*(1+n); w=46+90*u; x=(R-r0)/w; h=np.exp(-x*x); fu=min(1,u*5); on=np.where(x>0,np.sin(x*3.4-u*6)*np.exp(-(x/3.2)**2)*np.minimum(1,x*x),0)
        def lente(im,sg): # refracción con dispersión: cada color se desvía un poco distinto
            o=np.empty_like(im)
            for c,g in((0,1.10),(1,1.),(2,.91)): q=(sg*x*h*w*1.5+on*22)*g*fu; o[...,c]=cv2.remap(im[...,c],SX-(SX-cx)/R*q,SY-(SY-cy)/R*q,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
            return o
        M=np.clip((r0-R)/2.5+.5,0,1)[...,None]; so=1-.62*np.exp(-((x-.55)/.42)**2)*fu; se=1-.30*np.exp(-((x+.5)/.35)**2)*fu; o=lente(a,1.)*so[...,None]*(1-M)+lente(b,-.8)*se[...,None]*M
        lu=np.cos(an+2.2); br=(np.clip(lu,0,1)**5*np.exp(-((x+.30)/.10)**2)*1.7+np.clip(-lu,0,1)**9*np.exp(-((x-.28)/.09)**2)*1.1+.10*np.exp(-((x+.02)/.05)**2))*fu*(1-u**5); return o+cv2.GaussianBlur(br.astype(np.float32),(0,0),1.2)[...,None]*np.array([.86,.95,1.],np.float32)
    A=zoomb(a,1-.72*ss(u),.55*m); B=zoomb(b,2.0-ss(u) if u<1 else 1,.55*m); M=ss((u-.32)/.36) # túnel de zoom
    return rgb(A*(1-M)+B*M,24*m)*(1+.8*m)
def card(t):
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); F=lambda w,s:ImageFont.truetype(f'{H0}/Jost-{w}.ttf',s)
    d.text((W/2,900),'Opus 5.6',font=F(300,170),fill=255,anchor='mm'); a=np.asarray(im,np.float32)/255
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); d.text((W/2,1050),'Esto es solo el comienzo.',font=F(400,52),fill=230,anchor='mm'); b=np.asarray(im,np.float32)/255
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); d.text((W/2,1552),'Modelo 3D: Car Concept, Eric Chadwick / Khronos Group, CC BY 4.0',font=F(400,27),fill=130,anchor='mm'); d.text((W/2,1594),'Imágenes de la Tierra: NASA Blue Marble y NOAA GOES-16',font=F(400,27),fill=130,anchor='mm'); c=np.asarray(im,np.float32)/255
    f=ss((CARD-t)/.5); z=1+.05*(1-ss(t/2.5)); a=rm(a,CX+(SX-CX)*z,900+(SY-900)*z); g=cv2.GaussianBlur(a,(0,0),26)*.95+cv2.GaussianBlur(a,(0,0),90)*.9; q=ss(t/.45); X_=(SX-W/2)/(200+330*q); st=np.exp(-((SY-961)/2.6)**2)*np.exp(-X_*X_)*1.1+np.exp(-((SY-961)/22)**2)*np.exp(-(X_*1.25)**2)*.16; g=g+st*(1-np.clip(a*1.2,0,1))*(1-.35*ss((t-.6)/1.6)) # destello fino de lente, no una banda
    L=(a*ss(t/.5)+b*ss((t-.7)/.6)+c*ss((t-.7)/.6))[...,None]*np.ones(3,np.float32)+(g*ss(t/.3)*(1+2*max(0,1-t/.5)))[...,None]*np.array([.9,.45,.2],np.float32); return L*f
class Rd:
    def __init__(s,n): s.c=cv2.VideoCapture(V+n+'.mp4'); s.i=0; s.l=None
    def at(s,k):
        while s.i<=k:
            ok,f=s.c.read(); s.i+=1
            if ok: s.l=f if f.shape[0]==H else cv2.resize(f,(W,H))
        return s.l
R=[Rd(n) for n,_ in CL]; NF=[round(t*FPS) for _,t in CL]; ST=[0]
for n in NF[:-1]: ST.append(ST[-1]+n-ND)
TOT=ST[-1]+NF[-1]+round(CARD*FPS)
def frame(g):
    if g>=ST[-1]+NF[-1]: return out8(card((g-ST[-1]-NF[-1])/FPS))
    i=max(k for k in range(4) if ST[k]<=g); f=g-ST[i]; b=R[i].at(f)
    if i and f<ND: return out8(trans(TR[i-1],lin(R[i-1].at(NF[i-1]-ND+f)),lin(b),(f+.5)/ND))
    return b
if len(sys.argv)>2:
    ims=[frame(int(x)) for x in sys.argv[2].split(',')]; cv2.imwrite(sys.argv[1],np.hstack([cv2.resize(x,(360,640),interpolation=cv2.INTER_AREA) for x in ims])); sys.exit()
if __name__=='__main__':
    print('fotogramas',TOT,'inicios',ST)
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -i {H0}/voz-opus.wav -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v];[1:a]adelay=350:all=1,apad=whole_dur={TOT/FPS},atrim=0:{TOT/FPS}[a]" -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 16 -maxrate 26M -bufsize 40M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart {sys.argv[1]}',shell=True,stdin=subprocess.PIPE)
    for g in range(TOT): p.stdin.write(frame(g).tobytes())
    p.stdin.close(); print('PELI',p.wait())
