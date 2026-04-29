consonanti=0
fr=input("Inserisci una frase: ")
fr=fr.lower()
fr=fr.strip()
for i in range(len(fr)):
    if fr[i] != "a" and fr[i] != "e" and fr[i] != "i" and fr[i] != "o" and fr[i] != "u":
        consonanti+=1
print(f"Ci sono {consonanti} consonanti")