vtot=0
inf=[]
negozio = {"pane":{"prezzo": 1.50, "quantità": 10}, "latte":{"prezzo": 1.20, "quantità": 8}, "uova":{"prezzo": 0.30, "quantità": 4}, "burro":{"prezzo": 2.00, "quantità": 2}}
print("Nel negozio abbiamo: ")
for i in negozio.keys(): print(f"-{i}")
for i in negozio:
    q=negozio[i]["quantità"]
    p=negozio[i]["prezzo"]
    if q<5: inf.append(i)
    vtot+=q*p
print(f"Il valore totale è {vtot}€")
print(f"I prodotti con quantità inferiore a 5 sono:")
for i in inf: print(f"-{i}")
print("I prezzi con un aumento del 10% sono:")
for i in negozio:
    P=negozio[i]["prezzo"]*1.1
    print(f"-{P:.1f}")