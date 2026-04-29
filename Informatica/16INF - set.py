#set = implementazione dell'insieme
#cosa succede se dichiaro 2 set (A,B) con gli stessi elementi in posizioni diverse?
#se aggiungo 2 volte lo stesso elemento in un insieme e poi lo stampo, quante volte compare?
#quando stampo un set vedo gli elementi nello stesso ordine in cui sono inseriti? (ordine diverso perchè se li mette dove vuole)
#posso fare unione di 2 set? intersezione? differenze?
#posso sapere se un elemento c'è o non c'è? e quanti elementi contiene?
#posso creare un set vuoto e poi aggiungere elementi?
sp={"a","b","c"}
jockey=set() #il set vuoto è così, se fai {} lo prende come un dizionario
luca={"c","a","b"}
krypto={"d","e","f"}
kira={"a","b","q"}
if sp==luca: print("h") #stampa h, sono uguali
sp.add("c") #aggiungi un elemento alla volta o dà errore
print(sp) #stampaun solo elemento
print(jockey) #si può dichiarare un insieme vuoto e si può stampare un insieme vuoto
jockey.add(45) #add è una procedura, fai prima la add e poi la print, non i due insieme
print(jockey) #lo stampa insieme alle virgolette vuote
#print(sp[1]) non funziona, non si può prendere un elemento specifico a meno che si trasformi in una lista
#unione
print(sp.union(krypto)) #stampa l'unione
#intersezione
print(sp.intersection(luca)) #stampa i valori in comune
print(luca.intersection(krypto)) #se non hanno elementi in comune stampa "set()"
#differenza
print(sp.difference(kira)) #stampa c perchè non è in comune
print(kira.difference(sp)) #stavolta stampa q, la difference() non è commutativa
print(sp.difference(luca)) #stampa "set()" perchè sono uguali
#se un elemento c'è
if "c" in sp: print(f"Il valore c'è :)")
else: print(f"Il valore non c'è :(")
#quanti elementi contiene
print(len(krypto))
#posso creare così un set i cui elementi sono lettere delle stringhe (prende anche gli spazi)
ins=input("Inserisci un nome: ").strip().lower()
print(set(ins))
#sottoinsiemi
if sp.issubset(luca): print("sottoinsieme") #se gli elementi in A sono anche in B
if luca.issuperset(sp): print("superpset") #se gli elementi di A sono tutti gli elementi di B