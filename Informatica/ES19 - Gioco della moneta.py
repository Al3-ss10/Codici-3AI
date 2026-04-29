import random
m1=random.randint(0,1)
m2=random.randint(0,1)
m3=random.randint(0,1)
t=c=0
if m1==0:
    t=t+1
    print("T")
else:
    c=c+1
    print("C")
if m2==0:
    t=t+1
    print("T")
else:
    c=c+1
    print("C")
if m3==0:
    t=t+1
    print("T")
else:
    c=c+1
    print("C")
if t==2 and c==1:
    print("Sono uscite 2 teste e una croce!")
elif t==1 and c==2:
    print("Sono uscite 2 croci e una testa!")
elif t==3:
    print("Sono uscite 3 teste!")
elif c==3:
    print("Sono uscite 3 croci!")