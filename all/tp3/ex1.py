a= {"P001", "P002", "P003", "P004", "P005"}
b= {"P003", "P004", "P006", "P007"}
#1
print(a)
#2
print(b)
#3
for c in a:
    for j in b:
        if c == j:
            print(j)
#4
ls=[]
print(a.difference(b))

#5
print(b.difference(a))
#6
ls.append(a.difference(b))
ls.append(b.difference(a))
print(ls)

