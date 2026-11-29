id= ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"]
#1
id2=set(id)
#2
print(id2)
#3
print(len(id2))
#4
if len(id) >= len(id2):
    print("la liste est plus")
#5
for c in id:
    for j in id2:
        if c == j:
            print(c)