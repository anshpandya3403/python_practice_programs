#show column of matrix:
m = [[9,8],
    [7,6],
    [5,4]]
#n = int(input("Enter column no:")):
print([[m[i][n] for i in range(len(m))]for n in range(len(m[0]))]) 