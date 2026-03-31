A = int(input())
B = int(input())

if A < B:
    T = A
    A = B
    B = T
    
C = 0
for i in range(B+1,A):
    if i % 2 != 0:
        C += i

print(C)