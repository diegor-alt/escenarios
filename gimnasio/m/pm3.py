import sys,importlib; sys.path.insert(0,'/home/user/gimnasio/m'); import os; os.environ.setdefault('ANCHO','360'); os.environ.setdefault('SS','1.25')
mod=importlib.import_module(sys.argv[1]); fn=getattr(mod,sys.argv[2]); from estudio import *
ts=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else list(np.linspace(.2,fn.dur-.2,6))
hoja(None,fn,ts,'/tmp/claude-0/s/805329790446/scratchpad/gy/es_%s.jpg'%sys.argv[2],cols=int(sys.argv[4]) if len(sys.argv)>4 else 6)
