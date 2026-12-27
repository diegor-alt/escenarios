# prepara el cielo de detrás de las montañas para pintarlo entero (cielo.py q): lo que falta se genera, lo visible no se toca
import sys; sys.argv=['x',sys.argv[1]]+sys.argv[2:]
src=open('/home/user/montes/f/vivo.py').read().split('# ---------- pinos: cada uno')[0]; exec(src)
F='/tmp/claude-0/s/805329790446/scratchpad/foto/'; HC=568
def saca(I,m,n): # recorte 1080x568 -> 1216x640
    f=rellena(I,m); ok=cv2.erode((m>.99).astype(np.uint8),np.ones((11,11),np.uint8)).astype(np.float32); a=f*(1-ok[...,None])+I*ok[...,None]; a=a[:HC]; r=np.random.default_rng(3).normal(0,1,(HC//4,270)).astype(np.float32); r=cv2.resize(G(r,3),(1080,HC)); a=a+(r/r.std()*7*(1-G(ok[:HC],6)))[...,None]
    cv2.imwrite(F+f'cie{n}_i.png',cv2.resize(a.clip(0,255),(1216,640),interpolation=2).astype(np.uint8)); cv2.imwrite(F+f'cie{n}_m.png',cv2.resize(ok[:HC]*255,(1216,640),interpolation=3).astype(np.uint8)); np.savez(f'cie{n}.npz',I=I[:HC],m=m[:HC])
if q==1: saca(B0,cie['m'],1)
if q==2: a=int(refl); saca(B0[:a],cie['m'][:a],2); saca(B0[a:][::-1].copy(),cie['m'][a:][::-1].copy(),3)
