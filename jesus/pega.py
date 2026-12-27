# python pega.py <cruz|subida> <dir recortes> <salida>   pone las cabezas nuevas sobre los fotogramas originales, a resolución completa
import os,sys,json,re; import numpy as np,cv2,OpenEXR; from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from leer import leer; import final2 as F
v,D,Q=sys.argv[1:4]; OR='/tmp/claude-0/s/805329790446/scratchpad/jesus/f_'+v; W,H=1080,1920; PL=46
lg=lambda a:np.log2(1+16*np.maximum(a,0)).astype(np.float32)
def borde(n,a,z,L): # pluma: 0→1 en PL píxeles, salvo si el recorte toca el borde del cuadro
    x=np.ones(n,np.float32); r=np.arange(PL,dtype=np.float32)/PL; r=r*r*(3-2*r)
    if a>0: x[:PL]=r
    if z<L: x[-PL:]=np.minimum(x[-PL:],r[::-1])
    return x
def uno(n):
    q=f'{Q}/{n}'
    if os.path.exists(q): return 0
    f,p=int(n[:5]),n[6]; a=lg(leer(f'{OR}/{n}')); a=F.sinbrillos(a) if v=='cruz' and f<70 else a; a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4); k=0
    for j in range(3):
        r=f'{D}/{f:05d}_{p}_{j}'
        if not os.path.exists(r+'.exr'): continue
        x0,x1,y0,y1=json.load(open(r+'.json')); c=lg(leer(r+'.exr')); h,w=c.shape[:2]; y1,x1=y0+h,x0+w; m=(borde(h,y0,y1,H)[:,None]*borde(w,x0,x1,W)[None])[...,None]; a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-m)+c*m; k+=1
    o=np.maximum(np.exp2(a)-1,0)/16; t=f'{Q}/t{os.getpid()}.exr'; OpenEXR.File({'compression':OpenEXR.DWAA_COMPRESSION,'type':OpenEXR.scanlineimage},{'RGB':OpenEXR.Channel(o[...,::-1].astype(np.float16).copy())}).write(t); os.rename(t,q); return k
if __name__=='__main__':
    os.makedirs(Q,exist_ok=True); json.dump(json.load(open(OR+'/info.json')),open(Q+'/info.json','w')); N=sorted(x for x in os.listdir(OR) if re.match(r'\d{5}_[ab]\.exr$',x)); cv2.setNumThreads(1)
    if len(sys.argv)>4: s={int(x) for x in sys.argv[4].split(',')}; N=[n for n in N if int(n[:5]) in s]
    with ProcessPoolExecutor(3) as ex: r=list(ex.map(uno,N))
    print('PEGADOS',v,len(r),sum(r))
