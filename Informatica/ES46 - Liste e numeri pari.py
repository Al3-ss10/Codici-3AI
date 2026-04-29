entra=True
l=[]
try:
    for i in range(10):
        n=int(input("Inserisci un numero: "))
        l.append(n)
except:
    print("Input non valido...")
    entra=False
if entra:
    for i in range(10):
        if l[i]%2==0: print(l[i],end=" ")