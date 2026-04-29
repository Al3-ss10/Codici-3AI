#programma automatico che permette di ottenere il valore attuale dell'euro e generare in automatico una pagina HTML indicando il rapporto con il dollaro, la sterlina, lo yuan (CNY) e lo yen (JPY)
import datetime, os, requests, json
"""x=requests.get("https://open.er-api.com/v6/latest/EUR")
if x.status_code != 200: print("Errore nel contatto!")
else:
    diz=json.loads(x.text)
    doll=diz["rates"]["USD"]
    ster=diz["rates"]["GBP"]
    yuan=diz["rates"]["CNY"]
    yen=diz["rates"]["JPY"]
    print(doll,ster,yuan,yen)"""
if os.path.exists("risultati.html")==False:
    print("Manca il template...")
    quit()
f=open("risultati.html","r",encoding="utf8")
d=datetime.datetime.now()
fSize=os.fstat(f.fileno()).st_size
while f.tell()<fSize:
    r=f.readline()
    r=r.replace("{data}",d.strftime("%d-%m-%Y"))
    r=r.replace("{yuan}","0.055")
    print(r)