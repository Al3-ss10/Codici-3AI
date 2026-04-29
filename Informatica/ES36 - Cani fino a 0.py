#Chiede età di cani finchè viene inserito 0, poi stampa l'età più piccola e la più grande
n=1
i=0
while n != 0:
    n=int(input("Inserisci l'età: "))
    if n != 0:
        if i==0 or n<min: min=n
        if i==0 or n>max: max=n
        i+=1
print(f"L'età più piccola è {min}, la più grande è {max}")