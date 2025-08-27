#remove nth character from string
s = input("Enter string:")
n = int(input("Enter index of character to remove"))
s = s[0:n] + s[n+1:]
print(s)