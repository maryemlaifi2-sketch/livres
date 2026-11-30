import requests
def rechercher_livre(titre):
  titre_propre = titre.strip()
  if not titre_propre:
    print(" veuiller saisir un titre.")
    return None
  url = "https://openlibrary.org/search.json"
  params ={"title": titre_propre, "limit":1}
  try:
    reponse = requests.get(URL, params=params, timeout=10)
    except requests.exceptions.RequestException:
        print("  Pas de connexion au réseau ou serveur injoignable.")
        return None

  if reponse.status_code != 200:
    
     print(f"  Erreur serveur ({reponse.status_code}).")
     return None
  data = reponse.json()
  docs = data  .get("docs",[])
  if not docs:
    
     print("aucun resultat trouve.")
     return None
  premier = docs[0]
  auteurs = premier.get("auteur_name",["auteur inconnu"])
  return {
    "titre":premier.get("title",titre_propre),
    "auteur":auteurs[0],
    "annee":premier.get("first_publish_year","inconnue"),
  }
    

  
  
