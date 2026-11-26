imiona = ["Anna", "Piotr", "Kasia", "Marek", "Ola"]
for imie in imiona:
    print(imie)

liczby = [1, 2, 3, 4, 5]
wynik = []
for liczba in liczby:
    wynik.append(liczba * 2)
print(wynik)

print([liczba * 2 for liczba in liczby])

liczby = list(range(10))
for liczba in liczby:
    if liczba % 2 == 0:
        print(liczba)

for liczba in liczby[::2]:
    print(liczba)