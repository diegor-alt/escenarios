# arreglos de la sangre en el acabado
import numpy as np,cv2
EL=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); YY,XX=np.mgrid[0:1920,0:1080].astype(np.float32); W_={}
def caja(x0,x1,y0,y1,b=14): s=lambda v:np.clip(v/b+.5,0,1); return s(XX-x0)*s(x1-XX)*s(YY-y0)*s(y1-YY)
def costra(a,W): # el coágulo del párpado salía a rayas (piel y sangre alternadas): se deja como sangre lisa y húmeda, con el color de los regueros de al lado
    a=a.astype(np.float32); op=cv2.morphologyEx(cv2.GaussianBlur(a,(0,0),.6),cv2.MORPH_OPEN,EL(9)); g,r=op[...,1],op[...,2]; m=((r>.20)&(r>g*2.7)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,EL(15)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,EL(5)); m=(cv2.GaussianBlur(cv2.dilate(m,EL(3)).astype(np.float32),(0,0),1.4)*W)[...,None]
    b=cv2.GaussianBlur(a,(0,0),.7); q=((b[...,2]>.25)&(b[...,2]>b[...,1]*4.2)).astype(np.float32); n=cv2.GaussianBlur(q,(0,0),16); c=cv2.GaussianBlur(b*q[...,None],(0,0),16)/np.maximum(n,1e-3)[...,None]; l=cv2.GaussianBlur(op.mean(2),(0,0),1.2); l=np.clip(l/np.maximum(cv2.GaussianBlur(l,(0,0),9),1e-3),.78,1.12)[...,None]; br=np.clip(cv2.GaussianBlur((a-op).max(2),(0,0),1.8)-.30,0,1)[...,None]*.10
    m=m*np.clip(n/.02,0,1)[...,None]; return a*(1-m)+(c*l+br)*m
def parpado(a):
    if a.shape[0]!=1920: return a
    if 'g' not in W_: W_['g']=np.maximum(caja(385,592,890,1125),caja(688,775,985,1100))
    return costra(a,W_['g'])
