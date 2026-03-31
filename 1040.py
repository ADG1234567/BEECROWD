A = list(map(float,input().split()))
A1 = (A[0])
A2 = (A[1])
A3 = (A[2])
A4 = (A[3])
media = ((A1*2)+(A2*3)+(A3*4)+(A4*1))/10
print("Media: {:.1f}".format(media))
if media >= 7.0:
    print("Aluno aprovado.")
elif media < 5:
    print("Aluno reprovado.")
elif media >= 5.0 and media <= 6.9:
    print("Aluno em exame.")
    noExa = float(input())
    print("Nota do exame: {:.1f}".format(noExa))
    newMedia = ((media+noExa)/2)
    if newMedia >= 5.0:
        print("Aluno aprovado.")
    if newMedia <= 4.9:
        print("Aluno reprovado.")
    print("Media final: {:.1f}".format(newMedia))