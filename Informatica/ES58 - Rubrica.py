from termcolor import cprint
def menuscelta():
    print()
    print("Rubrica telefonica!")
    print("1 - Aggiungi una persona")
    print("2 - Visualizza i contatti")
    print("3 - Modifica un contatto")
    print("4 - Elimina un contatto")
    print("Q - Esci dal programma")
    print()
    corretto=False
    while not corretto:
        sc=input("Cosa scegli? ").strip().upper()
        if sc not in ("1","2","3","4","Q"): cprint("Scelta non valida!","red")
        else:
            corretto=True
            return sc
def inserisci(diz):
    corretto=False
    while not corretto:
        n=input("Qual è il nome della persona? ").strip().title()
        if not n.replace(" ","").isalpha() or len(n)<4: cprint("Nome non valido!","red")
        else: corretto=True
    corretto=False
    while not corretto:
        num=input("Qual è il suo numero di telefono? Scrivilo tutto attaccato: (+39)").strip()
        if not num.isdigit() or len(num) != 10: cprint("Numero non valido!","red")
        else: corretto=True
    diz[n]=num
    cprint("Numero registrato!","green")
    return diz
def visualizza(diz):
    if len(diz)==0: cprint("Non c'è nessuno...","red")
    else:
        print("I contatti che hai sono:")
        i=0
        for k,v in diz.items():
            print(f"{i+1}. {k} - {v}")
            i+=1
def modifica(diz):
    if len(diz)==0: cprint("Non c'è nessuno...","red")
    else:
        for k in diz.keys(): print(k)
        corretto=False
        while not corretto:
            n=input("Qual è il nome della persona da modificare? ").strip().title()
            if n not in diz.keys(): cprint("Nome non trovato!","red")
            else: corretto=True
        corretto=False
        while not corretto:
            num=input("Qual è il nuovo numero di telefono? Scrivilo tutto attaccato: (+39)").strip()
            if not num.isdigit(): cprint("Numero non valido!","red")
            else: corretto=True
        diz[n]=num
        cprint("Contatto modificato!","green")
        return diz
def elimina(diz):
    if len(diz)==0: cprint("Non c'è nessuno...","red")
    else:
        for k in diz.keys(): print(k)
        corretto=False
        while not corretto:
            n=input("Qual è il nome della persona da eliminare? ").strip().title()
            if n not in diz.keys(): cprint("Nome non trovato!","red")
            else: corretto=True
        diz.pop(n)
        cprint("Contatto eliminato!","green")
        return diz
#programma principale
rub={}
esci=False
while not esci:
    scelta=menuscelta()
    if scelta=="1": rub=inserisci(rub)
    elif scelta=="2": visualizza(rub)
    elif scelta=="3": rub=modifica(rub)
    elif scelta=="4": rub=elimina(rub)
    elif scelta=="Q":
        print("Arrivederci!")
        esci=True