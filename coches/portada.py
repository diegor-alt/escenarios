# portadas para TikTok (1080x1920): python portada.py <vídeo.mp4> <fotograma> <salida.jpg> "LÍNEA 1|LÍNEA 2" [y] [tamaño] [fuente: jost|cor] [subtítulo]
# el texto queda dentro del recorte 3:4 del perfil (y entre 240 y 1680)
import sys,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
H0=os.path.dirname(os.path.abspath(__file__)); W,H=1080,1920; v,f,out,tx=sys.argv[1:5]; y=int(sys.argv[5]) if len(sys.argv)>5 else 420; sz=int(sys.argv[6]) if len(sys.argv)>6 else 150; fu=sys.argv[7] if len(sys.argv)>7 else 'jost'; sub=sys.argv[8] if len(sys.argv)>8 else ''
c=cv2.VideoCapture(v); c.set(cv2.CAP_PROP_POS_FRAMES,int(f)); ok,a=c.read(); assert ok,'sin fotograma'
a=a.astype(np.float32)/255; P=lambda n,s:ImageFont.truetype(n,s); Jo=lambda w,s:P(f'{H0}/Jost-{w}.ttf',s); Co=lambda k,s:P(f'/home/user/jesus/Cormorant-{k}.ttf',s); F=(lambda s:Jo(400,s)) if fu=='jost' else (lambda s:Co('600-normal',s)); G=(lambda s:Jo(400,s)) if fu=='jost' else (lambda s:Co('500-italic',s))
def capa(fn):
    im=Image.new('L',(W,H),0); fn(ImageDraw.Draw(im)); return np.asarray(im,np.float32)/255
L=tx.split('|'); s=sz
while max(ImageDraw.Draw(Image.new('L',(8,8))).textlength(l,font=F(s)) for l in L)>W-150: s-=4
m=capa(lambda d:[d.text((W/2,y+k*s*1.05),l,font=F(s),fill=255,anchor='mm') for k,l in enumerate(L)]); y2=y+(len(L)-1)*s*1.05+s*.92
if sub: m=np.maximum(m,capa(lambda d:d.text((W/2,y2),sub,font=G(int(s*.40)),fill=235,anchor='mm')))
b=np.clip(cv2.GaussianBlur(m,(0,0),46)*2.6,0,1); q=np.clip(cv2.GaussianBlur(m,(0,0),9)*1.5,0,1); a=a*((1-.60*b)*(1-.45*q))[...,None]; a=a*(1-m[...,None])+m[...,None]*.985
cv2.imwrite(out,(np.clip(a,0,1)*255+.5).astype(np.uint8),[1,95]); print(out,s)
