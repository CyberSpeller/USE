table = '24 146 56 1267 36 23457 46'.split()
graph = 'аб ав бв ве вд вг де гк ег ек'.split()

from itertools import permutations

for p in permutations('абвгдек'):
    if all(str(p.index(n2) + 1) in table[p.index(n1)] for n1, n2 in graph):
        print('1 2 3 4 5 6 7')
        print(*p)
        break