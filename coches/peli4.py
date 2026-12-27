# el coche pulido: une las cinco escenas. VID=carpeta/ python peli3.py salida.mp4 [segundos,.. prueba.png]
import sys,math,subprocess,os
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
H0=os.path.dirname(os.path.abspath(__file__)); V=os.environ.get('VID',H0+'/videos/'); W,H,FPS=1080,1920,24
CL=[('95-piezas',22.45),('la-gota',18.6),('que-es-esto',17.25),('pisa-y-no-sueltes',22.95)]; TR=['barrido','onda','tunel']; D=.75; ND=round(D*FPS); CARD=3.2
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
    if kind=='sigue': M=ss((u-.36)/.30); return a*(1-M)+b*M # misma cámara en las dos escenas
    if kind=='barrido': # el coche se lleva la imagen por delante
        p=ss(u); x=SX+p*W*1.0; A=rm(a,np.minimum(x,W-1),SY); B=rm(b,np.maximum(x-W,0),SY); M=np.clip((x-W)/60+.5,0,1)[...,None]; o=A*(1-M)+B*M; o=cv2.blur(o,(int(3+520*m**1.5),1),borderType=cv2.BORDER_REFLECT_101)
        g=np.exp(-((SX-(W-p*W))/330)**2)[...,None]*m; return rgb(o,18*m)*(1+.5*m)+g*np.array([.25,.35,.5],np.float32)*.03
    if kind=='onda': # la salpicadura abre un círculo de agua que revela la escena siguiente
        R=np.hypot(SX-CX,SY-CY)+1e-3; an=np.arctan2(SY-CY,SX-CX); r0=1350*ss(u)**1.1*(1+.05*np.sin(an*7+u*5)+.03*np.sin(an*13-u*8)); d=np.exp(-((R-r0)/85)**2); q=np.sin((R-r0)/85*2.2)*d*95; X=SX-(SX-CX)/R*q; Y=SY-(SY-CY)/R*q
        M=np.clip((r0-R)/10+.5,0,1)[...,None]; o=rm(a,X,Y)*(1-M)+rm(b,X,Y)*M; e=np.exp(-((R-r0+14)/11)**2)[...,None]*min(1,u*6)*(1-u**4); return rgb(o,10*m)+e*np.array([1.,.75,.5],np.float32)*.7
    A=zoomb(a,1-.72*ss(u),.55*m); B=zoomb(b,2.0-ss(u) if u<1 else 1,.55*m); M=ss((u-.32)/.36) # túnel de zoom
    return rgb(A*(1-M)+B*M,24*m)*(1+.8*m)
def card(t):
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); F=lambda w,s:ImageFont.truetype(f'{H0}/Jost-{w}.ttf',s)
    d.text((W/2,900),'Opus 5.6',font=F(300,170),fill=255,anchor='mm'); a=np.asarray(im,np.float32)/255
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); d.text((W/2,1050),'Esto es solo el comienzo.',font=F(400,52),fill=230,anchor='mm'); b=np.asarray(im,np.float32)/255
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); d.text((W/2,1560),'Modelo 3D: Car Concept, Eric Chadwick / Khronos Group, CC BY 4.0',font=F(400,27),fill=130,anchor='mm'); c=np.asarray(im,np.float32)/255
    f=ss((CARD-t)/.5); z=1+.05*(1-ss(t/2.5)); a=rm(a,CX+(SX-CX)*z,900+(SY-900)*z); g=cv2.GaussianBlur(a,(0,0),30)*1.1+cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),sigmaX=55,sigmaY=1.2),(W,H))*.7
    L=(a*ss(t/.5)+b*ss((t-.7)/.6)+c*ss((t-.7)/.6))[...,None]*np.ones(3,np.float32)+(g*ss(t/.3)*(1+2*max(0,1-t/.5)))[...,None]*np.array([.9,.45,.2],np.float32); return L*f
class Rd:
    def __init__(s,n): s.c=cv2.VideoCapture(V+n+'.mp4'); s.i=0; s.l=None
    def at(s,k):
        while s.i<=k:
            ok,f=s.c.read(); s.i+=1
            if ok: s.l=f if f.shape[0]==H else cv2.resize(f,(W,H))
        return s.l
N3=['prologo','piezas','escape','salida','carretera']; NF=[72,278,88,92,112]; JO=[(None,0),('sigue',10),('sigue',10),(None,0)]
R=[Rd(n) for n in N3]; ST=[0]
for n,(k,nd) in zip(NF[:-1],JO): ST.append(ST[-1]+n-nd)
FIN=ST[-1]+NF[-1]; TOT=FIN+round(CARD*FPS)
def frame(g):
    if g>=FIN: return out8(card((g-FIN)/FPS))
    i=max(k for k in range(5) if ST[k]<=g); f=g-ST[i]; b=R[i].at(f)
    if i and f<JO[i-1][1]: k,nd=JO[i-1]; return out8(trans(k,lin(R[i-1].at(NF[i-1]-nd+f)),lin(b),(f+.5)/nd))
    return b
if len(sys.argv)>2:
    ims=[frame(int(x)) for x in sys.argv[2].split(',')]; cv2.imwrite(sys.argv[1],np.hstack([cv2.resize(x,(360,640),interpolation=cv2.INTER_AREA) for x in ims])); sys.exit()
if __name__=='__main__':
    print('fotogramas',TOT,'inicios',ST)
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -i {H0}/voz-opus.wav -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v];[1:a]adelay=350:all=1,apad=whole_dur={TOT/FPS},atrim=0:{TOT/FPS}[a]" -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 13 -maxrate 45M -bufsize 70M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart {sys.argv[1]}',shell=True,stdin=subprocess.PIPE)
    for g in range(TOT): p.stdin.write(frame(g).tobytes())
    p.stdin.close(); print('PELI',p.wait())
