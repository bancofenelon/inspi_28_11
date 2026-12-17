"""
les fonctions qui sont responsables de la logique du jeu 
(la philosophie): elles osnt indépendantes des 2 gamer(joueur + OptimaAI)"""



import math 
import random


def calculer_score(nbr_essai, a, b, max_essai):
    """Plus le score est petit, meilleur il est. Négatif = très bon."""
    optimum = math.ceil(math.log2(b - a + 2))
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

