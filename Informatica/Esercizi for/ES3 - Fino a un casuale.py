import random
r=random.randint(5,10)
if r==10: print(r)
else:
    while r != 10:
        r=random.randint(5,10)
        print(r)