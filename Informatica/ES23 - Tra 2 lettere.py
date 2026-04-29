#Chiede una parola e 2 numeri interi e dà in output il pezzo di frase compreso
p=input("Inserisci una parola: ")
l=len(p)
print(f"Dammi anche 2 numeri interi (tra 1 e {l}) ")
n1=int(input())
n2=int(input())
if n1<0 or n1>l and n2<0 or n2>l:
    print("Uno dei 2 numeri non è compreso...")
else:
    print(f"Il pezzo di frase tra la {n1} e {n2} lettera è {p[n1-1:n2]}")