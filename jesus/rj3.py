# igual que rj.py con el camino nuevo
import os,sys,runpy; A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A); import camino; runpy.run_path(A+'/rj.py',run_name='__main__')
