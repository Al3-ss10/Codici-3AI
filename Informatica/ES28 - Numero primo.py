#Chiede un numero e dà in output se è primo
num=int(input("Inserisci un numero minore di 30: "))
if num>30 or num<2:
    print("Il numero non è nell'intervallo...")
else:
    if num==2 or num==3 or num==5 or num==7 or num==11 or num==13 or num==17 or num==19 or num==23 or num==29:
        print("Il numero è primo")
    else:
        print("Il numero non è primo")