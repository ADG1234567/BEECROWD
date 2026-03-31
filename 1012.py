D = list(input().split())
A = float(D[0])
B = float(D[1])
C = float(D[2])
pi = 3.14159
TRI = (A*C)/2
CIR = pi * (C**2)
TRA = ((A + B)/2)*C
CUA = B**2
REC = A * B
print("TRIANGULO: {:.3f}".format(TRI))
print("CIRCULO: {:.3f}".format(CIR))
print("TRAPEZIO: {:.3f}".format(TRA))
print("QUADRADO: {:.3f}".format(CUA))
print("RETANGULO: {:.3f}".format(REC))