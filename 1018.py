A = int(input())

cen = A // 100
cin = (A - (cen*100)) // 50
vein = (A - (cen*100) - (cin * 50))//20
die = (A - (cen*100) - (cin * 50) - (vein * 20))//10
cinc = (A - (cen*100) - (cin * 50) - (vein * 20) - (die * 10))//5
dos = (A - (cen*100) - (cin * 50) - (vein * 20) - (die * 10) - (cinc * 5))//2
uno = (A - (cen*100) - (cin * 50) - (vein * 20) - (die * 10) - (cinc * 5) - (dos * 2))//1

print(A)
print(f"{cen} nota(s) de R$ 100,00")
print(f"{cin} nota(s) de R$ 50,00")
print(f"{vein} nota(s) de R$ 20,00")
print(f"{die} nota(s) de R$ 10,00")
print(f"{cinc} nota(s) de R$ 5,00")
print(f"{dos} nota(s) de R$ 2,00")
print(f"{uno} nota(s) de R$ 1,00")