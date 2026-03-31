a =  int(input())
con = 0
rat = 0
sap = 0
for i in range(a):
    b,c = list(input().split())
    b = int(b)
    if c == 'C':
        con += b
    elif c == 'R':
        rat += b
    elif c == 'S':
        sap += b

total = con + rat + sap
pcon = (100 * con)/total
prat = (100 * rat)/total
psap = (100 * sap)/total


print(f"""Total: {total} cobaias
Total de coelhos: {con}
Total de ratos: {rat}
Total de sapos: {sap}
Percentual de coelhos: {pcon:.2f} %
Percentual de ratos: {prat:.2f} %
Percentual de sapos: {psap:.2f} %""")