import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
from son import *
import cv2
from scipy.signal import stft as SS
def img(x,w,h=210):
    if x.ndim==2: x=x.mean(1)
    f,t,Z=SS(x,F,nperseg=2048,noverlap=1536); A=20*np.log10(np.abs(Z)+1e-6); lf=np.geomspace(40,16000,h); I=np.array([np.interp(lf,f,A[:,k]) for k in range(A.shape[1])]).T[::-1]; I=np.clip((I-A.max()+72)/72,0,1); I=cv2.applyColorMap((I*255).astype(np.uint8),cv2.COLORMAP_INFERNO); return cv2.resize(I,(w,h),interpolation=cv2.INTER_AREA)
P={'guau critica':guau(6,148,.92,0,21,2100,0.),'guau alegre':guau(4,196,.78,1,81,4200,0.),'esfuerzo':esfuerzo(1.18,104,.52,8,'g',1.),'coro vamos':coro(.5,[(0,'a'),(.36,'a'),(.46,'m'),(.60,'o'),(1,'o')],(120,200),6,sem=51),'eructo':eructo(.58),'tripas':tripas(.8,1),'boing':boing(235,122),'rasga':rasga(.44),'despertador':bip(4),'discos':discos(1.,22,3.2),'palmada':palmada(),'carton':carton(1.,140),'cristal':cristal(1.5,1),'golpe':golpe(1.,.9),'crunch':crunch(.3,7,1.7),'paso':paso(130,1.25,.8)}
o=[]
for k,(n,x) in enumerate(P.items()): im=cv2.copyMakeBorder(img(x,390),26,4,4,4,cv2.BORDER_CONSTANT); cv2.putText(im,'%s %.2fs'%(n,len(x)/F),(6,18),0,.5,(255,255,255),1,cv2.LINE_AA); o.append(im)
cv2.imwrite('/tmp/claude-0/s/805329790446/scratchpad/rev/esp.png',np.vstack([np.hstack(o[k:k+4]) for k in range(0,16,4)]))
