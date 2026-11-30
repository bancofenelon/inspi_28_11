## Utf-8 inspiration__: mes heures de pauses dans des voyages du coding ....!
# -- le progaramme est aussi une modélisation du monde. Fen!!


# ON IMPORTE LES MODULE DONT ON A BESOIN 

from game import jouer_partie

from logic import choisir_niveau , identite_joueur
from history import historique

# PROGRAMME PRINCIPAL
if __name__ == "__main__":
    nom_joueur  = identite_joueur()
    a, b, max_essai = choisir_niveau() # il etait un tubple compris de tuple 
    score, nbr_essai = jouer_partie(a, b, max_essai)
    historique(nom_joueur = nom_joueur , nouveau_score = score , nbr_essai = nbr_essai, nom_fichier="historique.csv")




