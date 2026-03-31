cc = 1
casas = 1
while casas != 0:
    casas = int(input())
    pers = []
    cons = []
    sumacons = 0
    sumaper = 0
    medio = 0
    for i in range(casas):
        A,B= list(map(int,input().split()))
        sumaper += A
        sumacons += B
        pers.append(A)
        cons.append(B)  
    if casas != 0:
        if cc != 1:
            print()
        print(f"Cidade# {cc}:")
        cc += 1
    for i in range(casas):
        consmin = min(cons)
        busq = cons.index(consmin)
        persmin = pers[busq]
        prom = int(consmin/persmin)
        print(f"{persmin}-{prom} ", end="")
        cons.pop(busq)
        pers.pop(busq)
    if sumaper > 0:
        medio = sumacons/sumaper
    else:
        break
    print()
    medio = medio - .001
    print("Consumo medio: {:.2f} m3.".format(medio))