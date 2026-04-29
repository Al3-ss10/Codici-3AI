#CRUD: Create, Read, Update, Delete

#(testo del problema) collezionare gli iscritti in una lotteria

#(progettazione) quali informazioni ci serve collezionare?
#Nome/cognome, numeri dei biglietti acquistati, numero di telefono

#quali controlli devo fare?
#nome: solo lettere, può avere spazi, minimo 3 lettere
#cognome: solo lettere, minimo 3 lettere
#codice del biglietto: formato LNNN (es. A293, G403)
#numero di telefono: 10 cifre, solo numeri

#struttura dati -> variabili semplici/liste/liste parallele/tupla/dizionari/set

#ha senso l'operazione di update? se sì quali informazioni?
#ha senso l'operazione di delete? se sì quali informazioni?

#Versione ridotta: nome/cognome -> stringa -> lista di stringhe, codice del biglietto -> stringa -> lista di stringhe, numero di telefono -> stringa -> lista di stringhe
from termcolor import cprint
nominativi=[]
codici=[]
telefono=[]
esci=False
while not esci:
    print("")
    print("Software di Vendita Biglietti! Scegli:")
    cprint("1 per inserire il nominativo di un acquirente","green") #create
    cprint("2 per visualizzare i nominativi","cyan") #read
    cprint("3 per modificare il nominativo di un acquirente","blue") #update
    cprint("4 per eliminare un nominativo","red") #delete
    cprint("0 per terminare il programma","grey")
    scelta=input("Cosa vuoi selezionare? ")
    print("")
    if scelta not in ("0","1","2","3","4"):
        cprint("Scelta non valida!","red")
        esci=True
    elif scelta=="1": #create
        corretto=False
        while not corretto: #inserisci i possibili errori
            nome=input("Inserisci il nominativo (nome+cognome): ").strip()
            if len(nome)<7: cprint("Nominativo troppo corto! Metti almeno 7 caratteri: ","red")
            elif not nome.replace(" ","").isalpha(): cprint("Il nominativo deve avere solo lettere!","red")
            else: corretto=True
        nominativi.append(nome.title()) #aggiungo i nomi alla lista (minuscoli), title mette le maiuscole a ogni parola
        corretto=False #riciclo della variabile
        while not corretto: #inserisci i possibili errori
            cod=input("Inserisci il codice del biglietto: ").strip().upper()
            if len(cod) != 4: cprint("Codice troppo corto! Metti 4 caratteri: ","red")
            elif not cod[0].isalpha() or not cod[1:4].isdigit(): cprint("Il codice non è valido!","red")
            elif cod in codici: cprint("Biglietto già acquistato!","red")
            else: corretto=True
        codici.append(cod) #aggiungo i codici nella lista
        corretto=False
        while not corretto:
            tel=input("Inserisci il numero di telefono tutto attaccato: (+39)")
            if not tel.isdigit() or len(tel) != 10: cprint("Numero non valido!","red")
            else: corretto=True
        telefono.append(tel)
    elif scelta=="2": #read
        if len(nominativi)==0 and len(codici)==0: cprint("Non hai inserito niente...","red")
        else:
            print(f"Ci sono {len(nominativi)} nominativi: ")
            for i,n in enumerate(nominativi): print(f"{i+1} - {n} - {codici[i]} - {telefono[i]}") #lista numerata dei nominati
    elif scelta=="3":
        if len(nominativi)==0: cprint("Non hai inserito niente...","red")
        else:
            print(f"Ci sono {len(nominativi)} nominativi: ")
            for i,n in enumerate(nominativi): print(f"{i+1} - {n}") #lista numerata dei nominati
            corretto=False
            while not corretto:
                try:
                    indice=int(input("Qual è l'indice del nominativo che si vuole modificare? "))
                    if indice<1 or indice>len(nominativi): cprint("Indice non corretto!","red")
                    else:
                        corretto=True
                        print(f"Stai per modificare il nominativo {nominativi[indice-1]}!")
                        Corretto=False #update
                        while not Corretto: #inserisci i possibili errori
                            nome=input("Inserisci il nominativo (nome+cognome): ").strip()
                            if len(nome)<7: cprint("Nominativo troppo corto! Metti almeno 7 caratteri: ","red")
                            elif not nome.replace(" ","").isalpha(): cprint("Il nominativo deve avere solo lettere!","red")
                            else: Corretto=True
                        Corretto=False #riciclo della variabile
                        while not Corretto: #inserisci i possibili errori
                            cod=input("Inserisci il codice del biglietto: ").strip().upper()
                            if len(cod) != 4: cprint("Codice troppo corto! Metti almeno 4 caratteri: ","red")
                            elif not cod[0].isalpha() or not cod[1:4].isdigit(): cprint("Il codice non è valido!","red")
                            elif cod in codici: cprint("Biglietto già acquistato!","red")
                            else: Corretto=True
                        Corretto=False
                        while not Corretto:
                            tel=input("Inserisci il numero di telefono tutto attaccato: (+39)")
                            if not tel.isdigit() or len(tel) != 10: cprint("Numero non valido!","red")
                            else: Corretto=True
                        nominativi[indice-1]=nome.title() #modifica il nominativo
                        codici[indice-1]=cod
                        telefono[indice-1]=tel
                        #modifica -> lista[n]=... (prendo un elemento e gli assegno un nuovo valore)
                        #sostituzione -> lista.remove(n); lista.append(...) (cancello e aggiorno)
                except: cprint("L'indice dev'essere un numero!","red")
    elif scelta=="4": #delete
        if len(nominativi)==0: cprint("Non hai inserito niente...","red")
        else:
            print(f"Ci sono {len(nominativi)} nominativi: ")
            for i,n in enumerate(nominativi): print(f"{i+1} - {n}") #lista numerata dei nominati
            corretto=False
            while not corretto:
                try:
                    indice=int(input("Quale nominativo vuoi elimiare? "))
                    if indice<1: cprint("Indice non valido!","red")
                    else: corretto=True
                except: cprint("L'indice deve essere un numero!","red")
            nominativi.pop(indice-1)
            codici.pop(indice-1)
            telefono.pop(indice-1)
    elif scelta=="0":
        print("Arrivederci!")
        esci=True