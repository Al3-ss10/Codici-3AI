#Chiede un numero e stampa tutti i numeri dispari tra 1 e il numero, al contrario
n=int(input("Inserisci un numero: "))
if n%2==0:
    n-=1
for i in range(1,n+1):
    if i%2==1:
        print(n+1-i)