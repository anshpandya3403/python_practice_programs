import random

n = int(input("Enter of numbers to input"))
a = []

for i in range(n):
    a.append(random.randrange(0,100))

b = [x**2 for x in a]
c = [x**2 for x in a if x%2 == 0]
print(a,b,c)