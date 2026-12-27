import sys; sys.path.insert(0,'/home/user/gimnasio/m')
import cv2,numpy as np,e4
from estudio import *
import estudio
R='/tmp/claude-0/s/805329790446/scratchpad/rev/'; o=[]
for pc in(-30,-44,-56):
    e4.PC=pc; fila=[]
    for t in(.70,1.0,1.4):
        f=e4.s11(t,int(round(t*30))); f=f if f.dtype==np.uint8 else f.clip(0,255).astype(np.uint8); fila.append(cv2.resize(f,(400,int(400*f.shape[0]/f.shape[1])),interpolation=cv2.INTER_AREA)[180:640])
    o.append(np.hstack(fila))
cv2.imwrite(R+'z2.png',np.vstack(o)); print(o[0].shape)
