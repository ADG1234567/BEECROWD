D = list(input().split())
A = float(D[0])
B = float(D[1])
C = float(D[2])
S = max(A,B,C)
P = min(A,B,C)
H = A + B + C - S - P

if S >= P + H:
    Area = ((A+B)/2)*C
    print("Area = %.1f" % Area)
else:
    Perimetro = A + B + C
    print("Perimetro = %.1f" % Perimetro)