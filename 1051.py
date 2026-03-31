A = float(input())

if A <= 2000.00:
    print("Isento")
else:
    if A > 2000.00 and A <= 3000.00:
        B = A - 2000.00
        res = B * .08

    if A > 3000.00 and A <= 4500.00:
        B = 1000
        C = A - 3000
        res = (B * .08) + (C * .18)

    if A > 4500.00:
        B = 1000
        C = 1500
        D = A - 4500
        res = (B * .08) + (C * .18) + (D * .28)
    
    print("R$ {:.2f}".format(res))