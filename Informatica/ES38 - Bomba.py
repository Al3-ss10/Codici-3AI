import random
bomba=False
fr=input("Inserisci una frase che farà da campo minato (senza numeri o caratteri speciali): ")
b=random.randint(0,len(fr)-1)
print("E' stata piazzata la bomba!")
while not bomba:
    n=int(input("Inserisci una posizione a piacere: "))
    if n != b: print("La bomba non era in quella posizione...")
    else: bomba=True
print(f"Hai indovinato! La bomba era nella posizione {b}")