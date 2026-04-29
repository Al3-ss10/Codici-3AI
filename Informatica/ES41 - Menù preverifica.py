from termcolor import cprint
esci=""
Umedia=0
media=0
c=0
while esci != "3":
    print("")
    cprint("1 - Inserisci attrezzature acquistate","yellow")
    cprint("2 - Visualizza dati di riepilogo","cyan")
    cprint("3 - Esci","green")
    sc=input("Cosa vuoi fare? ").strip()
    if sc=="1":
        ESCI=False
        while not ESCI:
            art=input("Cos'hai comprato? ")
            try:
                u=float(input("Quanto costa un singolo articolo? (scrivi solo il numero) "))
                if u<0:
                    print("Mi sa che non hai soldi...")
                num=float(input("E quanti articoli hai comprato? "))
                tot=num*u
                if c==0 or tot<minnum:
                    minnum=tot
                    artmin=art
                    nummin=num
                if c==0 or tot>maxnum:
                    maxnum=tot
                    artmax=art
                    nummax=num
                media+=tot
                c+=1
                media/=c
                Umedia+=u
                Umedia/=c
                cont=input("Prezzo registrato! Vuoi continuare? ").lower()
                if cont=="si" or cont=="sì": ESCI=False
                elif cont=="no": ESCI=True
                else:
                    print("Input non valido...")
                    ESCI=True
            except:
                print("Input non valido...")
                esci=True
    elif sc=="2":
        if c==0: print("Non hai comprato nulla...")
        else:
            print(f"Hai speso di meno sull'articolo '{artmin}', pagando {(minnum/nummin)}€")
            print(f"Hai speso di più sull'articolo '{artmax}', pagando {(maxnum/nummax)}€")
            print(f"La media del prezzo dei singoli prodotti è {Umedia}")
            print(f"In media hai speso {media}€")
    elif sc=="3":
        print("Ok, arrivederci!")
        esci=="3"