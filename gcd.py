def comp_gcd(a,b):

    while b != 0 :
        a,b=b,a%b
    return a
a = int(input("enter the number1:"))
b = int(input("enter the number2:"))
print( "gcd is",comp_gcd(a,b))