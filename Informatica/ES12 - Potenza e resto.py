#Calcola la potenza di due numeri interi e il resto della loro divisione
print("Quanto vale il primo numero? ",end="")
a=int(input())
print("E il secondo numero? ",end="")
b=int(input())
if a>b:
    p=a**b
    r=a%b
    print(str(a)+"^"+str(b),"fa",p,"e",str(a)+"/"+str(b),"dà resto",r)
else:
    print("Inserisci un primo numero maggiore del secondo la prossima volta")