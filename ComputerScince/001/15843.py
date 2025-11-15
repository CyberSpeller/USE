table = '347 356 12456 13 23 237 136'.split()
graph = 'ab af ag bf be ef cf cd df dg gf'.split()

from itertools import permutations
print('1 2 3 4 5 6 7')
for p in permutations('abcdefg'):
    if all(str(p.index(n2)+1) in table[p.index(n1)] for n1, n2 in graph):
        print(*p)
        break