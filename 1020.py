A = int(input())
años = A // 365
m = A - (365 * años) 
meses =  m // 30
d = m - (meses * 30)

print(f"{años} ano(s)")
print(f"{meses} mes(es)")
print(f"{d} dia(s)")