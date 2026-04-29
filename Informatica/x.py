x=[];y=[]
j=0;jmax=0;Nmax=0;media=0
h=input("Scegli: numero massimo (N) o iterazioni massime (J)? ")
if h not in ("N","J"): print("Input non valido...")
else:
    X=int(input("Fino a quanto continuo l'operazione? "))
    print("Lavori in corso...")
    for i in range(1,X+1):
        x.append(i)
        t1=i
        t2=i
        while i>1:
            if i%2==0: i=i/2
            else: i=3*i+1
            j+=1
            if i>Nmax:
                Nmax=i
                nNmax=t2
        media+=j
        if j>jmax:
            jmax=j
            nmax=t1
        j=0
        if h=="N": y.append(Nmax)
        elif h=="J": y.append(jmax)
    media/=X
    print("Fatto!")
    print(f"Più iterazioni: {jmax} al n.{nmax}")
    print(f"Numero più alto: {Nmax:.0f} al n.{nNmax}")
    print(f"Media del numero di iterazioni: {media}")