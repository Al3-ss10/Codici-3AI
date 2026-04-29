#Media di 3 voti (1-10): promosso o bocciato?
print("Che medie hai preso nelle 3 matierie?")
n1=float(input())
n2=float(input())
n3=float(input())
if 1<=n1<=10 and 1<=n2<=10 and 1<=n3<=10:
    media=(n2+n2+n3)/3
else:
    print("Una delle medie non è valida")
if media>=6:
    print(f"La media è {media}, sei promosso!")
else:
    print(f"La media è {media}, sei bocciato...")