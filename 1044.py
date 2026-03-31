D = list(input().split())
A = int(D[0])
B = int(D[1])

if B % A == 0 or A % B == 0:
    print("Sao Multiplos")
else:
    print("Nao sao Multiplos")