#create python program to remove even numbers from list
l1 = [2,2,4,5,7,6,10]
l2 = [] # empty list to store odd numbers

l2 = [x for x in l1 if x%2==1]
print(l2)