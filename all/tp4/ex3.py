c = {"temperature": 37.2, "frequence_cardiaque": 78, "frequence_respiratoire": 16,
"saturation_oxygene": 98}
#1
print(c)
#2
print(c["temperature"])
#3
c["frequence_cardiaque"]=82
#4
c["pression_arterielle"]=0
#5
print(c)
#6
print(sum(c.values)/len(c.values))
#7
ls=[]
r=c.keys
ls.append(r)
