#Colombelli Alessio - Biblioteca
from termcolor import cprint
titoli=[]
autori=[]
copie=[]
esci=False
while not esci:
    print("---------------")
    print("Buongiorno! Cosa devi fare?")
    cprint("1 - Aggiungere un libro","yellow")
    cprint("2 - Modificare i dati di un libro","green")
    cprint("3 - Eliminare un libro","cyan")
    cprint("4 - Visualizzare l'elenco dei libri","blue")
    cprint("5 - Prestito di un libro","magenta")
    cprint("6 - Esci dal programma","grey")
    print("---------------")
    scelta=input("Inserisci la scelta: ")
    if scelta not in ("1","2","3","4","5","6"): cprint("Scelta non valida!","red")
    elif scelta=="1":
        #inserisce il titolo
        corretto=False
        while not corretto:
            tit=input("Inserisci il titolo del libro: ").strip().title()
            if tit.isdigit() or len(tit)<5: cprint("Titolo non valido!","red")
            else: corretto=True
        #inserisce l'autore
        corretto=False
        while not corretto:
            aut=input("Inserisci l'autore del libro: ").strip().title()
            if not aut.replace(" ","").isalpha(): cprint("Autore non valido!","red")
            else: corretto=True
        #controlla se il libro è già presente, altrimenti lo aggiunge
        aggiungi=False
        for i in range(len(titoli)):
            if titoli[i]==tit and autori[i]==aut:
                aggiungi=True
                indice=i
        if aggiungi==False:
            titoli.append(tit)
            autori.append(aut)
        #inserisce le copie
        corretto=False
        while not corretto:
            try:
                cop=int(input("Quante copie servono? "))
                if cop<=0: cprint("Il numero di copie dev'essere maggiore di 0...","red")
                else:
                    if aggiungi: copie[indice]+=cop 
                    else:
                        copie.append(cop)
                        corretto=True
            except: cprint("Numero di copie non valido!","red")
        cprint("Libro registrato!","green")
    elif scelta=="2":
        corretto=False
        while not corretto:
            try:
                #modifica a partire dagli indici che partono da 1
                mod=int(input("Qual è l'indice del libro che vuoi modificare? (>1) "))
                if mod<1 or mod>len(titoli): cprint("L'indice dev'essere maggiore di 0...","red")
                else:
                    #inserisce il titolo
                    Corretto=False
                    while not Corretto:
                        tit=input("Inserisci il nuovo titolo del libro: ").strip().title()
                        if tit.isdigit() or len(tit)<5: cprint("Titolo non valido!","red")
                        else: Corretto=True
                    #inserisci l'autore
                    Corretto=False
                    while not Corretto:
                        aut=input("Inserisci il nuovo autore: ").strip().title()
                        if not aut.replace(" ","").isalpha(): cprint("Autore non valido!","red")
                        else: Corretto=True
                    titoli[mod-1]=tit
                    autori[mod-1]=aut
                    corretto=True
                cprint("Libro modificato!","green")
            except: cprint("Indice non valido!","red")
    elif scelta=="3":
        corretto=False
        while not corretto:
            try:
                #eliminazione a partire dali indici che partono da 1
                elim=int(input("Qual è l'indice del libro che vuoi eliminare? (>1) "))
                if elim<1 or elim>len(titoli): cprint("Titolo non trovato!","red")
                else:
                    titoli.pop(elim-1)
                    autori.pop(elim-1)
                    copie.pop(elim-1)
                    corretto=True
                cprint("Libro eliminato!","green")
            except: cprint("Indice non valido!","red")
    elif scelta=="4":
        #visualizzazione dei libri disponibili
        if len(titoli)==0: cprint("Non hai inserito niente...","red")
        else:
            print("I libri sono:")
            for i in range(len(titoli)): print(f"{i+1} - {titoli[i]} - {autori[i]} - {copie[i]} copie")
    elif scelta=="5":
        #presa in prestito di un libro
        corretto=False
        while not corretto:
            pres=input("Che libro vuoi prendere in prestito? ").strip().title()
            if pres not in titoli or len(titoli)==0: cprint("Titolo non trovato!","red")
            else:
                #controlla se ci sono copie disponibili
                indice=titoli.index(pres)
                if copie[indice]==0: cprint("Spiacenti, non ci sono più copie disponibili :(","red")
                else:
                    copie[indice]-=1
                    corretto=True
            cprint("Prestito effetruato!","green")
    elif scelta=="6":
        #uscita dal programma
        print("Arrivederci!")
        esci=True