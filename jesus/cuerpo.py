# Figura humana: malla y formas de MakeHuman/MPFB (CC0). Esqueleto y pose propios, en numpy.
import numpy as np,gzip,json,os,math
D='/tmp/claude-0/s/805329790446/scratchpad/jesus/src/mpfb2/src/mpfb/data'
def lee():
    V=[];F=[];FU=[];U=[];G=[];g=None
    for l in open(D+'/3dobjs/base.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v': V.append([float(x) for x in p[1:4]])
        elif p[0]=='vt': U.append([float(x) for x in p[1:3]])
        elif p[0]=='g': g=p[1]
        elif p[0]=='f':
            q=[x.split('/') for x in p[1:]]; F.append([int(x[0])-1 for x in q]); FU.append([int(x[1])-1 for x in q]); G.append(g)
    return np.array(V),F,FU,np.array(U),np.array(G)
def target(n):
    i=[];d=[]
    for l in gzip.open(f'{D}/targets/{n}.target.gz','rt'):
        p=l.split()
        if len(p)>=4 and p[0].isdigit(): i.append(int(p[0])); d.append([float(x) for x in p[1:4]])
    return np.array(i,int),np.array(d,float).reshape(-1,3)
class Cuerpo:
    def __init__(s,targets):
        V,s.F,s.FU,s.U,s.G=lee()
        for n,w in targets.items():
            i,d=target(n); V[i]+=w*d
        V=np.stack([V[:,0],-V[:,2],V[:,1]],1)*.1   # metros, Z arriba, mira a -Y
        s.jv={}
        for f,g in zip(s.F,s.G):
            if g.startswith('joint'): s.jv.setdefault(g,set()).update(f)
        z0=V[[v for f,g in zip(s.F,s.G) if g=='body' for v in f]][:,2].min(); V[:,2]-=z0; s.V=V
        R=json.load(open(D+'/rigs/standard/rig.default.json')); s.B={}
        def pt(h):
            if h['strategy']=='CUBE': return V[list(s.jv[h['cube_name']])].mean(0)
            if h['strategy']=='VERTEX': return V[h['vertex_index']]
            return V[h['vertex_indices']].mean(0)
        for b,x in R.items(): s.B[b]=(x['parent'] or None,pt(x['head']),pt(x['tail']))
        s.orden=[]
        def ad(b):
            if b in s.orden: return
            if s.B[b][0]: ad(s.B[b][0])
            s.orden.append(b)
        for b in s.B: ad(b)
        W=json.load(open(D+'/rigs/standard/weights.default.json'))['weights']; s.W=np.zeros((len(V),len(s.orden)),np.float32); ix={b:i for i,b in enumerate(s.orden)}
        for b,l in W.items():
            if b in ix and l: a=np.array(l); s.W[a[:,0].astype(int),ix[b]]=a[:,1]
        t=s.W.sum(1,keepdims=True); s.W/=np.where(t>0,t,1); s.W[t[:,0]==0,0]=1
    def pose(s,P,V=None,raiz=(0,0,0)):
        """P: hueso -> dict(d=dirección mundo | r=(eje,grados) mundo | t=grados de giro propio). Devuelve vértices y cabezas."""
        V=s.V if V is None else V; H={};R={};M=[]
        for b in s.orden:
            p,h,t=s.B[b]; Rp=R[p] if p else np.eye(3); hw=H[p]+Rp@(h-s.B[p][1]) if p else h+np.array(raiz); r=Rp; q=P.get(b)
            if q:
                if 'mix' in q:
                    a=r@(t-h); a=a/np.linalg.norm(a); e=np.array(q['mix'][0],float); e/=np.linalg.norm(e); r=swing(a,a*(1-q['mix'][1])+e*q['mix'][1])@r
                if 'r' in q:
                    for e,a in (q['r'] if isinstance(q['r'],list) else [q['r']]): r=rot(e,a)@r
                if 'd' in q: r=swing(r@(t-h),np.array(q['d'],float))@r
                if 't' in q: r=rot(r@(t-h),q['t'])@r
            R[b]=r; H[b]=hw; M.append((r,hw-r@h))
        A=np.array([m[0] for m in M]); T=np.array([m[1] for m in M]); o=np.einsum('vb,bij,vj->vi',s.W,A,V)+s.W@T
        s.H=H; s.R=R; s.A=A; s.Tt=T; return o
def rot(e,a):
    e=np.array(e,float); e/=np.linalg.norm(e); a=math.radians(a); K=np.array([[0,-e[2],e[1]],[e[2],0,-e[0]],[-e[1],e[0],0]]); return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def swing(a,b):
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); c=np.cross(a,b); n=np.linalg.norm(c)
    return np.eye(3) if n<1e-8 else rot(c,math.degrees(math.atan2(n,a@b)))
