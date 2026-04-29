entra=True
try:
    n=int(input("Inserisci un numero tra 1 e 7: "))
    if n<1 or n>7:
        print("Input fuori dall'intervallo..")
        entra=False
except:
    print("Input non valido...")
    entra=False
if entra:
    if n==1: print("Lunedì")
    if n==2: print("Martedì")
    if n==3: print("Mercoledì")
    if n==4: print("Giovedì")
    if n==5: print("Venerdì")
    if n==6: print("Sabato")
    if n==7: print("Domenica")