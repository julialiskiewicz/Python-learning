from numpy import random

def podaj_liczbe(imie):
    podana = input(imie + ", podaj jakas liczbę: ")
    podana = int(podana)
    return podana

wylosowana = random.randint(1,101)

print("wylosowano liczbę od 1 do 100")
imie=input("podaj imie: ")
podana = podaj_liczbe(imie)

while podana != wylosowana:
    if podana > wylosowana:
        print("podana liczba jest większa niż wylosowana")
    else: 
        print("podana liczba jest mniejsza niż wylosowana")
    
    podana = podaj_liczbe(imie)

print("brawo zgadłeś!")
print("wylosowana liczba to było: " + str(wylosowana))
