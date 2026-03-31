D = list(input().split())
A = int(D[0])
B = int(D[1])

if A == 1:
    C = B * 4.00
elif A == 2:
    C = B * 4.50
elif A == 3:
    C = B * 5.00
elif A == 4:
    C = B * 2.00
elif A == 5:
    C = B * 1.50


print("Total: R$ %.2f" % C)
