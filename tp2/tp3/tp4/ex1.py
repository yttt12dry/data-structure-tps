a={"id": "P001","nom": "Ahmed","age": 25,"taille": 1.75,"poids": 70.5, "groupe_sanguin":
"O+"}
#1 
print(a)
#2
print(a["nom"])
#3
print(a["age"])
#4
print(a["groupe_sanguin"])
#5
a["poids"]=72.0
#6
a["sexe"]="M"
#7
del(a["taille"])
#8
print(a.keys)
#9
print(a.values)
#10 
for i in a:
    print(i)