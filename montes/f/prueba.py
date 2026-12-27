import sys,importlib.util,numpy as np,cv2
q=sys.argv[1]; sys.argv=['quieto.py',q,'x','0']; sp=importlib.util.spec_from_file_location('m','/home/user/montes/f/quieto.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
A,dx,dy=m.cuadro(0,True); d=np.abs(A-m.B0); s=slice(None,None,6); X=[];Y=[]
for k in range(0,450,9): _,a,b=m.cuadro(k,True); a,b=[np.pad(z,((m.r0,m.H-m.r1),(0,0))) for z in(a,b)]; X.append(a[s,s]); Y.append(b[s,s])
X,Y=np.stack(X)/m.E,np.stack(Y)/m.E; st=lambda M:(np.sqrt((X.std(0)[M]**2).mean()).round(2),np.sqrt((Y.std(0)[M]**2).mean()).round(2),np.abs(X[:,M]).max().round(1),np.abs(Y[:,M]).max().round(1))
o=[f'foto {q}: px a ancho móvil (rms x, rms y, max x, max y)']; pf=np.pad(m.perf,((m.r0,m.H-m.r1),(0,0)))[s,s]/m.E; o.append(f' puntas de pinos {st((pf>1.2))} | bosque medio {st((pf>.3)&(pf<1.))}')
if m.agu: M=m.agu['M'][s,s]>.8; vv=m.V[s,s]; o.append(f' agua lejos {st(M&(vv<m.vh+130))} | agua media {st(M&(vv>m.vh+130)&(vv<m.vh+330))} | agua cerca {st(M&(vv>m.vh+330))}')
f=(np.abs(X).max(0)<.02)&(np.abs(Y).max(0)<.02); gxx=np.abs(np.diff(X,axis=2)).max()/6*m.E; gyy=np.abs(np.diff(Y,axis=1)).max()/6*m.E; o.append(f' totalmente quieto {100*f.mean():.0f}% de la foto | estiramiento máx x {gxx:.2f} y {gyy:.2f}'); print('\n'.join(o),flush=True)
if m.cie: cv2.imwrite(f'/home/user/montes/f/m{q}.png',(m.cie['m']*255).astype(np.uint8)); cv2.imwrite(f'/home/user/montes/f/s{q}.png',m.SK.clip(0,255).astype(np.uint8))
