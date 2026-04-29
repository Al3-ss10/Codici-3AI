#Chiede l'età di 10 cani e stampa l'età più piccola e più grande
for i in range(10):
    n=input("Inserisci l'età: ")
    if n.isdigit():
        if i==0 or n<min: min=n
        if i==0 or n>max: max=n
print(f"L'età più piccola è {min}, la più grande è {max}")