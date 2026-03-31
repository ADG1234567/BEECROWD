D = list(input().split())
A = int(D[0])
B = int(D[1])
C = int(D[2])
E = int(D[3])
F = int(D[4])

if E == 1 and F == 1:
    print("Jogador 2 ganha!")
elif E == 0 and F == 1:
    print("Jogador 1 ganha!")
elif E == 1 and F == 0:
    print("Jogador 1 ganha!")
elif E == 0 and F == 0:
    if (B + C) % 2 == 0:
        if A == 1:
            print("Jogador 1 ganha!")
        else:
            print("Jogador 2 ganha!")
    else:
        if A == 1:
            print("Jogador 2 ganha!")
        else:
            print("Jogador 1 ganha!")