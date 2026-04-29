h=int(input("Inserisci un numero H: "))
if h>0:
    s=1
else: 
    s=-1
for i in range(0,h+s,s):
    print(i)