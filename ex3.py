#1
equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
print("Liste des équipements disponibles :")
#2
equip.append("Défibrillateur")
print(equip)
#3
equip.pop(2)
print(equip)
#4
for c in equip:
    if c=="ECG":
        print("L'équipement ECG est disponible")
#5
for c in equip:
    if len(c)>=8:
        print(c)
#6
print ("le nombre total d'équipements est:",len(equip))
#7
equip_new=equip.copy()
print(equip_new)
#8
print(equip_new,equip)