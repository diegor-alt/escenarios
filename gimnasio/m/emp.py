import os,sys; os.environ['ANCHO']='540'; os.environ['SS']='1.5'; sys.path.insert(0,'.'); import cv2,numpy as np
from e5 import *
from e1 import s01
a=[s17(1.30,39),s17(1.4667,44),s01(0,0),s01(.0667,2)]; cv2.imwrite('/tmp/claude-0/s/805329790446/scratchpad/rev/emp.png',np.hstack(a))
