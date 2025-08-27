#solve quadratic equation
a = float(input("Enter the coefficient of X^2"))
b = float(input("Enter the coefficient of X"))
c = float(input("Enter the constant c"))

x1 = (-b + (b**2 -4*a*c)**0.5)/(2*a)
x2 = (-b - (b**2 -4*a*c)**0.5)/(2*a)
print("The roots are {} and {}".format(x1,x2))

