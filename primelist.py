# list of prime numbers within given value:
 
a = int(input("enter lower bound:"))
b = int(input("enter higher bound:"))
l = []
check = True
for i in range(a,b+1): 
    for j in range(2,i):
        if i%j == 0:
            check = False
            break
    if not check:
        check = True
        continue

    l.append(i)

print(l)

