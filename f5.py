f = open("sample_text.txt","r")
l = f.readlines()
l1 = []
dup = []
for i in l:
    for x in i.split(" ") :
        l1.append(x)
f.close()
print(l1)
f1 = open("sample_text.txt","w")
for i in l1:
    if i.lower() in dup:
        continue
    else:
        f1.write(f"{i} ")
        if i != "\n":
            dup.append(i.lower())
f1.close()