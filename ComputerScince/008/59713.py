from itertools import *
c=0
for p in product('пятница', repeat = 5):
    if p[0] != 'н' and p.count('я') == 1:
        c +=1
print(c)