s1 = input("Enter string One:")
s2 = input("Enter string two:")
a = s1.split(" ")
if len(a) ==1:
    for i in a[0]:
        if i in s2:
            print(i)
else:
    for i in a:
        if i in s2:
            print(i)


