from itertools import product
print('x y z f')
for x, y, z in product((0,1), repeat=3):
    f = (x or y) <= (z == x)
    if f is False:
        print(x, y, z, f)