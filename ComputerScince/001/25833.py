table='3456 57 167 156 124 134 23'.split()
graph = 'ab ad af ba bc be bf cb ce cg dg ef'.split()
from itertools import *
print('1 2 3 4 5 6 7')
for p in permutations('abcdefg'):
    if all(str(p.index(n2) + 1) in table[p.index(n1)] for n1, n2 in graph):
        print(*p)
        break