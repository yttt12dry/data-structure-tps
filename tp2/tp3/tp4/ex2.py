eq = {"ECG001": "Fonctionnel","IRM001": "En maintenance","SCN001":
"Fonctionnel","ECH001": "Hors service"}
#1
print(eq)
#2
print(eq["IRM001"])
#3
eq[ "DEF001" ]="Fonctionnel"
#4
eq["ECH001"]="En maintenance"
#5
del(eq["SCN001"])
#6
s=0
for i in eq:
    if eq[i]=="Fonctionnel":
        print(i)
        s=s+1
#7
print(len(eq))
#8
print(s)