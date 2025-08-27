d = {}
f = open("sample_text.txt","r")
l = f.readlines()
for i in l:
    for x in i.split(" ") :
        x = x.lower()
        if x.isalpha() and x not in d:
            d[x] = 1
        elif x.isalpha():
            d[x]+=1
print(d)
