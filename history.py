
# ce module est celui responsable de l'historique: 
# il importe la depandance ouvrir_fichier qui teste les exceptions 


from utilitaires import ouvrir_fichier 
from utilitaires import  plus_proche_de_zero
import csv 

def historique(nom_joueur, nouveau_score, nbr_essai,niveau, nom_fichier="historique.csv"):
    lignes = []
    joueur_trouve = False
    #  Ouverture en lecture avec notre  fonction ouvreuse de fic
    history = ouvrir_fichier(nom_fichier, mode="r")
    lecteur = csv.reader(history)
    for ligne in lecteur:
        if ligne and ligne[0].lower() == nom_joueur.lower():
            joueur_trouve = True
            ancien_score = float(ligne[1])
            if plus_proche_de_zero(ancien_score,nouveau_score) != ancien_score:
                # on gère avec prudence la comparaison des scores : voir utilitaires.py 
                print(f"Nouveau record personnel pour {nom_joueur} ! ({ancien_score} -> {nouveau_score})")
                ligne[1] = str(nouveau_score)
                ligne[2] = str(nbr_essai)
                ligne.append(niveau)
            else:  # petit rappel: plus nos scores se rapprochent de zéro, plus nous gagnons !
                print(f"Score actuel ({nouveau_score}) moins bon que le record ({ancien_score}). Record conservé.")
        lignes.append(ligne)
    history.close()  # Obligatoire avant de rouvrir en écriture

    # Ajout si c'est un nouveau joueur
    if not joueur_trouve:
        print(f"Nouveau joueur enregistré : {nom_joueur}")
        lignes.append([nom_joueur, nouveau_score, nbr_essai ,niveau])

    # Ouverture en écriture avec la fonction pour mettre ses scores 
    history = ouvrir_fichier(nom_fichier, mode="w")
    ecrivain = csv.writer(history)
    ecrivain.writerows(lignes) # 
    history.close()  # Obligatoire pour valider l'écriture sur le disque


