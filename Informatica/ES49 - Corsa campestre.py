#archivio dei risultati della corsa campestre
#atleta: codice univoco (es. BGXXX), valori: nome/cognome,anno di nascita,tempo(s)
from termcolor import cprint
atleti={}
codici=[]
esci=False
while not esci:
    print("Corsa campestre!")
    print("1 - Aggiungi/rimuovi un atleta")
    print("2 - Modifica il tempo in cui ha corso")
    print("0 - Esci")
    try: 
        scelta=int(input("Cosa scegli? "))
        if scelta<0 or scelta>2: cprint("Opzione minore di 0! Dev'essere maggiore","red")
    except: cprint("Opzione non valida!","red")
    if scelta not in (0,1,2): cprint("Opzione non valida!","red")
    elif scelta==1:
        h=False
        while not h:
            nome=input("Inserisci nome e cognome dell'atleta: ").strip().title()
            if nome.replace(" ","").isalpha(): h=True
            else: cprint("Nome non valido!","red")
        h=False
        while not h:
            cod=input("Inserisci il suo codice univoco (BGXXX): ").strip().title()
            if cod[0:2]=="BG" and cod[3:6].isdigit() and cod not in codici: h=True
            elif cod in codici: cprint("Questo codice è già in uso!","red")
            else: cprint("Codice non valido!","red")
        h=True
        while not h:
            try:
                t=int(input("Inserisci il tempo di corsa in secondi: "))
                if t<=0: cprint("Tempo non valido!","red")
            except: cprint("Tempo non valido!","red")