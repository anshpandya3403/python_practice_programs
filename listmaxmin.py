#find the smallest and greatest values of a list
l = eval(input())
max,min = l[0],l[0]

for i in l:
    if i>max:
        max = i
    else:
        pass
    if i<min:
        min = i
    else:
        pass

print(max)
print(min)




