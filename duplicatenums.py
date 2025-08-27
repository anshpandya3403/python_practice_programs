#write python code to find prequency of duplicate numbers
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
    if count>1:
        print(f"{i}:{count}")
    count = 0