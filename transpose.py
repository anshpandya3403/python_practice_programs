#transpose matrix
m1 = [[1,2,3]]
m2 = [[None for i in range(len(m1))] for j in range(len(m1[0]))]
print(m2)
m3 = [[None for i in range(len(m2[0]))] for j in range(len(m1))]
print(m3)
for i in range(len(m1)):
    for x in range(len(m1[0])):
        msum = 0
        for j in range(len(m1)):
            msum+= m1[i][j]*m2[j][x]
        m3[i][x] = msum
print(m3)