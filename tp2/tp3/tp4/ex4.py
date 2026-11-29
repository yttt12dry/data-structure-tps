p= { "P001": { "nom": "Ahmed", "age": 25, "temperature": 37.1 }, "P002": {
"nom": "Sara", "age": 30, "temperature": 36.8 }, "P003": { "nom": "Youssef",
"age": 40, "temperature": 37.5 }}
#1
print(p["P001"])
print(p["P002"])
print(p["P003"])
#2
print(p["P002"]["nom"])
#3
print(p["P003"]["temperature"])
#4
p["P004"]:{"nom":"Mohamed","age":18, "temperature":37.3}
#5
p["P001"]["age"]=27
#6
s=p["P001"]["temperature"]+p["P002"]["temperature"]+p["P003"]["temperature"]
print(s/len(p))
#7
for i in p:
    if p[i]["temperature"]>37.0:
        print(i)
#8
print(len(p))