f = open("sample_text.txt","r")
l = f.readlines()
n = int(input("Enter the length of words"))
count = 0
for i in l:
    for x in i.split(" ") :
        if len(x) == n and x.isalpha():
            print(x)
            count+=1
        else:
            pass
print(count)