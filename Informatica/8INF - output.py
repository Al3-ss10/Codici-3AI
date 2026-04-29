#Formattazione output
numero=0.03
print(f"Percentuale di prova {numero:.0%}") #Percentuale con 0 decimali
prezzo=59.3968523925
print(f"Il prezzo è {prezzo:.2f}€") #Variabile con 2 decimali
s="McLaren"
print(f"Benvenuti a %s"%s) #Modo diverso per stringhe in output
print(f"L'universo è di {1.38*10**10} anni")
luce=299792458
print(f"La luce viaggia a {luce:e} m/s") #Notazione scientifica
num=int(input("Metti un numero: "))
print(f"Il numero {num} binario è {num:b}") #Decimale a binario
#Numero binario: metti 0b e poi il binario
print(f"Il numero {num:b} in decimale è {num:d}") #Decimale
print(f"Il numero {num} in esadecimale è {num:x}") #Esadecimale
print(f"Basi \u2088 \u2082 \u2090") #Pedici 8,2,a
x=10
y=20
print(f"{x} è maggiore di {y}? {x<y}") #True o False in base alla condizione
frase="Oggi è una bella giornata in 3AI"
print(f"{frase}")
t=-5.7
print(f"{t:=8}") #Lascia 8 spazi
n="Qualcuno"
print(f"Studente 3AI: {n:>5}") #Allineamento a destra
n="Gianpaolo"
print(f"Studente 3AI: {n:>5}")
animale="aquile"
print(f"La mia barca è piena di {animale}")
patatine=100
print(f"{patatine=}") #Stampa sia la variabile che il suo valore