# Étape 5 - Historique et statistiques
#
# 1. La somme de la liste donne directement la variation du solde.
# 2. Un accumulateur total, qui commence à 0.
# 3. Avec 0, le maximum d'une liste toute négative serait faux (0 n'y est pas).
#    La valeur toujours correcte est le premier élément de la liste.
#    Ici on utilise None : "aucun dépôt trouvé pour l'instant".
# 4. On compte les valeurs < 0, moyenne = total retiré / nombre de retraits.
# 5. Afficher "Aucune opération". Sans test, la division de la moyenne planterait.
# 6. historique[-3:]

historique = [200, -50, -100, 300, -20]   # tester aussi [-10, -40] et []

if len(historique) == 0:
    print("Aucune opération")
else:
    for i in range(len(historique)):
        print(f"{i + 1}. {historique[i]:+} €")

    total = 0
    depot_max = None
    retrait_max = None
    nb_retraits = 0
    total_retire = 0
    for op in historique:
        total = total + op
        if op > 0:
            if depot_max is None or op > depot_max:
                depot_max = op
        else:
            nb_retraits = nb_retraits + 1
            total_retire = total_retire - op
            if retrait_max is None or -op > retrait_max:
                retrait_max = -op

    print(f"Total : {total:+} €")
    if depot_max is None:
        print("Plus gros dépôt : aucun")
    else:
        print(f"Plus gros dépôt : {depot_max} €")
    if nb_retraits == 0:
        print("Aucun retrait")
    else:
        print(f"Plus gros retrait : {retrait_max} €")
        print(f"Retraits : {nb_retraits}, moyenne : {total_retire / nb_retraits:.2f} €")

    print("3 dernières :", historique[-3:])
