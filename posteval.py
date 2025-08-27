s = input()
arr = []
for i in s:
    if i.isdigit():
        arr.append(i)
    elif i in ["+","*","/","-"]:
        x=arr.pop()
        y=arr.pop()
        ans = eval(f"{y}{i}{x}")
        arr.append(ans)
    elif i=="^":
        ans=eval(f"{y}**{x}")
        arr.append(ans)
print(arr[0])

    