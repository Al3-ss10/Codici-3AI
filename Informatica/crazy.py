from termcolor import cprint
def menu_e_scelta(): #stampa il menu e prende in input la scelta dell'utente
    print("------------------------")
    print("1 - Aggiungi")
    print("2 - Visualizza")
    print("3 - Modifica")
    print("4 - Elimina")
    print("Q - Esci dal programma")
    print("------------------------")
    corretto=False
    while not corretto:
        scelta=input("Cosa scegli? ").strip().upper()
        if scelta not in ("1","2","3","4","Q"): cprint("Scelta non valida!","red")
        else:
            corretto=True
            return scelta
def trova_chiave(diz,val): #dato un valore in un dizionario trova la chiave corrispondente
    for i in diz.keys():
        if diz[i]==val: return i
def visualizza(diz): #stampa l'elenco in ordine del contenuto del dizionario
    i=0
    for k,v in diz:
        print(f"{i+1}. {k} - {v}")
        i+=1