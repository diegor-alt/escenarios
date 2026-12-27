import moderngl,numpy as np,cv2,os,sys,math
D=os.path.dirname(os.path.abspath(__file__)); os.environ['LP_NATIVE_VECTOR_WIDTH']='256'
def suave(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def cr(K,t): # interpolación suave por claves [(t,valores)]
    T=[k[0] for k in K]; V=[np.array(k[1],float) for k in K]; n=len(K); i=int(np.clip(np.searchsorted(T,t)-1,0,n-2)); u=np.clip((t-T[i])/(T[i+1]-T[i]),0,1); h=T[i+1]-T[i]
    m=lambda j:(V[min(j+1,n-1)]-V[max(j-1,0)])/(T[min(j+1,n-1)]-T[max(j-1,0)]); a,b=V[i],V[i+1]; return (2*u**3-3*u*u+1)*a+(u**3-2*u*u+u)*h*m(i)+(-2*u**3+3*u*u)*b+(u**3-u*u)*h*m(i+1)
def mira(ro,ta,roll=0):
    w=np.array(ta,float)-ro; w/=np.linalg.norm(w); up=np.array([math.sin(roll),math.cos(roll),0]) if abs(w[1])<.995 else np.array([0,0,1.]); u=np.cross(up,w); u/=np.linalg.norm(u); v=np.cross(w,u); return u,v,w
class M:
    def __init__(s,sh,W,H):
        s.c=moderngl.create_standalone_context(backend='egl',libgl='libGL.so.1',libegl='libEGL.so.1'); s.W,s.H=W,H; r=np.random.default_rng(7); a=r.random((256,256)); t=np.zeros((256,256,4),np.float32); t[...,0]=a; Y,X=np.mgrid[:256,:256]; t[...,1]=a[(Y-239)%256,(X-37)%256]; t[...,2]=r.random((256,256)); s.t=s.c.texture((256,256),4,t.tobytes(),dtype='f4'); s.t.filter=(moderngl.LINEAR,moderngl.LINEAR); s.t.repeat_x=s.t.repeat_y=True; s.t.use(0)
        q=''.join(open(f'{D}/sh/{n}.glsl').read()+'\n' for n in ['comun']+sh.split('+')); s.p=s.c.program(vertex_shader='#version 450\nin vec2 p;void main(){gl_Position=vec4(p,0,1);}',fragment_shader=q); s.v=s.c.vertex_array(s.p,[(s.c.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes()),'2f','p')]); s.f=s.c.framebuffer([s.c.texture((W,H),4,dtype='f4')]); s.x={}
    def tex(s,n,a,u): t=s.c.texture((a.shape[1],a.shape[0]),a.shape[2],a.astype(np.float32).tobytes(),dtype='f4'); t.filter=(moderngl.LINEAR,moderngl.LINEAR); t.repeat_x=t.repeat_y=False; t.use(u); s.x[n]=t; s.p[n].value=u
    def u(s,n,v):
        if n in s.p: s.p[n].write(np.asarray(v,'f4').tobytes()) if not np.isscalar(v) else setattr(s.p[n],'value',float(v))
    def pinta(s,U,j=(0,0)):
        s.u('R',(s.W,s.H)); s.u('J',j)
        for k,v in U.items(): s.u(k,v)
        s.f.use(); s.v.render(); return np.frombuffer(s.f.read(components=4,dtype='f4'),np.float32).reshape(s.H,s.W,4)[::-1]
