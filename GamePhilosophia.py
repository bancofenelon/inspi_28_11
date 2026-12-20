"""
les fonctions qui sont responsables de la logique du jeu 
(la philosophie): elles osnt indépendantes des 2 gamer(joueur + OptimaAI)"""



import math 
import random



# NIVEAUX avec leur détails respectifS 
NIVEAUX = {
    1: ("Facile", 1, 70, 10),
    2: ("Moyen", 1, 100, 8),
    3: ("Difficile", -20, 120, 8)}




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



# phrase affichée selon le résultat de determiner_vainqueur ci-dessous!
MESSAGES_VERDICT = {
    "joueur": "Vous battez OptimaAI !",
    "optima": "OptimaAI gagne cette manche !",
    "egalite": "Égalité : même score qu'OptimaAI.",
    "personne": "Personne n'a trouvé le nombre secret.",
}


def determiner_vainqueur(score_joueur, score_optima):
    """Compare les deux scores (plus petit = meilleur,None = n'a pas trouvé.
    Retourne "joueur", "optima", "egalite" ou "personne" en fonction du score.
    """
    if score_joueur is None and score_optima is None:
        return "personne"          # les deux n'ont pas trouv" de leur côté
    if score_optima is None:
        return "joueur"            # Optima n'a pas trouvé 
    if score_joueur is None:    
        return "optima"            # le joueur n'a pas trouvé
    if score_joueur < score_optima:
        return "joueur"            # les deux ont trouvé mais optima sore plus élevé
    if score_optima < score_joueur:
        return "optima"            # les deux ont trouvé mais optima sore plus faible
    return "egalite"               # les scores sont égaux:excepté tous les cas préccédents,on tombe dans celui-ci
