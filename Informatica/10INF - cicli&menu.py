#Temperature ed eccezioni
import datetime
import time
scelta=""
tM=0
conta=0
acc=0
max=0
min=0
print("1 - Inserisci temperatura")
print("2 - Visualizza media")
print("3 - Conteggi")
print("f - Fine programma")
while scelta != "f":
    scelta=input("Cosa vuoi fare? ")
    if scelta=="1":
        t=float(input("Quale temperatura vuoi inserire? "))
        if t>50: print("Bro ti stai sciogliendo")
        elif t<-30 and t>-89.2: print("Se vivi in Russia va bene")
        elif t<-89.2 and t>-273.15: print("Hai rotto un record mondiale")
        elif t<-273.15: print("Ritenta")
        acc+=t
        if conta==0:
            max=t
            min=t
        if max<t: max=t
        if min>t: min=t
        conta+=1
        tM=acc/conta
    elif scelta=="2":
        if conta==0: print("Non hai messo le temperature...")
        else:
            print(f"Hai messo {conta} temperature")
            print(f"La media delle temperature è {tM:.1f}")
    elif scelta=="3":
        if conta==0: print("Non hai messo le temperature...")
        else: print(f"Sono state inserite {conta} temperature")
        print(f"Minimo: {min:.1f}°C🥶 Massimo: {max:.1f}°C🥵")
    elif scelta=="ver":
        print("Ciao utente, sembra che hai trovato il mio easter egg.")
        time.sleep(5)
        print(f"Ora è il {datetime.datetime.now()}")
        time.sleep(4)
        print("Ci tenevo a farti sapere che...")
        time.sleep(6)
        print("Ho messo un virus nel tuo computer.")
        time.sleep(2)
        print("Sei fottuto.")
        scelta=="f"