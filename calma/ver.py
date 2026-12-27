import sys,cv2,numpy as np,OpenEXR
import os
def lee(q):
    d='/home/user/calma/'; a=d+f'pl/{q}.exr'; e=OpenEXR.File(a if os.path.exists(a) and not os.environ.get('MINI') else d+f'mini/{q}.exr'); c={}
    for p in e.parts:
        for k,v in p.channels.items(): c[k]=v.pixels
    return c
if __name__=='__main__':
    R=[]
    for q in sys.argv[2:]:
        c=lee(q); 
        if len(sys.argv)==3: print({k:(v.shape,round(float(np.nanmax(np.where(v<1e9,v,0))),3)) for k,v in c.items()})
        k=[k for k in c if 'Combined' in k][0]; a=c[k][:,:,:3]; R.append(cv2.resize((np.clip(a*float(sys.argv[1]),0,1)**(1/2.2)*255).astype(np.uint8)[:,:,::-1],(720,1280)))
    cv2.imwrite('/home/user/calma/v.jpg',np.hstack(R))
