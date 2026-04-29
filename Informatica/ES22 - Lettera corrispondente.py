#Chiede una parola e un numero intero e dà in output la lettera corrispondente
p=input("Inserisci una parola: ")
l=len(p)
print(f"Dammi anche un numero intero (tra 1 e {l}) ")
n=int(input())
if n<0 or n>l:
    print(f"Devi inserire un numero compreso tra 1 e {l}...")
else:
    print(f"La {n} lettera della parola è {p[n-1]}")