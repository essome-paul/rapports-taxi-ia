import json

from bilan import total_entrees, total_sorties, solde

with open("exemple_semaine.json", encoding="utf-8") as fichier:
    donnees = json.load(fichier)

print(f"La recette totale est : {total_entrees(donnees)}")
print(f"Le total des dépenses est de : {total_sorties(donnees)}")
print(f"Le solde total est de : {solde(donnees)}")