# Étape 3 Code PIN et menu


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
