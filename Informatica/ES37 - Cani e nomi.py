#Chiede età e nomi di 10 cani, stampa il più piccolo e il più grande con i rispettivi nomi
for i in range(10):
    e=input(f"Qual è l'età del {i+1}° cane? ")
    n=input(f"E il suo nome? ")
    if e.isdigit() and n.isalpha():
        if i==0 or e<min:
            min=e
            nmin=n
        if i==0 or e>max:
            max=e
            nmax=n
print(f"Il cane più piccolo è {nmin} con {min} anni, il più grande è {nmax} con {max} anni")