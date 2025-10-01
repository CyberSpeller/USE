table='67 346 24 235 47 127 156'.split()
graph='аб ав аг бв гд ве де дж еж'.split()
print('1 2 3 4 5 6 7')
from itertools import *
for p in permutations('абвгдеж'):
    if all(str(p.index(n2) + 1) in table[p.index(n1)] for n1, n2 in graph):
        print(*p)
        break