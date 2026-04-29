entra=True
giorni=["Lunedì","Martedì","Mercoledì","Giovedì","Venerdì","Sabato"]
try:
    n=int(input("Inserisci un numero tra 1 e 7: "))
    if n<1 or n>7:
        print("Input fuori dall'intervallo..")
        entra=False
except:
    print("Input non valido...")
    entra=False
print(giorni[n-1])