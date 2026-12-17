# Étape 4 - Rendu des billets
#
# 1. 180 € : 3 billets de 50 (reste 30), 1 de 20 (reste 10), 1 de 10 (reste 0).
# 2. 180 // 50 = 3 (nombre de billets), 180 % 50 = 30 (reste à distribuer).
# 3. Du plus grand au plus petit pour utiliser le moins de billets.
#    Dans l'autre sens : 18 billets de 10.
# 4. POUR chaque billet : nombre <- reste // billet ; reste <- reste - nombre * billet
#    Trace pour 270 € :
#    billet | nombre | reste
#      50   |   5    |  20
#      20   |   1    |   0
#      10   |   0    |   0
# 5. Avec 50, 30, 20 et 60 € : on prend 50, il reste 10, échec.
#    La meilleure solution est 2 x 30. L'algorithme glouton ne trouve
#    pas toujours la solution.
# 6. Par le même index : coupures[i] et stock[i]. "for billet in coupures"
#    ne donne pas l'index.
# 7. Prendre ce qui reste : if nombre > stock[i]: nombre = stock[i]
# 8. Si reste > 0 à la fin, le retrait est impossible : on ne touche pas au stock.

coupures = [50, 20, 10]
stock = [2, 5, 20]
montant = int(input("Montant à retirer : "))
reste = montant
billets = []

for i in range(len(coupures)):
    nombre = reste // coupures[i]
    if nombre > stock[i]:       # pour un stock illimité, retirer ces 2 lignes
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
