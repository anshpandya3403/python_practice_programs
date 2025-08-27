s = input()
l = s.split(" ")
maxword = l[0]
max = l.count(l[0])
for i in l:
    c = l.count(i)
    if c>max:
        maxword = i
        max = c
print(maxword)