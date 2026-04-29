from termcolor import cprint
str=[]
tip=[]
pre=[]
locali={"monolocale":1,"bilocale":2,"trilocale":3,"quadrilocale":4}
def menu():
    print("Negozio immobiliare! Scegli:")
    print("1 - Aggiungi struttura")
    print("2 - Visualizza strutture")
    print("3 - Modifica struttura")
    print("4 - Elimina struttura")
    print("F - Esci dal programma")
def chiedistr():
    corretto=False
    while not corretto:
        nome=input("Inserisci il tipo di struttura: ").strip().lower()
        if nome not in ("villa","appartamento","condominio"): cprint("Struttura non trovata!","red")
        else:
            str.append(nome)
            corretto=True
    return str
def chieditipo():
    corretto=False
    while not corretto:
        try:
            stanze=int(input("Quante stanze possiede la struttura? (max.4): "))
            if stanze<=0 or stanze>4: cprint("Numero di stanze non valido!","red")
            else:
                for k in locali.keys():
                    if locali[k]==stanze: tip.append(k)
                corretto=True
        except: cprint("Numero non valido!","red")
    return tip
def chiediprezzo():
    corretto=False
    while not corretto:
        try:
            p=int(input("Quanto costa? "))
            if p<=0: cprint("Prezzo non valido!","red")
            else: corretto=True
        except: cprint("Numero non valido!","red")
    pre.append(p)
    return pre
def visualizza():
    print()
    print("Le strutture registrate sono:")
    for i in range(len(str)): print(f"{i+1} - {str[i]}, {tip[i]}, {pre[i]}€")
def indice():
    corretto=True
    while not corretto:
        try:
            ind=int(input("Qual è l'indice della struttura che ti serve? "))
            if ind<1 or ind>len(str): cprint("Indice non valido!","red")
        except: cprint("L'indice non va bene!","red")
    return ind
def modificastr(ind):
    corretto=False
    while not corretto:
        nome=input("Inserisci il tipo di struttura: ").strip().lower()
        if nome not in ("villa","appartamento","condominio"): cprint("Struttura non trovata!","red")
        else:
            str[ind-1]=nome
            corretto=True
    return str
def modificatip(ind):
    corretto=False
    while not corretto:
        try:
            stanze=int(input("Quante stanze possiede la struttura? (max.4): "))
            if stanze<=0 or stanze>4: cprint("Numero di stanze non valido!","red")
            else:
                for k in locali.keys():
                    if locali[k]==stanze: tip[ind-1]=k
                corretto=True
        except: cprint("Numero non valido!","red")
    return tip
def modificapre(ind):
    corretto=False
    while not corretto:
        try:
            p=int(input("Quanto costa? "))
            if p<=0: cprint("Prezzo non valido!","red")
            else: corretto=True
        except: cprint("Numero non valido!","red")
    pre[ind-1]=p
    return pre
#programma principale
esci=False
while not esci:
    menu()
    scelta=input("Cosa scegli? ").strip().upper()
    if scelta=="1":
        str=chiedistr()
        tip=chieditipo()
        pre=chiediprezzo()
        cprint("Struttura registrata!","green")
        print()
    elif scelta=="2": visualizza()
    elif scelta=="3":
        visualizza()
        i=indice()
        str=modificastr(i)
        tip=modificatip(i)
        pre=modificapre(i)
        cprint("Struttura modificata!","green")
        print()
    elif scelta=="4":
        pass
    elif scelta=="F":
        print("Arrivederci!")
        esci=True