# port1080.py kN salida.jpg : portada a tamaño completo (1080x1920)
import os,sys; os.environ['ANCHO']='1080'; os.environ['SS']='1.5'; sys.path.insert(0,'/home/user/gimnasio/m')
import cv2,portadas as P
f=getattr(P,sys.argv[1])(.5,15); f=cv2.resize(f,(1080,1920),interpolation=cv2.INTER_AREA) if f.shape[1]!=1080 else f
cv2.imwrite(sys.argv[2],f,[cv2.IMWRITE_JPEG_QUALITY,95]); print(f.shape)
