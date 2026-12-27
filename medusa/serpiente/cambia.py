# cambios de texto exactos: cambia.py cambios.json   →  {"archivo": [["antes","después"], …], …}
import json
import sys

W = '/home/user/medusa/web/'
for p, L in json.load(open(sys.argv[1])).items():
    s = open(W + p).read()
    for a, b in L:
        n = s.count(a)
        if n != 1:
            sys.exit(f'{p}: {n} veces: {a[:120]}')
        s = s.replace(a, b)
    open(W + p, 'w').write(s)
    print(p, 'ok')
