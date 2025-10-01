table = '24 146 567 1267 36 23457 346'.split()
graph = 'аб ав бв бд вд ве вг де ге гк ек'.split()
from itertools import *
print('1 2 3 4 5 6 7')
for p in permutations("абвгдек"):
    if all(str(p.index(n2) +1) in table[p.index(n1)] for n1, n2 in graph):
        print(*p)
        break