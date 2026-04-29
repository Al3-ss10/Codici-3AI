c=0
fr=input("Inserisci una frase: ").strip()
n=int(input("Dammi anche un numero con cui alternerò maiuscole e minuscole: "))
for i in range(0,len(fr),n):
    c+=1
    if c%2==1:
        M=fr[i:i+n].upper()
        print(M,end="")
    else:
        m=fr[i:i+n].lower()
        print(m,end="")