from itertools import product
print('w z x y')
for x, y, z, w in product((0, 1), repeat = 4):
    f = (x and not y) or (y == z) or not w
    if f is False:
        print(w, z, x, y)
    