A,B = list(map(int,input().split()))

def horasJuego(A,B):
    horas24 = 24 - A
    return horas24 + B

if A >= B:
    print(f"O JOGO DUROU {horasJuego(A,B)} HORA(S)")
else:
    horas = B - A
    print(f"O JOGO DUROU {horas} HORA(S)")