#write a python program to count frequency of duplicate character from a string
s = input("Enter string:")
used = []

for i in s:
    count = 0
    if i in used or i==" ":
        continue
    used.append(i)
    for j in s:
        if j == i:
            count+=1
   
   