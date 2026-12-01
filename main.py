## Utf-8 inspiration__: mes heures de pauses dans des voyages du coding ....!
# -- le progaramme est aussi une modélisation du monde. Fen!!

# git commit -m"sytème de score revu:logique du log2,logique du 0 , ajout du niveau dans history,readme readapté
#  score-deleted of identite_joueur"

# ON IMPORTE LES MODULE DONT ON A BESOIN 

from game import jouer_partie

from logic import choisir_niveau , identite_joueur
from history import historique

# PROGRAMME PRINCIPAL
if __name__ == "__main__":
    nom_joueur  = identite_joueur()
    tuple_info, niveau_choisi = choisir_niveau() # il etait un tubple compris de tuple 
    a, b, max_essai = tuple_info[0],tuple_info[1],tuple_info[2]
    score, nbr_essai_epuise = jouer_partie(a, b, max_essai)
    historique(nom_joueur = nom_joueur , nouveau_score = score ,niveau=niveau_choisi,  nbr_essai = nbr_essai_epuise, nom_fichier="historique.csv")




