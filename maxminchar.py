#write python program to write maximum and mininum frequenct character 
s = input("Enter string:").lower()
chars = []
freq = []
used = []
ind = []
ind2 = []
for i in s:
    count = 0
    
    if i in used or i==" ":
        continue
    used.append(i)
    chars.append(i)
    for j in s:
        if j == i:
            count+=1
    freq.append(count)

max = 0
min = 100

for y,i in enumerate(freq):
    if i>max:
        ind = []
        print(i)
        max = i 
        ind.append(y)
        print(ind)
    elif i == max:
        ind.append(y)
        print(ind)
    else:
        pass
    
for x,j in enumerate(freq):
    if j<min:
        ind2 = []
        min = j
        ind2.append(x)
    elif j == min:
        ind2.append(x)
    else:
        pass

for w in ind:
    print("Max:"+chars[w])
for v in ind2:
    print("Min:"+chars[v])



