# Étape 1 Fiche client

#1
nom = "Enguehard"        
prenom = "Nathan"          
solde = 125050           
code_pin = "0420"       
est_bloque = False      

# 2
print(f"Client : {prenom} {nom}")
print(f"Solde : {solde / 100:.2f} €")
print("nom :", type(nom))
print("prenom :", type(prenom))
print("solde :", type(solde))
print("code_pin :", type(code_pin))
print("est_bloque :", type(est_bloque))

#3
montant = input("Montant à ajouter : ")
montant_centimes = round(float(montant) * 100)  
solde = solde + montant_centimes
print(f"Nouveau solde : {solde / 100:.2f} €")