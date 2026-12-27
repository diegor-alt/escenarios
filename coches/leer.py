import OpenEXR,numpy as np
def leer(p):
    with OpenEXR.File(p) as f:
        c=f.channels()
        if 'RGB' in c: a=c['RGB'].pixels
        else: a=np.stack([c[k].pixels for k in 'RGB'],-1)
    return np.asarray(a,np.float32)[...,:3][...,::-1].copy()   # BGR
