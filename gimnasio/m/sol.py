import cv2,numpy as np
D='/tmp/claude-0/s/805329790446/scratchpad/foto/gy/'; a=cv2.imread(D+'b9.png').astype(np.float32); H,W=a.shape[:2]; y,x=np.mgrid[0:H,0:W].astype(np.float32)
sm=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1)); lum=a.max(2)
oscuro=1-sm((lum-70)/70) # palmeras y siluetas
# 1) fuera el sol de arriba: se rellena con el cielo de al lado, fila a fila, respetando las hojas
m=sm((78-np.hypot(x-455,y-181))/8); fila=cv2.GaussianBlur(a[:,545:575].mean(1,keepdims=True),(1,31),0); R=np.random.default_rng(2); g=cv2.GaussianBlur(R.normal(0,1,(H,W)).astype(np.float32),(0,0),1.2); g=g/g.std()*1.3
hoja=1-sm((lum-60)/60); hoja=hoja*(x<470); k=(m*(1-hoja))[...,None]; b=a*(1-k)+(fila+g[...,None])*k
# 2) fuera el del horizonte, y sol gigante detrás del corredor
cie=np.float32([92,176,240]) # BGR del cielo amarillo
m2=sm((56-np.hypot(x-361,y-774))/5); fil=np.stack([np.interp(np.arange(W),[296,428],[0,0])*0+1]*1)
izq=cv2.GaussianBlur(b[:,286:304].mean(1,keepdims=True),(1,3),0); der=cv2.GaussianBlur(b[:,420:438].mean(1,keepdims=True),(1,3),0); u=np.clip((x-304)/(420-304),0,1)[...,None]; b=b*(1-m2[...,None])+(izq*(1-u)+der*u+g[...,None])*m2[...,None]
cx,cy,r=418,612,196; d=np.hypot(x-cx,y-cy); disco=sm((r-d)/3.0); v=np.clip((y-(cy-r))/(2*r),0,1)[...,None]
c0,c1,c2=[np.float32(z) for z in((178,238,255),(120,212,255),(70,142,246))]; col=np.where(v<.5,c0+(c1-c0)*(v/.5),c1+(c2-c1)*((v-.5)/.5)).astype(np.float32)
rojo=sm((b[...,2]-b[...,1]-95)/40)*(y>560) # nubes y montañas rojas, por delante del sol
k=(disco*(1-oscuro)*(1-rojo*.92))[...,None]; b=b*(1-k)+(col+g[...,None]*1.5)*k
halo=np.exp(-np.maximum(0,d-r)/70)*(d>r-2)*.38*(1-oscuro)*(1-rojo); b=b+(np.float32([150,220,255])-b)*halo[...,None]*(y<830)[...,None]
cv2.imwrite(D+'b9s.png',np.clip(b,0,255).astype(np.uint8)); cv2.imwrite('/tmp/claude-0/s/805329790446/scratchpad/rev/zoom.png',np.clip(b,0,255).astype(np.uint8))
