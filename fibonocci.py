n=int(input("enter the number"))
a=0
b=1
if n==0 or n==1:
    print(1)
else:
    print(a)
    print(b)
    for x in range(2,n+1):
        c=a+b
        print(c)
        a=b
        b=c