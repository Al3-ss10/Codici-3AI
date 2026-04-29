import requests, json
from termcolor import cprint
def mostra():
    link=requests.get("https://fakeapi.net/products/categories")
    if link.status_code != 200: cprint("Errore nel contatto!","red")
    else:
        cat=json.loads(link.text)
        print("Abbiamo:")
        i=0
        for c in cat:
            print(f"{i+1} - {c.title()}")
            i+=1
        print("Premi Z per uscire dal programma!")
def scelta():
    link=requests.get("https://fakeapi.net/products/categories")
    corretto=False
    while not corretto:
        sc=input("Quale categoria vuoi visualizzare? ").strip().lower()
        if sc not in json.loads(link.text) and sc != "z": cprint("Opzione non trovata!","red")
        else:
            corretto=True
            return sc
def mostraprodotti(sc):
    link=requests.get(f"https://fakeapi.net/products/category/{sc}")
    if link.status_code != 200: cprint("Errore nel contatto!","red")
    else:
        cat=json.loads(link.text)
        for i in range(len(cat["data"])): print(f"ID {cat["data"][i]["id"]}, {cat["data"][i]["title"]}, {cat["data"][i]["price"]}€")
def scelta_visione():
    corretto=False
    while not corretto:
        sc=input("Vuoi vedere i dettagli di un prodotto (D) oppure tornare all'inizio? (T) ").strip().upper()
        if sc not in ("D","T"): cprint("Opzione non valida!","red")
        else:
            corretto=True
            if sc=="D": return True
            elif sc=="T": return False
def dettagli(sc):
    link=requests.get(f"https://fakeapi.net/products/category/{sc}")
    cat=json.loads(link.text)
    esci_dett=False
    while not esci_dett:
        indice=0
        corretto=False
        while not corretto:
            prod=input("Di quale prodotto vuoi vedere più dettagli? ").strip().title()
            trovato=False
            for i in range(len(cat["data"])):
                if prod in cat["data"][i]["title"]:
                    trovato=True
                    indice=i
            if trovato==False: cprint("Prodotto non trovato!","red")
            else: corretto=True
        print(f"ID: {cat["data"][indice]["id"]}")
        print(f"Nome: {cat["data"][indice]["title"]}")
        print(f"Prezzo: {cat["data"][indice]["price"]}€")
        print(f"Descrizione: {cat["data"][indice]["id"]}")
        print(f"Categoria: {cat["data"][indice]["category"].title()}")
        print(f"Marca: {cat["data"][indice]["brand"]}")
        print(f"Disponibili: {cat["data"][indice]["stock"]}")
        print(f"{cat["data"][indice]["rating"]["rate"]}⭐/5, {cat["data"][indice]["rating"]["count"]} recensioni")
        corretto=False
        while not corretto:
            ancora=input("Vuoi vedere in dettaglio altri prodotti? (y/n) ").strip().lower()
            if ancora not in ("y","n"): cprint("Opzione non valida!","red")
            else:
                if ancora=="y": corretto=True
                elif ancora=="n":
                    corretto=True
                    esci_dett=True
#programma principale
esci=False
while not esci:
    mostra()
    opzione=scelta()
    if opzione=="z":
        print("Arrivederci!")
        esci=True
    else:
        mostraprodotti(opzione)
        scel=scelta_visione()
        if scel==True:
            dettagli(opzione)