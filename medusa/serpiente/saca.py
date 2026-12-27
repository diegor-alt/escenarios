# escribe los ficheros que carga la web
import numpy as np,cv2,json,struct
from scipy.ndimage import gaussian_filter,zoom
S='/tmp/claude-0/s/805329790446/scratchpad/';W='/home/user/medusa/web/img/';d=np.load(S+'horno.npz');b=np.load(S+'baldosa.npz');ao=np.load(S+'ao.npy')
q=lambda a:np.clip(a*255+.5,0,255).astype('u1')
def jpg(n,r,g,bb,c): cv2.imwrite(W+n,np.dstack([bb,g,r]),[cv2.IMWRITE_JPEG_QUALITY,c,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444,cv2.IMWRITE_JPEG_OPTIMIZE,1]);import os;print(n,os.path.getsize(W+n)//1024,'KB')
nt=d['nt'];NU,NV=nt.shape[:2];A=cv2.resize(ao,(NV,NU),interpolation=cv2.INTER_LINEAR);H=d['H'];cav=np.clip(1+sum((H-gaussian_filter(H,s,mode=('nearest','wrap')))*w for s,w in ((5,60),(12,40))),.25,1.25);A=np.clip(A*cav,0,1)
D=np.clip(d['D']/.012,0,1);D=np.where(d['ojo']>.5,0,D)
jpg('serp-cn.jpg',q(nt[...,0]*.5+.5),q(nt[...,1]*.5+.5),q(A),86)
jpg('serp-cd.jpg',*(cv2.resize(x,(NV//2,NU//2),interpolation=cv2.INTER_AREA) for x in (q(D),q(d['AZ']),q(np.clip(d['ojo'],0,1)))),86)
nt=b['nt'];jpg('serp-bn.jpg',q(nt[...,0]*.5+.5),q(nt[...,1]*.5+.5),q(np.clip(b['cav']*1.25+.12,0,1)),86);jpg('serp-bd.jpg',*(cv2.resize(x,(768,512),interpolation=cv2.INTER_AREA) for x in (q(np.clip(b['D']/.012,0,1)),q(b['AZ']),q(np.clip(.5+b['H']*40,0,1)))),86)
P,N,T=d['PL'],d['NL'],d['TL'];lu,lv=P.shape[:2];e=2.0
with open(W+'serp.bin','wb') as f: f.write(np.array([lu,lv],'<u4').tobytes());f.write(np.array(d['ojos'],'<f4').tobytes());f.write(np.round(P/e*32767).astype('<i2').tobytes());f.write(np.round(N*127).astype('i1').tobytes());f.write(np.round(T*127).astype('i1').tobytes())
import os;print('serp.bin',os.path.getsize(W+'serp.bin')//1024,'KB',lu,lv,d['ojos'].shape,'z fila0',P[0,0],'punta',P[-1,0])
cv2.imwrite(S+'w/tex.jpg',np.hstack([cv2.resize(cv2.imread(W+n),(620,620),interpolation=3) for n in ('serp-cn.jpg','serp-cd.jpg','serp-bn.jpg')]))
