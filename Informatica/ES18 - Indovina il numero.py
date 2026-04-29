#Genera un numero a caso che l'utente deve indovinare
import random
num=random.randint(1,10)
n=int(input("Indovina il numero! "))
if n==num:
   print("Hai indovinato! :D")  
else:
   print("Ritenta!")