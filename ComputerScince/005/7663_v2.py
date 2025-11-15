for i in range(100, 1000):
    s = str(i)
    print(s)
    l = [ int(s[0]) + int(s[1]), int(s[1])+int(s[2])]
    l.sort(reverse=True)
    if str(l[0])+str(l[1]) == '1412':
        print(i)
        break