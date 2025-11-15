for i in range(100, 1000):
    a = i // 100
    b = i % 100 // 10
    c = i % 10
    print(a, b, c)
    d = a + b
    e = b + c
    if str(max(d,e)) + str(min(d,e)) == '1412':
        print(i)
        break