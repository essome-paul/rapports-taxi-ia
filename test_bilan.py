from bilan import total_entrees, total_sorties, solde
donnees_test = {"entrees": [{"recette": 10000}, {"recette": 9000}], "sorties": [{"montant": 1500}, {"montant": 1000}]}

def test_total_entrees():
    """Teste les fonctions total_entrees()"""
    assert total_entrees(donnees_test) == 19000

def test_total_sorties(): 
    """Teste la fonction total_sorties()"""
    assert total_sorties(donnees_test) == 2500

def test_solde():
    """Teste la fonction solde()"""
    assert solde(donnees_test) == 16500

# Gestion des cas limites
def test_total_sorties_sans_sorties():
    """Test le cas où il n'y aurait aucun montant dépensé"""
    assert total_sorties({"entrees": [{"recette": 1000}], "sorties": []}) == 0 

def test_total_sorties_sans_cle(): 
    """Test le cas où la clé "sorties" est inexistante"""
    assert total_sorties({"entrees":[{"recette":1000}]}) == 0 

def test_total_entrees_sans_entrees():
    """Test le cas où il n'y aurait aucune recette entrée"""
    assert total_entrees({"entrees": [], "sorties": [{"montant": 2000}]}) == 0 

def test_total_entrees_sans_cle():
    """Test le cas où la clé "entrees" est inexistante"""
    assert total_entrees({"sorties": [{"montant": 2000}]}) == 0

def test_solde_negatif():
    """Test le cas où le solde serait négatif"""
    echantillon_test = {"entrees": [{"recette": 1000}], "sorties": [{"montant": 2000}]}
    assert solde(echantillon_test) == -1000
