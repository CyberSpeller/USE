table = '67 346 24 235 47 117 156'.split()
graph = 'аб ак бк бв вд вг гд де ек'.split()

from itertools import permutations
print('1 2 3 4 5 6 7')
for p in permutations('абвгдек'):
   if all(str(p.index(n2) + 1) in table[p.index(n1)] for n1, n2 in graph):
       print(*p)
       break