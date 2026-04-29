fr=input("Inserisci una frase: ")
p=fr[0]
for i in range(1,len(fr)):
    if fr[i] != fr[i-1]:
        p+=fr[i]
print(p)