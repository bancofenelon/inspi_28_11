## Utf-8 inspiration__: mes heures de pauses dans des voyages du coding ....!
# -- le programme est aussi une modélisation du monde. Fen!!


# ON IMPORTE LES MODULES DONT ON A BESOIN
from game import jouer_partie
from logic import choisir_niveau, identite_joueur
from history import historique


# PROGRAMME PRINCIPAL
if __name__ == "__main__":
    nom_joueur = identite_joueur()
    tuple_info, niveau_choisi = choisir_niveau()
    a, b, max_essai = tuple_info
    score, nbr_essai_utilises = jouer_partie(a, b, max_essai)

    if score is not None:   # pas de score en cas de défaite : rien à enregistrer
        historique(nom_joueur=nom_joueur,
                   nouveau_score=score,
                   nbr_essai=nbr_essai_utilises,
                   niveau=niveau_choisi,
                   nom_fichier="historique.csv")