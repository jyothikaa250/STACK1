x=int(input("enter the number:"))
y=x**2
lx=len(str(x))
pw=10**lx
check=y%pw
if x==check:
    print("Auto")
else:
    print("Not")