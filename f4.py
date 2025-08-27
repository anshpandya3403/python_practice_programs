f = open("sample_text.txt","r")
l = f.readlines()
n = int(input("Enter the last number of lines to read"))
for i in range(1,n+1):
    print(l[-i])
