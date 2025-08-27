#convert string into ascii string
s = input("Enter a string to convert into ascii:")
a = ""
for i in s:
    a+=str(ord(i))
print(a)