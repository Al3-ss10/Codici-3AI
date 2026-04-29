import math
from Gravity import gravità
try:
    s=float(input("Quant è l'altezza da terra? (in metri) "))
    gr=gravità()
    t=math.sqrt(2*s/gr)
    print(f"Il tempo di caduta lì, a un'altezza di {s:.0f} metri, è {t:.3f} secondi")
except: print("Valore non valido!")