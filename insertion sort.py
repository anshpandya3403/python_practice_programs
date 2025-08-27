
n = [6,5,4,3,2,1]
for i in range(1,len(n)):
    temp = n[i]
    j=i-1
    while n[j]>temp and j>=0:
        n[j+1],n[j] = n[j],n[j+1]
        j-=1
    n[j+1]=temp
print(n)