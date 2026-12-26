"""Programme principal : le joueur affronte un ou plusieurs robots sur le même nombre secret."""

from datetime import datetime

import GamePhilosophia
import UserGamer
from Partie import Partie, faire_jouer
from Joueurs import Humain, OptimaAI, OptimusAI
from history import historique

# Les robots disponibles : nom affiché -> classe.
ADVERSAIRES = {"OptimaAI": OptimaAI, "OptimusAI": OptimusAI}


def main():
    nom_joueur = UserGamer.identite_joueur()
    (a, b, max_essai), niveau_choisi = UserGamer.choisir_niveau()
    noms_robots = UserGamer.choisir_adversaires(list(ADVERSAIRES)) 
    nombre_secret = GamePhilosophia.generer_nombre(a, b)           # un seul nombre secret pour tous

    # la partie du joueur elle est chronométrée.
    partie_joueur = Partie(a, b, max_essai, nombre_secret)
    UserGamer.afficher_intro(a, b, max_essai)
    debut = datetime.now()
    faire_jouer(Humain(), partie_joueur)
    duree = (datetime.now() - debut).total_seconds()
    UserGamer.afficher_bilan_joueur(partie_joueur, duree)

    #chaque robot choisi joue le même nombre, avec les mêmes règles
    parties = {UserGamer.JOUEUR: partie_joueur}
    for nom in noms_robots:
        partie = Partie(a, b, max_essai, nombre_secret)
        faire_jouer(ADVERSAIRES[nom](a, b), partie)
        parties[nom] = partie
        UserGamer.afficher_bilan_robot(nom, partie)
    UserGamer.afficher_resume(parties)

    #verdict : le plus petit score gagne
    scores = {nom: partie.score for nom, partie in parties.items()}
    UserGamer.afficher_verdict(GamePhilosophia.determiner_gagnants(scores))

    # seulement si le joueur a trouvé le nombre
    if partie_joueur.gagnee:
        historique(nom_joueur=nom_joueur,
                   nouveau_score=partie_joueur.score,
                   nbr_essai=partie_joueur.essais_utilises,
                   niveau=niveau_choisi,
                   nom_fichier="historique.csv")


if __name__ == "__main__":
    main()
