#python program for  times table
n = int(input("Enter number to find table of:"))
t = int(input("Enter the number of terms:"))
print("The table of {} is \n".format(n))
for i in range(1,t+1):
    print("{} X {} = {}".format(n,i,n*i))
    