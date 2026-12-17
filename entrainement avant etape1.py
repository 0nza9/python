#entrainement avant etape 1



#question 1
nom = "Enguehard"         #str
nb_comptes = 2            #int
solde = 1250.50           #float
compte_actif = True       #bool

print("-Question 1- ")
print(nom, type(nom))
print(nb_comptes, type(nb_comptes))
print(solde, type(solde))
print(compte_actif, type(compte_actif))




#question2
print("\n -Question 2- ")
print(0.1 + 0.2)
solde_centimes = 10 + 20  
print(solde_centimes / 100) 

#on utilise pas float pour la simple raison que le float est stocké en binaire, vouloir calculer 0.1 + 0.2 ne va pas donner un résultat propre a la décimal 1/3 près (0,33333) mais va donner plutot 0,300000000004 car le float va arrondir sur la valeures binaire la plus proche, pour de l'argent cela implique que sur de nombreuses opérations, les erreurs s'accumulent sur des centimes et pour des plus grosses sommes sur des dizaines d'euros... 


#question 3
print("\n-Question 3-")
pin = "0420"
print(pin, type(pin))           
print(int(pin))      


#question 4

#input() renvoie toujours str appart si on fait int(input()) qui va convertir la sasie au clavier de l'utilisateur en nombre entier 

print("\n-Question 4-")
saisie_utilisateur = input("Tapez un nombre : ")
print(type(saisie_utilisateur))             
print("100" * 3)                
print(int("100") + 50)