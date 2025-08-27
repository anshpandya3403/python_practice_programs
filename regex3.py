import re
regex = "^[AEIOUaeiou]*[a-z]$[ ]"
s = re.compile(regex)
f = open("sn1.txt","r")
l = f.readlines()
for i in l:
    print(re.findall(s,i))
f.close()