D = list(input().split())
X = float(D[0])
Y = float(D[1])

if X==0 and Y==0:
    print("Origem")
elif(X==0):
    print("Eixo Y")
elif(Y==0):
    print("Eixo X")

elif X > 0:
    if Y > 0:
        print("Q1")
    elif Y < 0:
        print("Q4")


elif X < 0:
    if Y > 0:
        print("Q2")
    elif Y < 0:
        print("Q3")