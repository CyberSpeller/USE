from itertools import *
a = '1234'
c = 0
for p in product(a, repeat=5):
    if p.count('1') == 2:
        c += 1
print(c)