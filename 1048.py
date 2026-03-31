A = float(input())

if A > 0 and A <= 400.00:
    C = .15 

if A >= 400.01 and A <= 800.00:
    C = .12

if A >= 800.01 and A <= 1200.00:
    C = .10 

if A >= 1200.01 and A <= 2000.00:
    C = .07 

if A > 2000.00:
    C = .04


B = A * C 
print("Novo salario: {:.2f}".format(A + B))
print("Reajuste ganho: {:.2f}".format(B))
print(f"Em percentual: {int(C * 100)} %")