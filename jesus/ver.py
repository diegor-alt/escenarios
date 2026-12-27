# hoja de prueba: python ver.py salida.jpg fuerza_rayo ficheros_a...
import os,sys; os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2,numpy as np; from tono import tono; from leer import leer
L=[]
for p in sys.argv[3:]:
    a=leer(p); b=p.replace('_a.','_b.'); q=tono(a,1.); L.append(q)
    if os.path.exists(b) and float(sys.argv[2])>0: L.append(tono(a+float(sys.argv[2])*leer(b),1.))
cv2.imwrite(sys.argv[1],(np.hstack([cv2.resize(x,(480,854)) for x in L])*255).astype(np.uint8))
