n=int(input("enter the number"))
r=0
while n > 0 :
    d=n%10
    print(d)
    r=r*10+d
    n=n//10
print(r)