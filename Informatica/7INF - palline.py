import random
b=7
v=4
r=2
pal=b+v+r
estratto=random.randint(1,pal)
print(f"blu: {b/pal:.0%}")
print(f"verdi: {v/pal:.0%}")
print(f"rosse: {r/pal:.0%}")
c=input("Quale colore? (R,V,B) ")
c=c.strip()
c=c.lower()
if c!= "blu" and c!= "verde" and c!="rosso":
    print("Devi scegliere tra rosso, verde o blu...")
else:
    if c=="blu" and estratto<=b:
        print("La pallina è blu, hai vinto :D!")
    elif c=="verde" and estratto>b and estratto<=b+v:
        print("La pallina è verde, hai vinto :D!")
    elif c=="rosso" and estratto>b+v and estratto<=pal:
        print("La pallina è rossa, hai vinto :D!")
    else:
        print("Hai perso, è uscito "+str(estratto))