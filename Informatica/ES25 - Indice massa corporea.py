#Chiede un peso e un'altezza e calcola l'IMC della persona
p=int(input("Quanto pesi? (35-220): "))
if p<35 or p>220:
    print("Il peso non è compreso nell'intervallo...")
else:
    h=int(input("Quanto sei alto? (140-215): "))
    if h<140 or h>215:
        print("L'altezza non è compresa nell'intervallo...")
    else:
        IMC=(p*10000)/(h**2)
        if IMC<16:
            print(f"L'indice è {IMC}, sei sottopeso")
        elif 16<=IMC<=28:
            print(f"L'indice è {IMC}, sei normopeso")
        elif IMC>28:
            print(f"L'indice è {IMC}, sei sovrappeso")