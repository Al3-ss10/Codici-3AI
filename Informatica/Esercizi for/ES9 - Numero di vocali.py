countA=0
countE=0
countI=0
countO=0
countU=0
fr=input("Inserisci una frase: ")
fr=fr.lower()
for i in range(len(fr)):
    if fr[i]=="a" or fr[i]=="à":
        countA+=1
    elif fr[i]=="e" or fr[i]=="è" or fr[i]=="é":
        countE+=1
    elif fr[i]=="i" or fr[i]=="ì":
        countI+=1
    elif fr[i]=="o" or fr[i]=="ò":
        countO+=1
    elif fr[i]=="u" or fr[i]=="ù":
        countU+=1
print(f"Ci sono {countA} A, {countE} E, {countI} I, {countO} O e {countU} U")