# Étape 3 - Code PIN et menu
#
# 1. Un compteur (essais) et un drapeau (code_ok).
# 2. On s'arrête si le code est bon ou après 3 essais :
#    while essais < 3 and not code_ok
# 3. Trace (faux, faux, bon), valeurs à la fin de chaque tour :
#    essais | saisie | code_ok
#       1   | "0000" | False
#       2   | "1111" | False
#       3   | "1234" | True
# 4. La condition du while : les deux cas d'arrêt se lisent au même endroit.
# 5. Une boucle while.
# 6. saisie <- lire ; TANT QUE saisie n'est pas un nombre : saisie <- lire
# 7. Avant le menu, et le menu seulement si code_ok est vrai.
# isdigit() refuse les négatifs et les virgules : pas gênant ici,
# les montants sont des entiers positifs.

CODE_PIN = "1234"
essais = 0
code_ok = False

while essais < 3 and not code_ok:
    saisie = input("Code PIN : ")
    essais = essais + 1
    if saisie == CODE_PIN:
        code_ok = True
    else:
        print(f"Code faux, {3 - essais} essais restants")

if code_ok:
    print("Bienvenue")
    solde = 350
    choix = ""
    while choix != "0":
        print("1. Solde   2. Dépôt   3. Retrait   0. Quitter")
        choix = input("Choix : ")
        if choix == "1":
            print(f"Solde : {solde:.2f} €")
        elif choix == "2" or choix == "3":
            texte = input("Montant : ")
            while not texte.isdigit():
                texte = input("Entrez un nombre : ")
            montant = int(texte)
            if montant <= 0:
                print("Erreur : montant invalide")
            elif choix == "2":
                if montant > 2000:
                    print("Erreur : plafond de dépôt dépassé")
                else:
                    solde = solde + montant
            elif montant % 10 != 0:
                print("Erreur : pas un multiple de 10")
            elif montant > 500:
                print("Erreur : plafond de retrait dépassé")
            elif montant > solde:
                print("Erreur : solde insuffisant")
            else:
                solde = solde - montant
        elif choix != "0":
            print("Choix invalide")
    print("Au revoir")
else:
    print("Carte bloquée")
