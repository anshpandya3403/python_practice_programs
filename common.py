s1 = input()
s2 = input()
l1 = s1.split(" ")
l2 = s2.split(" ")
common = []
if len(l1) <=1 and len(l2)<=1:
    for i in s1:
        if i in s2 and i not in common:
            common.append(i)
else:
    for i in l1:
        if i in l2 and i not in common:
            common.append(i)
print(common)

