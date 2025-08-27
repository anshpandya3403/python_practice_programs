def vowel(l):
    if l in ["a","e","i","o","u","A","E","I","O","U"]:
        return False
    else:
        return True

s = input()
o = str(filter(vowel,s))
print(o)