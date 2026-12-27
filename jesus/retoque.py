# segunda pasada de detalle: las zonas pequeñas e importantes (caras, manos) se dibujan a más resolución y se incrustan en el fotograma
import os,math,numpy as np,cv2,bpy,OpenEXR
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as wcv
def lee(p):
    with OpenEXR.File(p) as q: c=q.channels(); k=next(iter(c)); a=c['RGB'].pixels if 'RGB' in c else c['RGBA'].pixels[...,:3] if 'RGBA' in c else np.stack([c[z].pixels for z in 'RGB'],-1); return np.array(a,np.float32)
def guarda(p,a): OpenEXR.File({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{'RGB':np.ascontiguousarray(a.astype(np.float16))}).write(p)
def caja(puntos,mar=6,W=1080,H=1920): # rectángulo en píxeles que encierra unos puntos del mundo
    s=bpy.context.scene; q=np.array([wcv(s,s.camera,Vector(p)) for p in puntos]); q=q[q[:,2]>0]
    if not len(q): return None
    x0,x1=q[:,0].min()*W-mar,q[:,0].max()*W+mar; y0,y1=(1-q[:,1].max())*H-mar,(1-q[:,1].min())*H+mar; x0,x1,y0,y1=[int(round(v)) for v in(max(0,x0),min(W,x1),max(0,y0),min(H,y1))]; return (x0,x1,y0,y1) if x1-x0>10 and y1-y0>10 else None
def iguala(d,b,lados,al=45.): # el recuadro nuevo toma en su borde el brillo del fotograma de base y lo suelta hacia dentro
    h,w=d.shape[:2]; m=4
    if min(h,w)<24: return d
    e=.004; q=np.log((cv2.GaussianBlur(b,(0,0),3)+e)/(cv2.GaussianBlur(d,(0,0),3)+e)).clip(-.6,.6); x=np.arange(m,w-m,3); y=np.arange(m,h-m,3); P=[]
    if lados[0]: P+=[(m,v) for v in y]
    if lados[1]: P+=[(w-1-m,v) for v in y]
    if lados[2]: P+=[(v,m) for v in x]
    if lados[3]: P+=[(v,h-1-m) for v in x]
    if not P: return d
    P=np.array(P); v=q[P[:,1],P[:,0]]; gx,gy=np.meshgrid((np.arange(max(2,w//4))+.5)*w/max(2,w//4),(np.arange(max(2,h//4))+.5)*h/max(2,h//4)); r2=(gx[...,None]-P[:,0])**2+(gy[...,None]-P[:,1])**2+16.; W=1/r2**1.5; g=(W@v)/W.sum(-1)[...,None]; di=np.sqrt(r2.min(-1)); f=np.clip(1-di/al,0,1); f=f*f*(3-2*f); return d*np.exp(cv2.resize((g*f[...,None]).astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR))
def pasa(p,zonas,tmp,spp=None,pluma=5): # zonas: (caja, aumento[, spp]); incrusta en el EXR p
    s=bpy.context.scene; r=s.render; a=lee(p); H,W=a.shape[:2]; k0=r.resolution_percentage; b0=(r.use_border,r.use_crop_to_border,r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y,r.filepath,s.cycles.samples); f0=1080/W
    for z in zonas:
        if z is None or z[0] is None: continue
        (x0,x1,y0,y1),k=z[:2]; x0,x1,y0,y1=[int(round(v/f0)) for v in(x0,x1,y0,y1)]; k=max(1,int(round(k))); n=(x1-x0)*(y1-y0)
        if n<64: continue
        r.resolution_percentage=int(k0*k); r.use_border=r.use_crop_to_border=True; e=.02; r.border_min_x=(x0+e)/W; r.border_max_x=(x1+e)/W; r.border_min_y=1-(y1-e)/H; r.border_max_y=1-(y0-e)/H; r.filepath=tmp
        if len(z)>2: s.cycles.samples=z[2]
        elif spp: s.cycles.samples=spp
        bpy.ops.render.render(write_still=True); d=lee(tmp); d=np.minimum(d,24.); w,h=x1-x0,y1-y0
        if d.shape[1]!=w*k or d.shape[0]!=h*k: d=cv2.resize(d,(w*k,h*k),interpolation=cv2.INTER_LINEAR)
        d=cv2.resize(d,(w,h),interpolation=cv2.INTER_AREA); d=iguala(d,a[y0:y1,x0:x1],(x0>0,x1<W,y0>0,y1<H)); yy,xx=np.mgrid[0:h,0:w]; m=np.minimum.reduce([xx+.5+99*(x0==0),w-xx-.5+99*(x1==W),yy+.5+99*(y0==0),h-yy-.5+99*(y1==H)])/pluma; m=np.clip(m,0,1); m=(m*m*(3-2*m))[...,None].astype(np.float32); a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-m)+d*m; s.cycles.samples=b0[7]
    r.resolution_percentage=k0; r.use_border,r.use_crop_to_border,r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y,r.filepath,s.cycles.samples=b0; guarda(p+'.t.exr',a); os.replace(p+'.t.exr',p)
