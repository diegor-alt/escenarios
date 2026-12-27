from PIL import Image
import numpy as np, io, sys
W='/home/user/medusa/web/img/'
for n in ['serp-cn','serp-bn','serp-cd']:
    i=Image.open(W+n+'.jpg');a=np.asarray(i).astype(np.float32);print(n,i.size,i.mode,len(open(W+n+'.jpg','rb').read())//1024,'KB')
    for q in (92,88,84,80,74):
        b=io.BytesIO();i.save(b,'JPEG',quality=q,subsampling=0 if n!='serp-cd' else 2,optimize=True,progressive=True)
        c=np.asarray(Image.open(io.BytesIO(b.getvalue()))).astype(np.float32);print('  q',q,len(b.getvalue())//1024,'KB  error medio',round(float(np.abs(a-c).mean()),2),'p99',float(np.percentile(np.abs(a-c),99)))
