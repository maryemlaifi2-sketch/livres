import api
import donnees
def afficher_elements(elements):
  if not elements:
    print("liste vide")
    return
  for index, item in enumerate(elements,start=1):
    print(f"{index}) {item['titre']}_{item['auteur']} (item['annee']}")
def menu():
  elements =donnees.charger()
  while True:
    print("\n1) afficher 2) rechercher &ajouter 3) quitter")
    
    choix = input("choix : ").strip()
    if choix == "1":
      afficher_elements(elements)
    elif choix == "2":
      titre=input("Titre : ")
      resultat = api.rechercher_livre(titre)
      if resultat:
        elements.append(resultat)
        donnees.sauvegarder(elements)
        print(f" ajouter : {resultat['titre']}")
    elif choix =="3":
      break
    else:
      print(" choix invalide.")
  if __name__=="__main__":
    menu()
    
          
