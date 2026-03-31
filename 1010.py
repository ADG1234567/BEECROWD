A = list(input().split())
B = list(input().split())
VLP1 = ((int(A[1]))*(float(A[2]))) 
VLP2 = ((int(B[1]))*(float(B[2]))) 
VLPT = VLP1 + VLP2
print("VALOR A PAGAR: R$ {:.2f}".format(VLPT))