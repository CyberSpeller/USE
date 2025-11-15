for i in range(10000, 1000, -1):
    s = str(i)
    n = [ int(s[0]) + int(s[1]), int(s[2]) + int(s[3])]
    n.sort()
    if str(n[0]) + str(n[1]) == '117':
        print(n)
        print(i)
        break