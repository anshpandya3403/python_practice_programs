#print even lenght words from string
s = input("Enter string:")
x = s.split(" ")
a = [i for i in x if len(i)%2==0]
print(a)