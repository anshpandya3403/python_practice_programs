# find the largest amoong three numbers
a = float(input("Enter number one:"))
b = float(input("Enter number two:"))
c = float(input("Enter number three:"))
d = 0

if a>b:
    d = a
else:
    d = b
if c>d:
    d = c

print("The largest number is {}".format(d))