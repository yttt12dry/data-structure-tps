a=[36.8, 37.2, 37.0, 36.9]
b=[37.1, 38.0, 37.5, 37.3]
#1
a.extend(b)
d=a.copy()
print(d)
#2
print(sum(d)/len(d))
#3
print(max(d))
#4
print(min(d))
#5
for c in d:
    if c>37.5:
        print(c)
#6
print(sorted(d))
