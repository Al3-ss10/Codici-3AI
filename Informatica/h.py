import time
i=1
num=2
while i>0:
    l=[]
    for j in range(1,num+1):
        if num%j==0:
            l.append(j)
    if l==[1,num]:
        print(num)
    num+=1