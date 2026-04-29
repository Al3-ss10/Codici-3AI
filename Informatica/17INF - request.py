import requests #prendere qualcosa da servizi online
import json
def moneta():
    x=requests.get(f"https://open.er-api.com/v6/latest") #usa la riformattazione per ordinare il dizionario json
    if x.status_code != 200: print("Errore nel contatto!") #200 = è andato tutto bene
    else:
        try:
            m=input("Sigla prima valuta: ").strip().upper()
            n=input("Sigla seconda valuta: ").strip().upper()
            if m not in json.loads(x.text)["rates"] or n not in json.loads(x.text)["rates"]: print("Moneta non trovata!") #se non si trova nel dizionario
            else:
                tot=float(input(f"Quanti {m} vuoi convertire in {n}? "))
                x=requests.get(f"https://open.er-api.com/v6/latest/{m}")
                monete=json.loads(x.text) #carico il dizionario
                print(f"{tot} {m} valgono {float(monete["rates"][n])*tot} {n}")
        except: print("Numero di valuta da convertire non valido!")
moneta()