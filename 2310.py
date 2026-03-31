NumJuga = int(input("ingrese el numero de jugadores: "))

ServTotal = 0
BloqTotal = 0
AtaqTotal = 0
ServETotal = 0
BloqETotal = 0
AtaqETotal = 0

for i in range(NumJuga):
    NombreJugador = input("Como se llama el Jugador?: ")
    Serv, Bloq, Ataq = input("ingrese los servicios, bloqueos y ataques: ").split()
    ServE, BloqE, AtaqE = input("ingrese los servicios, bloqueos y ataques exitosos: ").split()
    ServTotal += int(Serv)
    BloqTotal += int(Bloq)
    AtaqTotal += int(Ataq)
    ServETotal += int(ServE)
    BloqETotal += int(BloqE)
    AtaqETotal += int(AtaqE)

print("Pontos de Saque: ",(ServETotal/ServTotal)*100,"%")
print("Pontos de Bloqueio: ",(BloqETotal/BloqTotal)*100,"%")
print("Pontos de Ataque: ",(AtaqETotal/AtaqTotal)*100,"%")
