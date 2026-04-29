from termcolor import cprint
def inserisciFig(col):
    try:
        n=input("Come si chiama il collezionista? Puoi anche mettere un nickname ;) ").strip().title()
        if not n.isdigit() and len(n)>=4:
            if n not in col or len(col)==0:
                album=set()
                print("Inserisci le figurine una alla volta! (numeri da 0 a 100, invia -1 quando hai finito) ")
                q=False
                while not q:
                    try:
                        i=int(input().strip())
                        if i==-1: q=True
                        elif i<0 or i>100: cprint("Numero non valido!","red")
                        else: album.add(i)
                    except: cprint("Carta non valida!","red")
                col[n]=album
                cprint("Carte registrate!","green")
                return col
            else:
                print("Inserisci le figurine una alla volta! (numeri da 1 a 100, invia -1 quando hai finito) ")
                q=False
                while not q:
                    try:
                        i=int(input().strip())
                        if i==-1: q=True
                        elif i<0 or i>100: cprint("Numero non valido!","red")
                        else: col[n].add(i)
                    except: cprint("Carta non valida!","red")
                cprint("Carte registrate!","green")
                print()
                return col
        else: raise ValueError
    except ValueError: cprint("Nome non valido!","red")
def visualizza(col):
    n=input("Di quale collezionista vuoi vedere le carte? ").strip().title()
    if len(col)==0: cprint("Non c'è nessuno...","red")
    elif n not in col: cprint("Collezionista non trovato!","red")
    else:
        print(f"Le figurine di {n} sono:")
        for i in col[n]: print(i)
    print()
def scambio(col):
    dest=input("Chi è il destinatario? ")
    if dest not in col: cprint("Destinatore non trovato!","red")
    else:
        don=input("Chi è il donatore? ")
        if don not in col: cprint("Donatore non trovato!","red")
        else:
            try:
                q=False
                while not q:
                    c=int(input("Che carta volete scambiare? "))
                    if c in col[don] and c not in col[dest]:
                        col[dest].add(c)
                        q=True
                    else: cprint("Il destinatario ha già la carta!","red")
                cprint("Scambio effettuato!","green")
                return col
            except: cprint("Carta non trovata!","red")
#programma principale
collezionisti={}
esci=False
while not esci:
    scelta=input("Vuoi inserire un nuovo utente/aggiungere figurine (1), visualizzare figurine (2) o scambiarne (3)? ").strip().upper()
    if scelta not in ("1","2","3","Q"): cprint("Scelta non valida!","red")
    else:
        print()
        if scelta=="1": collezionisti=inserisciFig(collezionisti)
        elif scelta=="2": visualizza(collezionisti)
        elif scelta=="3": collezionisti=scambio(collezionisti)
        elif scelta=="Q":
            print("Arrivederci!")
            esci=True