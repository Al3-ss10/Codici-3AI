#Validazione di un oggetto (nome, codice, prezzo, peso)
errore=False
nome=(input("Come si chiama l'oggetto? (3-15 caratteri)"))
if len(nome)<3 or len(nome)>15 or not nome.isalpha():
    errore=True
    print("L'oggetto non può avere numeri o caratteri speciali")
else:
    print("Inserisci un codice (1 maiuscola, 2 numeri, 3 minuscole)")
    a=input()
    if a!=a.upper():
        print("Il primo carattere non è maiuscolo")
    else:
        c1=input()
        c2=input()
        if not(c1.isdecimal()) or not(c2.isdecimal()):
            print("Qualche cifra non è decimale")
        else:
            m1=input()
            m2=input()
            m3=input()
            if m1!=m1.lower() or m2!=m2.lower() or m3!=m3.lower():
                print("Qualche carattere non è minuscolo...")
            else:
                pr=float(input("Quanto costa? "))
                if pr<0.05 or pr>12.50:
                    print("Prezzo troppo alto o troppo basso")
                else:
                    peso=float(input("Quanto pesa? "))
                    if peso>3000:
                        print("Pesa troppo...")
                    elif peso<=0:
                        print("Il peso deve essere positivo")
                    else:
                        print("Tutto valido!")
                        if peso<250:
                            print(f"Tutto valido! Pesa meno di 250g, quindi costerà {pr+pr*0.03}€")