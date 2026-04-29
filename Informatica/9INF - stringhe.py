#Funzioni stringhe
af="XSpesso ciò che è temporaneo diventa definitivoY"
print(af.replace(" ", "_")) #Sostituisce gli spazi con underscore
print(af.lower())
print(af.upper())
print(af.split())
print(f"La frase del giorno contiene {af.count("e")} E")
print(f"La frase del giorno è lunga {len(af)} caratteri")
print(af[2], af[0], af[47], af[-5])
print(af[0:4]) #Prende un pezzo di frase
print(af[43:48], af [-5:-1])
print(af[10]) #Prende tutto il resto 