#swap elements in a list
import random
l = []
for i in range(10):
    l.append(random.randrange(1,100))
print("The list is \n {}".format(l))
e1 = int(input("Enter index of number to swap:"))
e2 = int(input("Enter index of number to swap:"))
t = l[e1]
l[e1] = l[e2]
l[e2] = t
print("swapped list is {}".format(l))


