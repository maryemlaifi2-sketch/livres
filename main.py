import api 
import donnees
 def rechercher_livre():
     titre = input("Entrez le titre : ") 
     if titre.strip() == "": 
        print("Titre invalide")
         return
 livres_trouves = api.chercher_livre(titre) 
 if not livres_trouves: 
    print("Livre introuvable") 
    return 
    livre = livres_trouves[0]
   print("Titre :", livre["titre"])
   print("Auteur :", livre["auteur"]) 
   print("Année :", livre["annee"]) 
   livres = donnees.charger() 
   livres.append(livre) 
   donnees.sauvegarder(livres)
    print("Livre ajouté avec succès") 
    def menu():
         choix = input("1. Rechercher\n2. Quitter\n") 
         if choix == "1":
             rechercher_livre() 
             elif choix == "2":
                 print("Au revoir") 
                 else: 
                    print("Choix invalide")
                     menu()
