ilosc=input("podaj ile liczb: ")
ilosc=int(ilosc)

liczby=[]

while len(liczby) < ilosc:
    podana=input("podaj liczbe: ")
    podana=int(podana)
    liczby.append(podana)

print("\n\n")
print("podano nastepujace liczby: ")
for liczba in liczby: 
    print(liczba)
print(liczby)
