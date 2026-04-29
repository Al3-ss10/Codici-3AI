from termcolor import cprint
from random import choice
scu={"Porsche":244, "Bugatti":309, "Lamborghini":275, "Ferrari":455, "McLaren":478, "Koenigsegg":315, "Mercedes":279, "Aston Martin":217}
esci=False
while not esci:
    print("1 - Visualizza una scuderia")
    print("2 - Aggiorna punteggio scuderia")
    print("3 - Aggiungi/rimuovi scuderia")
    print("4 - Visualizza tutte le scuderie")
    print("Z - esci")
    scelta=input("Cosa scegli? ")
    print("")
    if scelta not in ("1","2","3","4","Z"): cprint("Errore!","red")
    elif scelta=="1":
        s=input("Che scuderia vuoi visualizzare? ").strip().title()
        if s not in scu.keys(): cprint("Scuderia non trovata!","red")
        else: cprint(f"La {s} ha {scu[s]} punti!","green")
    elif scelta=="2":
        s=input("Di quale scuderia vuoi aggiornare i punti? ").strip().title()
        if s not in scu.keys(): cprint("Scuderia non trovata!","red")
        else:
            try:
                p=int(input("E di quanti punti vuoi aggiornarla? "))
                if p<=0: cprint("Numero di punti non valido!","red")
                else:
                    scu[s]=scu[s]+p
                    cprint(f"La {s} è stata aggiornata di {p} punti! Ora è a {scu[s]} punti!","green")
            except: cprint("Aggiornamento non valido!","red")
    elif scelta=="3":
        s=input("Vuoi aggiungere (A) o rimuovere (R) una scuderia? ").strip().upper()
        if s not in ("A","R"): cprint("Scuderia non trovata!","red")
        else:
            if s=="A":
                Scuderia=input("Inserisci la nuova scuderia: ").strip().title()
                try:
                    Pscu=int(input("Inserisci i punti della squadra: "))
                    scu[Scuderia]=Pscu
                    cprint("Scuderia aggiunta!","green")
                except: cprint("Aggiunta non valida!","red")
            elif s=="R":
                Scuderia=input("Che scuderia vuoi eliminare? ").strip().title()
                if Scuderia not in scu: cprint("Scuderia non trovata!","red")
                else:
                    scu.pop(Scuderia)
                    cprint(f"La scuderia {Scuderia} è stata eliminata!","green")
    elif scelta=="4":
        print("Le scuderie sono:")
        for i in scu.keys(): print(f"{i} - {scu[i]} punti")
    elif scelta=="Z":
        print("Arrivederci!")
        esci=True
    print("")