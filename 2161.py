def raiz10(A):
    if A == 0:
        return 6
    P = 6+1/raiz10(A-1)
    return P

A = int(input())
P = raiz10(A)-3
print('%.10f' % P)