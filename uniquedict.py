#unique values of dictionaries
d1 = eval(input())
l1 = []
for i in d1.values():
    for j in i:
        if j in l1:
            continue
        else:
            l1.append(j)
print(l1)