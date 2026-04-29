#Scomposizione del tempo in ore e secondi
print("Quanti secondi sono passati? ",end="")
sec=int(input())
ore=sec/3600
oreApp=sec//3600
oreDec=ore-oreApp
Sec=oreDec*3600
print("Ci sono",oreApp,"ore e",Sec,"secondi")