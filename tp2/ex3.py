#1
a1 = (72, 75, 78, 80)
a2 = (74, 76, 79, 82)
for c in a1:
    for j in a2:
        if j != c:
            print("les deux tuples sont differents")
        else :
                print("les deux tuples sont les meme")
#2
a3=a1+a2
print(a3)
#3
print(a1)
print(a2)
#4
q=sum(a1)/len(a1)
w=sum(a2)/len(a2)
print(q)
print(w)
#5
if q < w:
     print("la moyenne a1 ")
else :
     print("la moyenne a2 ")
