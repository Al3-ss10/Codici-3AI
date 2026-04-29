import random
#numeri non davvero casuali, si basa sul tempo
lista=["Damian","Carrara","Biffi","Milani","Milani","Lorenzi","Sara","Ivan","Oubada"]

random.shuffle(lista) #mescola la lista
fortunello=random.choice(lista) #sceglie un elemento

z=random.sample(lista,2) #sceglie 2 elementi random dalla lista
print(z)
print(lista, fortunello)

print(lista[0]) #stampa l'elemento nella casella
print(lista[-2]) #stampa il 2 valore dalla fine
print(len(lista)) #stampa la lunghezza della lista

lista.append("3") #aggiunge un altro valore nella lista

lista.reverse() #lista al contrario (non metterlo dentro al print perchè non restituisce nulla)
print(lista)

print(lista.count("Milani")) #stampa quante volte appare l'elemento nella lista (case sensitive = occhio alle maiuscole)

lista.remove("Milani") #rimuove un elemento dalla lista (se ce ne sono più di 1 rimuove il primo che trova) (case sensitive)
print(lista)

lista[1]="Malighetti" #sostituisce il valore con un altro
print(lista)
print(len(lista))