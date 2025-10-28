import cmath
a = 5
b = 6
c = 7
x = (-b + cmath.sqrt(b**2 - (4*a*c))) / (2 * a)
y=(-b - cmath.sqrt(b**2 - (4*a*c))) / (2 * a)
print(f"{x}     ,   {y}")