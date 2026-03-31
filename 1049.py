vi = input()
amia = input()
coho = input()
if vi == "vertebrado":
    if amia == "ave":
        if coho == "carnivoro":
            print("aguia")
        elif coho == "onivoro":
            print("pomba")
    elif amia == "mamifero":
        if coho == "onivoro":
            print ("homem")
        elif coho == "herbivoro":
            print ("vaca")
elif vi == "invertebrado":
    if amia == "inseto":
        if coho == "hematofago":
            print("pulga")
        elif coho == "herbivoro":
            print("lagarta")
    elif amia == "anelideo":
        if coho == "hematofago":
            print("sanguessuga")
        elif coho == "onivoro":
            print("minhoca")