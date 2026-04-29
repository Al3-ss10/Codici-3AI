#Chiede l'età all'utente e la accetta solo se l'utente è maggiorenne
print("Quanti anni hai? ",end="")
eta=int(input())
if eta>=18:
    print("Sei maggiorenne")
else:
    print("Non sei maggiorenne")