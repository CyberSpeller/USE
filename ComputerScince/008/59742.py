from itertools import *
c = 0
for p in permutations('0123456789', 4):
    if p[0] !='0':
        if all(int(p[i])%2 != int(p[i+1])%2 for i in range(len(p)-1)):
            print(*p)
            c +=1
print(c)