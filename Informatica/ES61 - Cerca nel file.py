#in grado di ricevere 2 parametri in ingresso (nome del file da elaborare e il file contenente l'elenco delle parole da cercare), conta quante volte le trova nell'elenco da cercare e scrive il risultato in un file chiamato ris.txt
def apre():
    try:
        f=input("Quale file vuoi aprire? ")
        return f
    except FileNotFoundError: print("File non trovato!")
def chiede():
    l=[]
    print("Quali parole vuoi cercare? (vai a capo ad ogni parola, digita R alla fine)")
    print("Fai attenzione alle maiuscole!")
    esci=False
    while not esci:
        i=input().strip()
        if i=="r": esci=True
        else: l.append(i)
    return l
def cerca(f,l):
    t={}
    righe=f.read()
    for i in l:
        trova=righe.count(i)
        t[i]=trova
    return t
def scrive(t):
    f=open("File di testo/ris.txt",mode="w",encoding="utf8")
    for i in t.keys(): f.write(f"'{str(i)}' trovata {t[i]} volte\n")
#programma principale
FILE=apre()
file=open(f"File di testo/{FILE}",encoding="utf8")
parole=chiede()
trovati=cerca(file,parole)
scrive(trovati)