#ciclisti al velodromo: nome, cognome, età, miglior tempo
#inserisci, visualizza i primi 5 e gli ultimi 5, modifica, elimina
from termcolor import cprint
nomi=[]
tempo=[]
best=0
esci=False
while not esci:
    print("")
    print("Velodromo! Opzioni:")
    print("1 - Aggiungi un ciclista")
    print("2 - Visualizza i ciclisti")
    print("3 - Modifica il tempo di un ciclista")
    print("4 - Elimina un ciclista")
    print("5 - classifica")
    print("Q - Esci dal programma")
    scelta=input("Cosa scegli? ").strip()
    if scelta not in ("1","2","3","4","Q"): cprint("Scelta non valida!","red")
    elif scelta=="1":
        corretto=False
        while not corretto:
            n=input("Inserisci nome e cognome del ciclista: ")
            if not n.replace(" ","").isalpha(): cprint("Nome non valido!","red")
            else:
                nomi.append(n)
                corretto=True
        corretto=False
        while not corretto:
            try:
                t=float(input("Inserisci il suo tempo migliore in minuti: "))
                if t<=0: cprint("Il tempo non può essere minore di 0!","red")
                else:
                    tempo.append(t)
                    corretto=True
            except: cprint("Tempo non valido!","red")
        cprint("Ciclista registrato!","green")
    elif scelta=="2":
        if len(nomi)==0: cprint("Non c'è nessuno...","red")
        else:
            for i in range(len(nomi)): print(f"{i+1} - {nomi[i]} - {tempo[i]}")
    elif scelta=="3":
        c=input("Di quale ciclista vuoi cambiare il tempo migliore? ")
        if c not in nomi: cprint("Nome non trovato!","red")
        else:
            try:
                t=float(input("Inserisci il nuovo tempo in minuti: "))
                if t<=0: cprint("Il tempo non può essere minore di 0!","red")
                else: tempo[nomi.index(c)]=t
            except: cprint("Nome non trovato!","red")
    elif scelta=="4":
        c=input("Inserisci il ciclista che vuoi giustizAHEM eliminare: ")
        if c not in nomi: cprint("Nome non trovato!","red")
        else:
            nomi.pop(nomi.index(c))
            cprint("Ciclista eliminato!","green")
    elif scelta=="5":
        if len(nomi)==0: cprint("Non c'è nessuno...","red")
        else:
            print("I primi 5 sono: ")
            Tempo=sorted(tempo)
            print(Tempo)
    elif scelta=="Q":
        print("Arrivederci!")
        esci=True
#plmqazwsxedcrfvtgbpylhmnujmikoplplqazmwspxlmedcrfvtgbyhnujpmlikmolpqazwpsxledcmrfv
#mnbqwertyuiopasdfgmhnbjklzxcvbnmmnqwbertmnybuiopasdfghjklzmxcnbvbnmqwertmynuiobpas