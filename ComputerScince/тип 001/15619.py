table = '24 146 45 123456 34 24'.split()
graph = 'ab ag bg bc bd be cd ed'.split()
a = 1
b = 2
c = 3
d = 4
e = 5
print(table)
print(graph)
from itertools import permutations
for p in permutations('abcdeg'):
    if all(str(p.index(n2) +1) in table[p.index(n1)] for n1, n2 in graph):
        print(*p)
        break
 
print('1 2 3 4 5 6')
