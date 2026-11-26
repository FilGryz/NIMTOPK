def polacz_i_poteguj(lista1: list, lista2: list) -> list:
    return [element ** 3 for element in set(lista1 + lista2)]

print(polacz_i_poteguj([1, 2, 3], [3, 4, 5]))