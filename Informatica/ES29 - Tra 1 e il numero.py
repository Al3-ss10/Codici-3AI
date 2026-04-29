#Chiede un numero e stampa tutti i numeri da 1 al numero
n=int(input("Inserisci un numero: "))
mod=input("Stampo i numeri pari o dispari? ")
mod=mod.lower()
mod=mod.strip()
if mod=="pari":
    for i in range(1,n+1):
        if i%2==0:
            print(i)
elif mod=="dispari":
    for i in range(1,n+1):
        if i%2==1:
            print(i)