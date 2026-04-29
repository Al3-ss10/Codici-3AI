part=0
partV=0
partP=0
r="si"
import random
fr=input("Vuoi giocare a morra cinese o a palline? ").lower()
if fr=="morra cinese":
    while r=="si":
        if fr=="morra cinese":
            com=random.randint(0,2)
            ut=input(f"Battimi a morra cinese!")
            ut=ut.strip().lower()
            if com==0 and ut=="sasso":
                print("Carta, hai perso!")
                partP+=1
            elif com==0 and ut=="forbice":
                print("Carta, hai vinto!")
                partV+=1
            elif com==1 and ut=="carta":
                print("Sasso, hai vinto!")
                partV+=1
            elif com==1 and ut=="forbice":
                print("Sasso, hai perso!")
                partP+=1
            elif com==2 and ut=="carta":
                print("Forbice, hai perso!")
                partP+=1
            elif com==2 and ut=="sasso":
                print("Forbice, hai vinto!")
                partV+=1
            else:
                print("Pareggio!")
            part+=1
            r=input(f"Hai giocato {part} partite, {partV} vinte e {partP} perse, vuoi continuare? ").lower()
    print("Va bene, a presto!")
elif fr=="palline":
    while r=="si":
        c=random.randint(0,2)
        ut=input("Abbiamo 30 palline, 10 rosse 10 verdi e 10 blu. Su che colore vuoi scommettere? ").lower()
        if c==0 and ut=="rosso": print("Rosso, hai vinto!"); partV+=1
        elif c==1 and ut=="verde": print("Verde, hai vinto!"); partV+=1
        elif c==2 and ut=="blu": print("Blu, hai vinto!"); partV+=1
        else:
            if c==0: print("Hai perso, era rosso!"); partP+=1
            elif c==1: print("Hai perso, era verde!"); partP+=1
            elif c==2: print("Hai perso, era blu!"); partP+=1
        part+=1
        r=input(f"Hai giocato {part} partite, {partV} vinte e {partP} perse, vuoi continuare? ").lower()
    print("Va bene, a presto!")
else:
    print("La tua risposta non entra tra le opzioni...")