def total_entrees(rapport):
    """Renvoie la somme des recettes"""
    total_recette = 0
    for entree in rapport.get("entrees", []):
        total_recette += entree["recette"]
    return total_recette

def total_sorties(rapport): 
    """Renvoie la somme des montants des sorties"""
    total_depense = 0
    for sortie in rapport.get("sorties", []):
        total_depense += sortie["montant"]
    return total_depense

def solde(rapport):
    """Renvoie la différence entre le total des recettes et celui des dépenses"""
    return total_entrees(rapport) - total_sorties(rapport)
 

