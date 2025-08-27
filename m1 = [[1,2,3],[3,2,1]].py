m1 = [[1,2,3],[4,5,6]]
m2 = [[6,2,1],[1,2,3]]
m3 = []

for i in range(len(m1)):
    l = []
    for j in range(len(m1[0])):
       s = m1[i][j] + m2[i][j]
       l.append(s)
    m3.append(l)
print(m3) 
m3 = [[m1[i][j] + m2[i][j] for j in range(len(m1[0]))] for i in range(len(m1))]
print(m3)