# rodar.py: pinta los fotogramas del vídeo (JPEG) repartidos en 4 procesos.  uso: rodar.py [sNN ...]
import os,sys,time
os.environ['ANCHO']='1080'; os.environ['SS']='1.5'; os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,'/home/user/gimnasio/m'); import multiprocessing as mp
CU='/tmp/claude-0/s/805329790446/scratchpad/cu'; FPS=30
ORD=[('e1','s01'),('e1','s02'),('e1','s03'),('e1','s04'),('e2','s05'),('e2','s06'),('e2','s07'),('e3','s08'),('e3','s09'),('e4','s10'),('e4','s11'),('e5','s12'),('e5','s13'),('e5','s14'),('e5','s15'),('e5','s16'),('e5','s17')]
HIST=os.environ.get('HIST','')
if HIST: from historia import ORDEN; ORD=ORDEN[HIST]; CU='/tmp/claude-0/s/805329790446/scratchpad/ch%s'%HIST # las historias nuevas, cada una en su carpeta
def f(m,s): import importlib; return getattr(importlib.import_module(m),s)
def cuadros(m,s): return int(round(f(m,s).dur*FPS))
def trozo(a):
    import cv2; cv2.setNumThreads(1); m,s,i0,i1=a; F=f(m,s); d=CU+'/'+s
    for i in range(i0,i1):
        o='%s/%04d.jpg'%(d,i); cv2.imwrite(o+'.tmp.jpg',F(i/FPS,i),[cv2.IMWRITE_JPEG_QUALITY,95,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111]); os.replace(o+'.tmp.jpg',o)
    return (s,i0,i1)
if __name__=='__main__':
    q=sys.argv[1:]; L=[]
    par={x.split(':')[0]:x.split(':')[1].split('-') for x in q if ':' in x}; q=[x for x in q if ':' not in x]
    for m,s in ORD:
        if s in par: i0,i1=int(par[s][0]),int(par[s][1]); L+=[(m,s,k,min(i1,k+15)) for k in range(i0,i1,15)]; continue # solo un trozo, sin vaciar la carpeta
        if (q or par) and s not in q: continue
        n=cuadros(m,s); d=CU+'/'+s; os.makedirs(d,exist_ok=True); [os.remove(d+'/'+x) for x in os.listdir(d)]; L+=[(m,s,k,min(n,k+15)) for k in range(0,n,15)]
    t=time.time(); tot=sum(x[3]-x[2] for x in L); h=0; print('cuadros',tot,flush=True)
    with mp.get_context('fork').Pool(4) as p:
        for k,(s,a,b) in enumerate(p.imap(trozo,L)):
            h+=b-a
            if k%12==11 or h==tot: print('%d/%d %s %.0f s'%(h,tot,s,time.time()-t),flush=True)
    print('FIN',flush=True)
