from termcolor import cprint
from random import randint
from time import sleep
nome1=input("Come si chiama il primo giocatore? Puoi anche mettere un nickname :) ")
nome2=input("Come si chiama il Secondo giocatore? Puoi anche mettere un nickname :) ")
cavalli={nome1:15,nome2:15}
dadi=["⚀","⚁","⚂","⚃","⚄","⚅"]
gameOver=False
while not gameOver:
    cprint(f"Cavalieri {nome1}: ","blue",end="")
    for i in range(cavalli[nome1]): cprint("♘","blue",end="")
    print("")
    cprint(f"Cavalieri {nome2}: ","red",end="")
    for i in range(cavalli[nome2]): cprint("♘","red",end="")
    print("")
    sleep(1)
    d1=randint(1,6)
    cprint(f"{nome1}: {dadi[d1-1]}","blue")
    d2=randint(1,6)
    cprint(f"{nome2}: {dadi[d2-1]}","red")
    sleep(1)
    tiro=False
    while not tiro:
        if d1>d2:
            cprint(f"{nome2} perde {d1-d2} cavalli!","red")
            cavalli[nome2]=cavalli[nome2]-(d1-d2)
            tiro=True
        elif d1<d2:
            cprint(f"{nome1} perde {d2-d1} cavalli!","red")
            cavalli[nome1]=cavalli[nome1]-(d2-d1)
            tiro=True
        elif d1==d2:
            cprint("Pareggio!")
            d1=randint(1,6)
            cprint(f"{nome1}: {dadi[d1-1]}","blue")
            d2=randint(1,6)
            cprint(f"{nome2}: {dadi[d2-1]}","red")
        sleep(1)
    if cavalli[nome1]==0:
        cprint(f"{nome2} vince!","green")
        gameOver=True
    elif cavalli[nome2]==0:
        cprint(f"{nome1} vince!","green")
        gameOver=True