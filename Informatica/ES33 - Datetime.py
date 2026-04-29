#Menù con vari tipi di giochi con random
from datetime import datetime
import random
scelta=""
v=0
p=0
while scelta != "x":
    print("1 - dadi")
    print("2 - dataora")
    print("x - uscita")
    print("Cosa vuoi fare? ",end="")
    scelta=input().strip().lower()
    if scelta=="1":
        r1=random.randint(1,6)
        r2=random.randint(1,6)
        print(f"Sono usciti {r1} e {r2}, ",end="")
        if r2<r1:
            print("fortunato! :D")
            v+=1
        else:
            print("hai perso :(")
            p+=1
        print(f"Hai {v*100/(v+p)}% vincite e {100*(1-v/(v+p))}% perdite")
    elif scelta=="2":
        print(datetime.now())
    elif scelta=="x":
        print("Sayonara!")
    else:
        print("L'opzione non rientra...")