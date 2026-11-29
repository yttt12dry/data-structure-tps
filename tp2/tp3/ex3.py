a= {"Python", "C", "SQL", "Git"}
b = {"Python", "Java", "SQL", "Linux"}
#1
ls=[]
for i in a:
    for j in b:
        if i==j:
            ls.append(i)
print(ls)
#2
q=a.difference(b)
print(q)
#3
w=b.difference(a)
print(w)
#4
ls.append(q)
ls.append(w)
print(ls)
#5
print(a.issuperset(b))
        