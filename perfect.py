n=int(input("enter the number:"))
s=0
for x in range(1,n):
    if n%x==0:
        s+=x

if s==n:
    print("perfect")
else:
    print("Not perfect")