#Programma con menù con seguenti funzionalità:
#Inserire i millimetri di neve (float), rileviamo quanta neve è caduta nel tempo
#Se ci sono almeno 3 misure consecutive >2, scrivo "allerta neve"
#Si finisce quando decide l'utente
from termcolor import cprint
m=[]
c=[]
i=0
Esci=False
esci=False
while not esci:
    cprint("1 - Campionamenti","cyan")
    cprint("2 - Statistiche","yellow")
    sc=input("Cosa vuoi fare? ")
    if sc=="1":
        C=int(input("Quanti campionamenti hai fatto? "))
        for j in range(1,C+1): c.append(j)
        while C>=1 and not Esci:
            try:
                M=float(input("Quanti millimetri di neve sono caduti? "))
                m.append(M)
                if i==0 or M<min: min=M
                if i==0 or M>max: max=M
                i+=1
                C-=1
            except:
                print("Input non valido...")
                Esci=True
        print(m)
        print(c)
    elif sc=="2":
        print(f"Hai fatto {i} campionamenti!")
        cprint(f"Il più basso livello di neve è di {min}mm","")
        cprint(f"Il più alto livello di neve è di {max}mm","")
    else:
        cprint("Input non valido...","red")
        esci=True