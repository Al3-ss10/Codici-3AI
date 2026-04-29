import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import math
x=[]; y=[]
j=0
jmax=0
Nmax=0
media=0
k=mpimg.imread("Screenshot 2024-06-18 202915.png")
X=int(input("Fino a quanto continuo l'operazione? "))
print("Lavori in corso...")
for i in range(1,X+1):
    x.append(i)
    t1=i
    t2=i
    while i>1:
        if i%2==0: i=i/2
        else: i=3*i+1
        j+=1
        if i>Nmax:
            Nmax=i
            nNmax=t2
    media+=j
    if j>jmax:
        jmax=j
        nmax=t1
    j=0
    y.append(Nmax)
media/=X
print("Fatto!")
print(f"Più iterazioni: {jmax} al n.{nmax}")
print(f"Numero più alto: {Nmax:.0f} al n.{nNmax}")
print(f"Media del numero di iterazioni: {media}")
plt.imshow(k,extent=[0,X+math.sqrt(X),0,Nmax+math.sqrt(Nmax)],aspect="auto")
plt.plot(x, y, color="yellow")
plt.grid(True)
plt.show()