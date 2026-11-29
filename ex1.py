ls=[36.8,37.1,37.5,38.2,37.9,37.4]
print(ls)
print(ls[0])
print(ls[5])
print(ls[2])
ls.append(37.2)
print(ls)
ls.insert(1,37.0)
print(ls)
ls.pop(3)
print(len(ls))
r=sum(ls)/len(ls)
print(r)
print(max(ls))
print(min(ls))
for c in ls:
    if c>37.5:
        print(c)
