import math

N = list(input().split())

A = float(N[0])
B = float(N[1])
C = float(N[2])

P1 = (-1*B)
P2 = ((B*B)-4*(A)*(C))
P3 = 2*(A)

if P2 >= 0 and P3 > 0:
    H1 = (P1 + (math.sqrt(P2)))/P3
    H2 = (P1 - (math.sqrt(P2)))/P3
    H1R = round(H1,5)
    H2R = round(H2,5)
    print("R1 = {}".format(H1R))
    print("R2 = {}".format(H2R))
else:
    print("Impossivel calcular")