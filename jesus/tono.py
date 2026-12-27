import numpy as np
M=np.array([[.842479062253094,.0784335999999992,.0792237451477643],[.0423282422610123,.878468636469772,.0791661274605434],[.0423756549057051,.0784336,.879142973793104]],np.float32)
MI=np.linalg.inv(M).astype(np.float32)
def tono(bgr,ex=1.,pot=1.30,sat=1.22):
    x=np.maximum(bgr[...,::-1]*ex,1e-10)@M.T; x=np.clip((np.log2(np.maximum(x,1e-10))+12.47393)/(4.026069+12.47393),0,1); a=x*x; b=a*a
    y=15.5*b*a-40.14*b*x+31.96*b-6.868*a*x+.4298*a+.1191*x-.00232; y=np.maximum(y,0)**pot; l=(y@np.array([.2126,.7152,.0722],np.float32))[...,None]; y=l+(y-l)*sat; return np.clip(np.clip(y@MI.T,0,1),0,1)[...,::-1].astype(np.float32)
