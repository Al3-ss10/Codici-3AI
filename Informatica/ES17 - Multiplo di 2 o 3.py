#Calcola se il numero in input è multiplo di 2 o di 3
n=int(input("Inserisci un numero: "))
if n%2==0 and n%3==0:
    print("Il tuo numero è multiplo di 2 e di 3")
elif n%2==0:
    print("Il tuo numero è multiplo di 2")
elif n%3==0:
    print("Il tuo numero è multiplo di 3")