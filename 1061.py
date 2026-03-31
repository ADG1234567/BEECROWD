A = input()
hora1,min1,seg1 = list(map(int,input().split(":")))
C = input()
hora2,min2,seg2 = list(map(int,input().split(":")))

if len(A) > 5:
    dia1 = int(A[4:6])
else:
    dia1 = int(A[4])

if len(C) > 5:
    dia2 = int(C[4:6])
else:
    dia2 = int(C[4])

Segundos1 = seg1 +(min1 *60)+(hora1 *60*60)+(dia1 *24*60*60)
Segundos2 = seg2 +(min2 *60)+(hora2 *60*60)+(dia2 *24*60*60)

Segundos3 = Segundos2 - Segundos1

minutos3 = Segundos3//60
resminutos3 = (Segundos3/60) - minutos3
seg3 = resminutos3 * 60

horaas3 = minutos3//60
reshoraas3 = (minutos3/60) - horaas3
min3 = reshoraas3 * 60

dias3 = horaas3//24
resdiaas3 = (horaas3/24)-dias3
horas3 = resdiaas3*24

print(f"{round(dias3)} dia(s)")
print(f"{round(horas3)} hora(s)")
print(f"{round(min3)} minuto(s)")
print(f"{round(seg3)} segundo(s)")