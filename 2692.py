numLetras = int(input("numero de letras: "))
numPalabras = int(input("numero de palabras: "))
letraslis = []
letrasCamblis = []
for q in range(numLetras):
    n = input("letras por cambiar ")
    letraslis.append(n)
    m = input("letras cambiadas ")
    letrasCamblis.append(m)

print(letraslis)
print(letrasCamblis)

palabLis = []
for r in range(numPalabras):
    palabra = input("ingrese el texto ")
    palabLis.append(palabra)


for palabras in palabLis:
    z = ""
    for letter in palabras:
        for latra in letraslis:
            if latra == letter:
                z += letrasCamblis[letraslis.index(latra)]
            else:
                z += letter
    print(z)
