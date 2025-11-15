from itertools import *
c = 0
flag = False
for p in product('01234567', repeat=5):
    flag = False
    if p[0] != '0' and p.count('1') == 0:
        if len(p) == len(set(p)):
            for i, val in enumerate(p):
                if i%2 == int(val)%2:
                    flag=True
                else:
                    flag = False
                    break
            if flag is False:
                for i, val in enumerate(p):
                    if i%2 != int(val)%2:
                        flag = True
                    else:
                        flag = False
                        break
    if flag is True:
        c+=1
        print(p)
print(c)