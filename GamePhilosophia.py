"""Les règles du jeu : niveaux, score, verdict.

Ce module ne dépend pas des joueurs : le joueur humain,
OptimaAI et OptimusAI jouent donc exactement avec les mêmes règles.
"""

import math
import random
# Niveaux : numéro -> (nom, borne inférieure, borne supériuere, nombre d'essais maximum)
NIVEAUX = {
    1: ("Facile", 1, 70, 10),
    2: ("Moyen", 1, 100, 8),
    3: ("Difficile", -20, 120, 8)}


def calculer_score(nbr_essai, a, b, max_essai):
    """Plus le score est petit, meilleur il est. Négatif = très bon."""
    optimum = math.ceil(math.log2(b - a + 2))      # opt = ceil(log2(N + 1)), N = b - a + 1
    return round((nbr_essai * max_essai) / (optimum ** 2) - 1, 2)


def generer_nombre(a, b):
    """Génération aléatoire du nombre secret (bornes incluses)."""
    return random.randint(a, b)


def verifier_proposition(nombre_secret, nombre_propose):
    """-1 si trop petit, 1 si trop grand, 0 si trouvé."""
    if nombre_propose < nombre_secret:
        return -1
    if nombre_propose > nombre_secret:
        return 1
    return 0        # ni trop petit ni trop grand : forcément l'égalité


def determiner_gagnants(scores):
    """Désigne les gagnants d'une manche, quel que soit le nombre de participants.
    scores : dictionnaire {nom: score}, avec None pour "n'a pas trouvé".
    Retourne la liste des noms ayant le plus petit score (plusieurs noms = égalité),
    ou une liste vide si personne n'a trouvé.
    """
    trouves = {nom: score for nom, score in scores.items() if score is not None}
    if not trouves:
        return []
    meilleur = min(trouves.values())
    return [nom for nom, score in trouves.items() if score == meilleur]
