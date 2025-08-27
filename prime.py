# find if number is prime
n = int(input("Enter a number:"))
chck = False
for i in range(2,n):
    if n%i == 0:
        print("The number is not prime")
        chck = True
        break
if not chck:
    print("The number is prime")
