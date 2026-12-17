# Étape 4  Rendu des billets


coupures = [50, 20, 10]
stock = [2, 5, 20]
montant = int(input("Montant à retirer : "))
reste = montant
billets = []

for i in range(len(coupures)):
    nombre = reste // coupures[i]
    if nombre > stock[i]:      
        nombre = stock[i]
    reste = reste - nombre * coupures[i]
    billets.append(nombre)

if reste > 0:
    print("Retrait impossible")
else:
    total = 0
    for i in range(len(coupures)):
        stock[i] = stock[i] - billets[i]
        total = total + billets[i] * coupures[i]
        if billets[i] > 0:
            print(f"{billets[i]} x {coupures[i]} €")
    print("Vérification :", total == montant)

print("Stock :", stock)
