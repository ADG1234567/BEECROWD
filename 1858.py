NumPersonas = int(input("Cuantas personas son: "))

a = list(input("Ingrese los golpes por persona: ").split())
s = min(a)
r = a.index(s)

print(r+1)