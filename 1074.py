N = int(input())


lista = []
for i in range(N):
    A = int(input())
    lista.append(A)

for i in lista:
    if i == 0:
        print("NULL")
    elif i != 0:
        if i % 2 == 0:
            print("EVEN ", end="")
        elif i % 2 != 0:
            print("ODD ", end="")
        if i > 0:
            print("POSITIVE")
        elif i < 0:
            print("NEGATIVE")