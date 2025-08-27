#write python program to count all ocurence of element in list
l1 = eval(input())
l2 = []
count = 0
for i in l1:
    
    if i in l2:
        continue
    l2.append(i)
    for j in l1:
        if i == j:
            count+=1
    print("{}:{}".format(i,count))
    count = 0



