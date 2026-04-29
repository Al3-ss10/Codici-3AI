fr=input("Inserisci una frase: ")
if fr.count(".")<2: 
    p=fr.replace(".","0")
else: print("Ci sono più di due punti...")
if fr.count(",")<2: 
    p=fr.replace(",","0")
else: print("Ci sono più di due virgole...")
if p.isdigit()==True: print(fr)
else: print("Ci sono lettere...")