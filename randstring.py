#write a python program to generate a string 
from itertools import permutations
import random
import string
str1 = string.ascii_lowercase
str2 = string.ascii_uppercase
str3 = string.digits
str4 = str1 + str2 + str3
t =input("Enter string:")
ti = int(input("Enter lenght:"))
state = True

while state:
    s5 =""
    for i in range(ti):
        s5 += random.choice(str4)
    if s5 == t:
        print(s5)
        state = False
    else:
        print(s5)

# while state:
#     for i in permutations(str4,ti):
#         if  == t:
#             print(i)
#             state = False
#         else:
#             print(i)

