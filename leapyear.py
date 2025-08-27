#check leap year
y = int(input("Enter the year:"))
if y%4 == 0 and y%100!=0:
    print("Its a leap year but not century")
elif y%4 == 0 and y%100==0:
    if y%400 == 0:
        print("Its a leap year and century")
    else:
        print("Not a leap year but a century")
else:
    print("Not a leap year or century")



