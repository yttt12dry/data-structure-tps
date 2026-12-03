#1
lst=[72,75,80,78,85,90,76,82]
#3
lst.sort()
print(lst)
#4
lst.reverse()
print(lst)
#5
i=0
for c in lst:
    if c==80:
        i=i+1
print(i)
#6
for c in lst:
    if c==90:
        print("la frequence 90 est dans la liste")
    else:
        print("la frequence 90 n'est pas dans la liste")
#7
lst_1=[]
for c in lst:
    if c>=80:
        lst_1.append(c)
print(lst_1)
#8
print("la moyenne des frequences est:",sum(lst)/len(lst))