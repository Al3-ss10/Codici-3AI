#Chiede una frase e alterna caratteri maiuscoli o minuscoli
fr=input("Inserisci una frase: ")
fr=fr.strip()
for i in range(len(fr)):
    if i%2==0:
        print(fr[i].capitalize(),end="")
    else:
        print(fr[i].lower(),end="")