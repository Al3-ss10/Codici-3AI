b=8 #per ordine, fare prima le funzioni e poi il programma
def minimo(a,b): #copri tutti i possibili percorsi in una funzione
    if a>=b: return b
    else: return a
#scope: ambito di visibilità della variabile (zona del programma in cui la variabile è visibile)
def incrementa(a): #variabile locale (alla funzione), nascono e muoiono con la funzione
    global b #b è globale, ma produce un effetto collaterale (indesiderato)
    a+=1
    print(a)
a=10 #questa a è diversa dalla a della funzione (variabile globale, sta nel programma principale)
print(a)
incrementa(a)
print(b)
print(a)
#python vede una variabile, prima guarda nello scope locale
#se la trova la usa, se no guarda nello scope globale
#se la trova la usa, se no guarda negli elementi built-in
#se la trova la usa, se no 404 (eccezione NameError)
#se fai "global b" in una funzione, la variabile diventa globale (non usarlo)