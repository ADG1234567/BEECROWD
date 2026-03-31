A,B,C = list(map(float,input().split()))

if A < B:
    Q = A
    A = B
    B = Q

if B < C:
    Q = B
    B = C
    C = Q

if A < B:
    Q = A
    A = B
    B = Q

if A >= (B + C):
    print("NAO FORMA TRIANGULO")
else:
    if A * A == (B * B + C * C):
        print("TRIANGULO RETANGULO")
    elif A * A > (B * B  + C * C):
        print("TRIANGULO OBTUSANGULO")
    elif A * A < (B * B + C * C):
        print("TRIANGULO ACUTANGULO")
    if A == B and B == C and C == A:
        print("TRIANGULO EQUILATERO")
    elif (A == B and B != C) or (B == C and C != A) or (C == A and A != B):
        print("TRIANGULO ISOSCELES")

# A = max(Q,W,E)
# B = min(Q,W,E)
# C = Q + W + E - A - B