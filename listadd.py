import numpy 
l1 = [[1,2,3],[4,5,6],[7,8,9]]
l2 = [[9,8,7],[6,5,4],[3,2,1]]
l3 = []

for i in range(len(l1)):
    l3.append([])
    for x,y in zip(l1[i],l2[i]):
        l3[i].append(x+y)
print(l3)

l3 = [[x+y for x,y in zip(l1[i],l2[i]) ] for i in range(len(l1))]
print(l3)
l4 = numpy.add(l1,l2)
print(l4)
