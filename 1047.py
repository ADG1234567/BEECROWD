Q = input().split()
A = int(Q[0])
B = int(Q[1])
C = int(Q[2])
D = int(Q[3])

def minJuego(B,D):
    min60 = B - D
    return 60 - min60

def horasJuego(A,C):
    horas24 = 24 - A
    return horas24 + C

if B >= D:
    if A >= C:
        if B == D and A == C:
            min = D - B
            print(f"O JOGO DUROU {horasJuego(A,C)} HORA(S) E {min} MINUTO(S)")
        else:
            print(f"O JOGO DUROU {horasJuego(A,C)-1} HORA(S) E {minJuego(B,D)} MINUTO(S)")
    else:
        horas = (C - A) - 1
        print(f"O JOGO DUROU {horas} HORA(S) E {minJuego(B,D)} MINUTO(S)")
else:
    if A >= C:
        min = D - B
        print(f"O JOGO DUROU {horasJuego(A,C)} HORA(S) E {min} MINUTO(S)")
    else:
        horas = C - A
        min = D - B
        print(f"O JOGO DUROU {horas} HORA(S) E {min} MINUTO(S)")

#correcto N,U