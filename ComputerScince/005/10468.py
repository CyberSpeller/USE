for n in range(1, 100):
    n2 = bin(n)[2:]
    bit1 = sum(map(int,n2)) % 2
    n2 += str(bit1)
    bit2 = sum(map(int,n2))%2
    n2+=str(bit2)
    r = int(n2, base=2)
    if r > 77:
        print(n)
        break