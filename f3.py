f1 = open("sample_text.txt","r")
l = f1.readlines()
f1.close()
f2 = open("copied.txt","w")
for i in l:
    f2.write(i)

f2.close()