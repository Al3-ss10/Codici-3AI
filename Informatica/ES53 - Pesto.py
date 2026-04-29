def calcolaOlio(p):
    grammiOlio=2*p
    return grammiOlio
def calcolaPinoli(p):
    grammiPinoli=3*p
    return grammiPinoli
def calcolaBasilico(p):
    foglieBasilico=5*p
    return foglieBasilico
try:
    p=int(input("Inserisci i grammi di pesto che vuoi fare: "))
    olio=calcolaOlio(p)
    pinoli=calcolaPinoli(p)
    basilico=calcolaBasilico(p)
    print(f"Per {p} grammi di pesto servono {olio}g di olio, {pinoli} pinoli e {basilico} foglie di basilico")
except: print("Input non valido!")