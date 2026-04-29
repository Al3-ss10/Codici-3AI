giorni={"lunedi":1,"martedi":2,"mercoledi":3,"giovedi":4,"venerdi":5,"sabato":6,"domenica":7}
g=int(input("Inserisci un numero tra 1 e 7: "))
if g<=0: print("Scelta non valida!")
else:
    for key,i in giorni.items():
        if i==g: print(key)