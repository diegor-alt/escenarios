import os,sys; os.environ['ANCHO']=os.environ.get('ANCHO','1080'); os.environ.setdefault('SS','1.5'); sys.path.insert(0,'/home/user/gimnasio/m'); import importlib,cv2
m=importlib.import_module(sys.argv[1]); F=getattr(m,sys.argv[2]); t=float(sys.argv[3]); f=F(t,int(round(t*30))); b=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None
if b: f=f[b[1]:b[3],b[0]:b[2]]
cv2.imwrite('/tmp/claude-0/s/805329790446/scratchpad/rev/zoom.png',f); print(f.shape)
