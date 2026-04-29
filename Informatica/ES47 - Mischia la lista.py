import random
l=[]
for i in range(10):
    n=input("Inserisci un nome: ")
    l.append(n)
random.shuffle(l)
print(l)
for i in range(3): print(l[i])