from itertools import *
rows = ((1,0,0,1),(1,0,0,0),(0,1,0,1))
for p in permutations('xyzw'):
    ok = True
    for c1, c2, c3, c4 in rows:
        v = {p[0]: c1, p[1]: c2, p[2]:c3, p[3]: c4}
        x,y,z,w = v['x'], v['y'], v['z'], v['w']
        f = ((x<=y) and (y <=w)) or (z == (x or y))
        if f is True:
            ok = False
            break
    if ok is True:
        print(*p)
    

        