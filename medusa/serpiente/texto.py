# serp.bin -> serp.json: un registro por línea (cabecera y, después, un anillo de la malla por línea), en diferencias para que pese poco
import numpy as np, json, gzip
W = '/home/user/medusa/web/img/'
b = open(W + 'serp.bin', 'rb').read()
lu, lv = [int(x) for x in np.frombuffer(b, '<u4', 2)]
oj = np.frombuffer(b, '<f4', 14, 8); n = lu * lv; o = 64
P = np.frombuffer(b, '<i2', n * 3, o).reshape(lu, lv, 3).astype(int); o += n * 6
N = np.frombuffer(b, 'i1', n * 3, o).reshape(lu, lv, 3).astype(int); o += n * 3
T = np.frombuffer(b, 'i1', n * 3, o).reshape(lu, lv, 3).astype(int); o += n * 3
print('anillos', lu, 'puntos', lv, 'bytes', len(b), 'leídos', o)
dif = lambda a: np.diff(a, axis=0, prepend=np.zeros((1, 3), int))          # a lo largo del anillo
L = [json.dumps({'anillos': lu, 'puntos': lv, 'ojos': [float('%.6g' % x) for x in oj]}, separators=(',', ':'))]
for i in range(lu):
    L.append(json.dumps(np.concatenate([dif(P[i]), dif(N[i]), dif(T[i])], 1).ravel().tolist(), separators=(',', ':')))
t = '[\n' + ',\n'.join(L) + '\n]\n'
open(W + 'serp.json', 'w').write(t)
# comprobación: se lee como lo leerá la página y tiene que dar exactamente lo mismo
J = json.loads(t); A = np.cumsum(np.array(J[1:]).reshape(lu, lv, 9), axis=1)
print('igual', bool((A[..., :3] == P).all() and (A[..., 3:6] == N).all() and (A[..., 6:] == T).all()), 'ojos', float(np.abs(np.array(J[0]['ojos']) - oj).max()))
print('texto', len(t) // 1024, 'KB; comprimido', len(gzip.compress(t.encode(), 6)) // 1024, 'KB')
