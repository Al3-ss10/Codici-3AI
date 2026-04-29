g=int(input("Inserisci un giorno: "))
m=input("Inserisci un mese: ").lower()
y=int(input("Inserisci un anno: "))
if g<=31:
    if m=="gennaio": M=1
    elif m=="febbraio": M=2
    elif m=="marzo": M=3
    elif m=="aprile": M=4
    elif m=="maggio": M=5
    elif m=="giugno": M=6
    elif m=="luglio": M=7
    elif m=="agosto": M=8
    elif m=="settembre": M=9
    elif m=="ottobre": M=10
    elif m=="novembre": M=11
    elif m=="dicembre": M=12
    else: print("Il mese non rientra tra le opzioni...")
    if y<=2025:
        print(f"La tua data in stile inglese è {y}/{M}/{g}")
else:
    print("Il numero non rientra nel giorno dei mesi...")