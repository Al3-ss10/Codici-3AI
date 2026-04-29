#Chiede 3 numeri e ne stampi il minore e la media
print("Forniscimi 3 numeri interi")
a=int(input())
b=int(input())
c=int(input())
if a<c and a<b:
    print(f"{a} è il minore")
elif b<a and b<c:
    print(f"{b} è il minore")
elif c<a and c<b:
    print(f"{c} è il minore")
media=(a+b+c)/3
print("La media dei 3 numeri è",media)