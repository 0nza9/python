# Étape 7 - PyBank : recherche, tri et démo
#
# 1. Au pire n comparaisons, au mieux 1 (en s'arrêtant au premier trouvé).
# 2. Pour la première position, on peut s'arrêter : break est court, un drapeau
#    "trouve" dans un while rend la condition d'arrêt visible.
# 3. Ne pas s'arrêter et noter chaque position dans une liste.
# 4. Avec 5, 1, 4, 2 : 5<->1, 5<->4, 5<->2, puis 4<->2.
# 5. a, b = b, a
# 6. A la fin. Au maximum n - 1 passages.
# 7. Les derniers éléments sont déjà à leur place.
# 8. Pour garder l'ordre chronologique de l'historique.
# Bonus : sur une liste déjà triée, 1 passage au lieu de n - 1.

def somme(liste):
    total = 0
    for x in liste:
        total = total + x
    return total


def maximum(liste):
    resultat = liste[0]
    for x in liste:
        if x > resultat:
            resultat = x
    return resultat


def minimum(liste):
    resultat = liste[0]
    for x in liste:
        if x < resultat:
            resultat = x
    return resultat


def verifier_pin(code_attendu):
    essais = 0
    while essais < 3:
        if input("Code PIN : ") == code_attendu:
            return True
        essais = essais + 1
        print(f"Code faux, {3 - essais} essais restants")
    return False


def saisir_montant():
    texte = input("Montant : ")
    while not texte.isdigit():
        texte = input("Entrez un nombre : ")
    return int(texte)


def deposer(solde, montant):
    if montant <= 0:
        print("Erreur : montant invalide")
    elif montant > 2000:
        print("Erreur : plafond de dépôt dépassé")
    else:
        return solde + montant
    return solde


def retirer(solde, montant):
    if montant <= 0:
        print("Erreur : montant invalide")
    elif montant % 10 != 0:
        print("Erreur : pas un multiple de 10")
    elif montant > 500:
        print("Erreur : plafond de retrait dépassé")
    elif montant > solde:
        print("Erreur : solde insuffisant")
    else:
        return solde - montant
    return solde


def rendre_billets(montant, coupures, stock):
    reste = montant
    billets = []
    for i in range(len(coupures)):
        nombre = reste // coupures[i]
        if nombre > stock[i]:
            nombre = stock[i]
        reste = reste - nombre * coupures[i]
        billets.append(nombre)
    if reste > 0:
        return []
    return billets


def faire_depot(solde, historique):
    montant = saisir_montant()
    nouveau = deposer(solde, montant)
    if nouveau != solde:
        historique.append(montant)
    return nouveau


def faire_retrait(solde, historique, coupures, stock):
    montant = saisir_montant()
    nouveau = retirer(solde, montant)
    if nouveau == solde:
        return solde
    billets = rendre_billets(montant, coupures, stock)
    if billets == []:
        print("Retrait impossible : billets insuffisants")
        return solde
    for i in range(len(coupures)):
        stock[i] = stock[i] - billets[i]
        if billets[i] > 0:
            print(f"{billets[i]} x {coupures[i]} €")
    historique.append(-montant)
    return nouveau


def afficher_historique(historique):
    if len(historique) == 0:
        print("Aucune opération")
    for i in range(len(historique)):
        print(f"{i + 1}. {historique[i]:+} €")


def afficher_statistiques(historique):
    if len(historique) == 0:
        print("Aucune opération")
        return
    depots = []
    retraits = []
    for op in historique:
        if op > 0:
            depots.append(op)
        else:
            retraits.append(op)
    print(f"Total : {somme(historique):+} €")
    if len(depots) == 0:
        print("Plus gros dépôt : aucun")
    else:
        print(f"Plus gros dépôt : {maximum(depots)} €")
    if len(retraits) == 0:
        print("Aucun retrait")
    else:
        moyenne = -somme(retraits) / len(retraits)
        print(f"Plus gros retrait : {-minimum(retraits)} €")
        print(f"Retraits : {len(retraits)}, moyenne : {moyenne:.2f} €")
    print("3 dernières :", historique[-3:])


def rechercher(historique, montant):
    positions = []
    for i in range(len(historique)):
        if historique[i] == montant or historique[i] == -montant:
            positions.append(i + 1)
    return positions


def tri_bulles(liste):
    tab = liste.copy()
    n = len(tab)
    for i in range(n - 1):
        echange = False
        for j in range(n - 1 - i):
            if tab[j] > tab[j + 1]:
                tab[j], tab[j + 1] = tab[j + 1], tab[j]
                echange = True
        if not echange:
            break
    return tab


def afficher_menu():
    print("1. Solde  2. Dépôt  3. Retrait  4. Historique  5. Statistiques  6. Rechercher  7. Historique trié  0. Quitter")


def main():
    solde = 350
    historique = []
    coupures = [50, 20, 10]
    stock = [2, 5, 20]
    if not verifier_pin("1234"):
        print("Carte bloquée")
        return
    print("Bienvenue")
    choix = ""
    while choix != "0":
        afficher_menu()
        choix = input("Choix : ")
        if choix == "1":
            print(f"Solde : {solde:.2f} €")
        elif choix == "2":
            solde = faire_depot(solde, historique)
        elif choix == "3":
            solde = faire_retrait(solde, historique, coupures, stock)
        elif choix == "4":
            afficher_historique(historique)
        elif choix == "5":
            afficher_statistiques(historique)
        elif choix == "6":
            print("Positions :", rechercher(historique, saisir_montant()))
        elif choix == "7":
            print(tri_bulles(historique))
        elif choix != "0":
            print("Choix invalide")
    print("Au revoir")


main()
