def czy_parzysta(liczba: int) -> bool:
    return liczba % 2 == 0

parzysta = czy_parzysta(7)
if parzysta:
    print("Liczba parzysta")
else:
    print("Liczba nieparzysta")