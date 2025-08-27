s1 = input("Enter string One:")
s2 = input("Enter string two:")
a = s1.split(" ")
b = s2.split(" ")
if len(a) ==1 and len(b)==1:
    for i in a[0]:
        if i in b:
            print(i)
else:
    for i in a:
        if i in b:
            print(i)


