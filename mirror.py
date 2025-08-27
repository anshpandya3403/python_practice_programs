s1 = "abcdefghijklmnopqrstuvwxyz"
s2 = input().lower()
s3 =""
for i in s2:
    s3+=s1[25-s1.index(i)]
    
print(s3)
