# ce module est celui responsable de l'historique :
# il importe la dépendance ouvrir_fichier qui teste les exceptions

from utilitaires import ouvrir_fichier
import csv


def historique(nom_joueur, nouveau_score, nbr_essai, niveau, nom_fichier="historique.csv"):
    """Colonnes du CSV : nom, score, essais, niveau. Une seule ligne par joueur."""
    lignes = []
    joueur_trouve = False

    with ouvrir_fichier(nom_fichier, mode="r") as fichier:
        for ligne in csv.reader(fichier):
            if not ligne:                          # ignore les lignes vides
                continue
            if ligne[0].lower() == nom_joueur.lower():
                joueur_trouve = True
                ancien_score = float(ligne[1])
                if nouveau_score < ancien_score:   # plus petit = meilleur (négatif de préférence)
                    print(f"Nouveau record personnel pour {nom_joueur} ! "
                          f"({ancien_score} -> {nouveau_score})")
                    ligne = [ligne[0], nouveau_score, nbr_essai, niveau]
                else:
                    print(f"Score actuel ({nouveau_score}) moins bon que "
                          f"le record ({ancien_score}). Record conservé.")
            lignes.append(ligne)

    if not joueur_trouve:
        print(f"Nouveau joueur enregistré : {nom_joueur}")
        lignes.append([nom_joueur, nouveau_score, nbr_essai, niveau])

    with ouvrir_fichier(nom_fichier, mode="w") as fichier:
        csv.writer(fichier).writerows(lignes)