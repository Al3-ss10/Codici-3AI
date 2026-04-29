import random
com=random.randint(0,2)
ut=input("Battimi a morra cinese! ")
ut=ut.strip()
ut=ut.lower()
if com==0 and ut=="sasso":
    print("Carta, hai perso")
elif com==0 and ut=="forbice":
    print("Carta, hai vinto!")
elif com==1 and ut=="carta":
    print("Sasso, hai vinto!")
elif com==1 and ut=="forbice":
    print("Sasso, hai perso!")
elif com==2 and ut=="carta":
    print("Forbice, hai perso!")
elif com==2 and ut=="sasso":
    print("Forbice, hai vinto!")
else:
    print("Pareggio!")