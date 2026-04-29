#dizionari: informazioni catalogate attraverso una chiave
#non ci si basa sulla posizione ma sulla chiave (etichetta) che permette l'accesso diretto
dati={"conad":123,"esselunga":200,"unes":103,"ginesi":95,"coop":98} #chiave:valore
print(dati)
print(dati["unes"]) #stampa il valore associato alla chiave (case sensitive)
dati["unes"]=dati["unes"]+10 #il += non funziona
print(dati["unes"]) #KeyError se cerco la chiave ma non c'è
dati["itis"]=503 #aggiunge una chiave inesistente ai dati, la crea
print(dati)
dati["itis"]="buon anno" #python è dinamico, a runtime cambia il contenuto della variabile indipendentemente dal tipo
print(dati) #dato[stringa] = numero -> errore
dati["esselunga"]=[1300,1800,1250,1125]
print(dati) #anche se c'è una lista sostituisce
clienti=dati["esselunga"][2] #terzo valore in esselunga
print(f"Nella terza sede di esselunga ci sono {clienti} clienti")
for key in sorted(dati.keys()): print(key) #stampa le chiavi una alla volta, sorted() lo fa in ordine alfabetico
dati.pop("coop") #elimina la chiave e il suo valore
print(dati)
if "esselunga" in dati.keys(): print("h") #controlla se c'è una chiave
else: print("Errore!")