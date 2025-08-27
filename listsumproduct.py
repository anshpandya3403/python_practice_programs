# find sum and product of all elements in a list
import random
l = []
for i in range(10):
    l.append(random.randrange(1,100))
sum = 0
prod = 1
for i in l:
    sum+=i
    prod*=i

print( "sum : {} , product {}".format(sum,prod))