#factorial of fractional numbers
import math 
sq = "\u221A"
p = "\u03C0"
def ffact(n):
    if n == (1/2):
        
        return (1/2)*math.sqrt(math.pi)
    else:
        return n*(ffact(n-1))
print(ffact(5/2))