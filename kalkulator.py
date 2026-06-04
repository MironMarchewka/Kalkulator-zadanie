a = float(input("Podaj pierwszą xliczbę: "))
b = float(input("Podaj drugą liczbę: "))

print("1 - Dodawanie")
print("2 - Odejmowanie")
print("3 - Mnożenie")
print("4 - Dzielenie")

wybor = input("Wybierz działanie: ")

if wybor == "1":
    print("Wynik:", a + b)

elif wybor == "2":
    print("Wynik:", a - b)

elif wybor == "3":
    print("Wynik:", a * b)

elif wybor == "4":
    if b != 0:
        print("Wynik:", a / b)
    else:
        print("Nie można dzielić przez zero")

else:
    print("Nieprawidłowy wybór")
