num=int(input("Dimmi un numero intero positivo: "))
if(num>0):
    print("Test superato")
    print(num*4)
else:
    print("Test non superato")

c=input("Dimmi un colore: ")
if(num>0 and c=="giallo"):
    print("Sei il Colombelli")

soldi=float(input("Quanti soldi hai? "))
if (soldi>=3):
    print("Puoi comprare")
else:
    print("Non puoi comprare")
