def poblacion(pais):
    return {
        "Estados Unidos": 327,
        "China": 1391,
        "Indonesia": 264,
        "India": 1364
    }[pais]

paises = ["Estados Unidos", "China", "Indonesia", "India"]
print(max(paises, key=poblacion))  # China.
print(min(paises, key=poblacion))  # Indonesia.