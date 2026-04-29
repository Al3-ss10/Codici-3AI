#Sceglie tra diversi giochi con variabili casuali
import random
mod=input("Che modalità vuoi giocare? Tiro con 1 o 2 dadi o palline! (1-2-3): ")
mod=mod.strip()
if mod=="1":
    dado=random.randint(1,6)
    n=int(input("Indovina il numero del dado! "))
    if 1<=n<=6 and n==dado:
        print("Hai indovinato!")
    elif n<1 or n>6:
        print("Il numero deve essere tra 1 e 6...")
    else:
        print("Ritenta, sarai più fortunato! Comunque era",dado)
elif mod=="2":
    d1=random.randint(1,6)
    d2=random.randint(1,6)
    n=int(input("Indovina la somma dei due dadi! (2-12) "))
    if 2<=n<=12 and n==d1+d2:
        print(f"Hai indovinato! I dadi davano {d1} e {d2}")
    elif n<2 or n>12:
        print("La somma deve essere tra 2 e 12...")
    else:
        print(f"I dadi davano {d1} e {d2}, quindi la somma era {d1+d2}")
elif mod=="3":
    n=random.randint(1,13)
    c=input("Indovina il colore della palla! (1-7=blu, 8-11=verde, 12-13=rosso) ")
    c=c.lower()
    if 1<=n<=7 and c=="blu":
        print(f"Hai indovinato! La palla era la {n}")
    elif 8<=n<=11 and c=="verde":
        print(f"Hai indovinato! La palla era la {n}")
    elif 12<=n<=13 and c=="rosso":
        print(f"Hai indovinato! La palla era la {n}")
    else:
        print(f"Hai sbagliato colore... la palla era la {n}")
else:
    print("Devi scegliere tra una delle 3 attività!")
