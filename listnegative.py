#find indexes of 0 or negative numbers from a list
l1 = [-2,4,0,0,9,-5,2]
for i,x in enumerate(l1):
    if x<=0:
        print(i)
print("Using normal for loop")
# will give error for duplicate values 
for j in l1:
    if j<=0:
        print(l1.index(j)) 
