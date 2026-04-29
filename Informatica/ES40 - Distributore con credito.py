#Distributore automatico di caffè con credito
from termcolor import cprint
c=0
min=2
h=""
try: pr=float(input("Quanti soldi hai? "))
except: print("Input non valido...")
if pr<=0: print("Mi sa che non hai soldi...")
while h != "Z":
    cprint("A - Caffè 1.30€","red")
    cprint("B - Cappuccino 1.50€","yellow")
    cprint("C - Macchiato 1.40€","light_green")
    cprint("D - Ginseng 1.20€","green")
    cprint("E - Decaffeinato 1.30€","cyan")
    cprint("F - Lungo 1.40€","blue")
    cprint("G - Thè 1.20€","magenta")
    cprint("Z - fine acquisti","grey")
    sc=input("Cosa vuoi comprare? ").upper()
    if sc=="Z":
        print(f"Ok, arrivederci! Ti ridiamo i {pr}€ avanzati!")
        h="Z"
    elif sc.isalpha() and sc in ["A","B","C","D","E","F","G"]:
        if sc=="A":
            if c==0 or 1.3<min: 
                min=1.3
                amin="A"
            if c==0 or 1.3>max: 
                max=1.3
                amax="A"
            pr-=1.3
        elif sc=="B":
            if c==0 or 1.5<min: 
                min=1.5
                amin="B"
            if c==0 or 1.5>max: 
                max=1.5
                amax="B"
                pr-=1.5
        elif sc=="C":
            if c==0 or 1.4<min: 
                min=1.4
                amin="C"
            if c==0 or 1.4>max: 
                max=1.4
                amax="C"
            pr-=1.4
        elif sc=="D":
            if c==0 or 1.2<min: 
                min=1.2
                amin="D"
            if c==0 or 1.2>max: 
                max=1.2
                amax="D"
            pr-=1.2
        elif sc=="E":
            if c==0 or 1.3<min: 
                min=1.3
                amin="E"
            if c==0 or 1.3>max: 
                max=1.3
                amax="E"
            pr-=1.3
        elif sc=="F":
            if c==0 or 1.4<min: 
                min=1.4
                amin="F"
            if c==0 or 1.4>max: 
                max=1.4
                amax="F"
            pr-=1.4
        elif sc=="G":
            if c==0 or 1.2<min: 
                min=1.2
                amin="G"
            if c==0 or 1.2>max: 
                max=1.2
                amax="G"
            pr-=1.2
        c+=1
        print(f"Articolo erogato! Minimo: {amin} ({min}€); massimo: {amax} ({max}€)")
        if pr<1.2:
            print("Non hai più soldi...")
            h="Z"
        else: print(f"Ti rimangono {pr}€")
    else: print("L'input non rientra tra le opzioni...")