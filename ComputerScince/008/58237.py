from itertools import *
c = 0
for p in product('0123456', repeat = 4):
    if p[0] != '0':
        if p[0] > p[1] > p[2] > p[3]:
            c += 1
print(c)