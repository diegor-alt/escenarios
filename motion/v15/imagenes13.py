import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
U='universos/videos/';C='coches/videos/';M='montes/'
L=[(U+'llevame-lejos',.32),(U+'el-ojo',.14),(C+'95-piezas',.84),(M+'fijo-1-lago-helado',.5),(U+'anillo-de-oro',.32),(C+'coche-pulido',.84),(U+'llevame-lejos',.5),(M+'tormenta-fija',.5),(C+'pelicula-coches',.84),('opus/videos/opus-5.6-solo-efectos',.32),(U+'anillo-de-oro',.68),(M+'fijo-2-reflejo',.5),(U+'el-ojo',.84),(C+'coche-pulido',.5),('motion/videos/claude-2-ambar-solo-efectos',.84),(M+'vivo-4-sol',.5),('opus/videos/opus-5.6-solo-efectos',.14),(C+'la-gota',.84),(U+'llevame-lejos',.84),('motion/videos/cristal',.14)]
D='/home/user/motion/v15/img/'
def f(a):
    i,(v,u)=a; c=cv2.VideoCapture('/home/user/'+v+'.mp4'); c.set(1,int(c.get(7)*u)); ok,im=c.read(); h,w=im.shape[:2]; W=min(w,int(h*9/16)); x=(w-W)//2; im=im[:,x:x+W]; S=(1080,1920) if i<10 else (720,1280)
    cv2.imwrite(f'{D}o{i:02d}.jpg',cv2.resize(im,S,interpolation=cv2.INTER_AREA if h>1280 else cv2.INTER_CUBIC),[1,90]); return i,h
with T(3) as p: print(list(p.map(f,enumerate(L))))
W='/home/user/medusa/web/img/'
for n in ['egida-macael','esteno-marquina','euriale-serpentina','perseo-alicante','egida-marquina']: cv2.imwrite(D+n+'.jpg',cv2.imread(W+n+'.webp'),[1,92])
for n in ['macael','marquina','alicante','marfil','serpentina']: cv2.imwrite(D+'m_'+n+'.jpg',cv2.resize(cv2.imread(W+'m_'+n+'.jpg'),(768,768),interpolation=cv2.INTER_AREA),[1,90])
for n in ['viva','piedra']: cv2.imwrite(D+n+'.jpg',cv2.imread(W+n+'.webp'),[1,93])
m=cv2.imread(W+'mapa.webp',-1); print('mapa',m.shape,[ (int(m[...,k].min()),int(m[...,k].max())) for k in range(m.shape[2])]); cv2.imwrite('/home/user/motion/v15/tr/mapa.jpg',np.hstack([cv2.resize(m[...,k],(420,int(420*m.shape[0]/m.shape[1]))) for k in range(m.shape[2])]))
