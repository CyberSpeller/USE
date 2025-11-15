from itertools import *
c=0
for p in product('0123', repeat = 3):
    if p[0] != '0' and int(p[0]) + int(p[2]) > int(p[1]):
        c += 1
print(c)