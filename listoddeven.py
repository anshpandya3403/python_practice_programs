#find if elements in a list are even or odd
l1 = [1,2,3,4,5,6,7,8,9]
for i in l1:
    if i%2 ==0:
        print("{} is Even".format(i))
    else:
        print("{} is Odd".format(i))