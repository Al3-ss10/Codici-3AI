#Chiede i prezzi di 10 articoli e stampa il prezzo dell'articolo più economico
corretto=False
while not corretto:
    n=float(input("Inserisci il prezzo: "))
    if n<0: print("Il prezzo non può essere negativo...")
    else: corretto=True
for i in range(10):
    if i==0 or n<minim:
        minim=n
print(f"L'articolo pagato meno è {minim}€")