#dicionary sort
# 1: based on key 
# 2: based on value
# 3 :based on value length
dict1 = {
    1:'Python',
    4:'Java',
    3:'Ruby',
    2:'Scala'
}

#sorted bases on keys
keysort = sorted(dict1.keys())
d2 = {key:dict1[key] for key in keysort}
print(d2)
#sorted based on values
valsort = sorted(dict1.items(),key = lambda y:y[1])
d3 = {x[0]:x[1] for x in valsort}
print(d3)



#sort based on value length
lensort = sorted(dict1.items(),key=lambda z:len(z[1]))
d4 = {w[0]:w[1] for w in lensort}
print(d4)
