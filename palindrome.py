#python program to find if string is palindrome or not
s = input("Enter string to check:")
pal = s[::-1]
if pal == s:
    print("Palindrome")
else:
    print("Not Palindrome")

