D = list(input().split())
A = int(D[0])
B = int(D[1])
C = int(D[2])
S = max(A,B,C)
P = min(A,B,C)
H = A + B + C - S -P
if S >= P + H:
    print("Invalido")
else:
    if A == B or A == C or B == C:
        if A == B and B == C:
            print("Valido-Equilatero")
        else:
            print("Valido-Isoceles")
    else:
        print("Valido-Escaleno")
    if A^2 + B^2 == C^2 or C^2 + B^2 == A ^2 or A^2 + C^2 == B^2:
        print("Retangulo: S")
    else:
        print("Retangulo: N")

A, B, C = map(int, input().split())
Numbers = [A, B, C]
S = max(A,B,C)
P = min(A,B,C)
H = A + B + C - S -P
if S >= P + H:
    print("Invalido")
else:
    if A != B and B != C and C != A:
        print('Valido-Escaleno')
        if A * A == B *B + C * C:
            print('Retangulo: S')
        else:
            print('Retangulo: N')
    elif A == B and B == C and C == A:
        print('Valido-Equilatero')
        if A * A == B * B + C * C:
            print('Retangulo: S')
        else:
            print('Retangulo: N')
    elif (A == B and B != C) or (B == C and C != A) or (C == A and A != B):
        print('Valido-Isoceles')
        if A * A == B *B + C * C:
            print('Retangulo: S')
        else:
            print('Retangulo: N')