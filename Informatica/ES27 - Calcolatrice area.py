#Chiede una figura di cui poi calcola l'area con i dati opportuni
fig=input("Di che figura vuoi calcolare l'area? (triangolo, rettangolo, cerchio): ")
fig=fig.lower()
fig=fig.strip()
if fig=="triangolo":
    tri=input("Ok, che tipo di triangolo è? ")
    tri=tri.lower()
    tri=tri.strip()
    if tri=="equilatero":
        lato=int(input("Ok, mi serve solo la misura del lato: "))
        h=((lato/2)**2+lato**2)**(1/2)
        A=(lato*h)/2
        print("L'area del triangolo è",A)
    elif tri=="isoscele":
        lato=int(input("Ok, mi servono la base e l'altezza: "))
        h=int(input())
        A=(lato*h)/2
        print("L'area è",A)
    elif tri=="scaleno":
        lato1=int(input("Ok, mi servono i 3 lati: "))
        lato2=int(input())
        lato3=int(input())
        p=(lato1+lato2+lato3)/2
        A=(p*(p-lato1)*(p-lato2)*(p-lato3))**(1/2)
        print("L'area è",A)
    else:
        print("Forse hai sbagliato a scrivere il nome...") 
elif fig=="rettangolo":
    lato=int(input("Ok, mi servono la base e l'altezza: "))
    h=int(input())
    A=(lato*h)/2
    print("L'area è",A)
elif fig=="cerchio":
    r=int(input("Ok, mi serve il raggio: "))
    A=3.14159265358979323*r**2
    print("L'area è",A)
else:
    print("La tua figura non è stata trovata...")