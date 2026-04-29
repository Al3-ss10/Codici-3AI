entra=True
l=[]
doppi=[]
try:
    for i in range(10):
        n=input("Inserisci una parola: ")
        l.append(n)
except:
    print("Input non valido...")
    entra=False
if entra:
    for a in range(10):
        for b in range(10):
            if l[a]==l[b] and a != b:
                doppi.append(l[a])
for i in range(int(len(doppi)/2)): print(doppi[i],end=" ")