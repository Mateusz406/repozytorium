from dlugosc import km_na_mile, mile_na_km
from temperatura import c_na_f, f_na_c

print("1 - km na mile")
print("2 - mile na km")
print("3 - stopnie C na F")
print("4 - stopnie F na C")

wybor = input("Wybierz (1-4): ")
liczba = float(input("Podaj liczbę: "))

if wybor == "1":
    print(liczba, "km to", round(km_na_mile(liczba), 2), "mili")
elif wybor == "2":
    print(liczba, "mil to", round(mile_na_km(liczba), 2), "km")
elif wybor == "3":
    print(liczba, "C to", round(c_na_f(liczba), 1), "F")
elif wybor == "4":
    print(liczba, "F to", round(f_na_c(liczba), 1), "C")
else:
    print("Nie ma takiej opcji")
