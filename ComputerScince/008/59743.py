from itertools import *
c = 0
for p in product('мангуст', repeat=6):
    if p[0] !='а' and p.count('у') >= 1 and p.count('м') == 2:
        print(*p)
        c+=1
print(c)