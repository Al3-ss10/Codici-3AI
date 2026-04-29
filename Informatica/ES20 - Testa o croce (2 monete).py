import random
m1=random.randint(0,1)
m2=random.randint(0,1)
if m1==0:
    print("T")
else:
    print("C")
if m2==0:
    print("T")
else:
    print("C")
if m1==0 and m2==0:
    print("Vince testa!")
elif m1==1 and m2==1:
    print("Vince croce!")
else:
    print("Non vince nessuno...")