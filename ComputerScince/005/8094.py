for n in range(1, 100):
    n2 = bin(n)[2:]
    bit1 = sum(map(int, n2)) % 2
    n2 += str(bit1)
    bit2 = sum(map(int, n2)) % 2
    n2 += str(bit2)
    n10 = int(n2, base=2)
    if n10 > 43:
        print(n10)
        break