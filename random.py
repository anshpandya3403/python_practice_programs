import random
s1 = "abcdefghijklmnopqrstuvwxyz"
s3 =""
s2 = input().lower()
while s3!=s2:
    s3 =""
    for i in range(len(s2)):
        s3+=random.choice(s1)
    print(s3)
print(f"strings matched {s2}:{s3}")
