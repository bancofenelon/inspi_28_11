
# ce module garde toute les fonctions destinées à interagir pour 
# dérouler le jeu

import random 

from utilitaires import convertir_en_entier

def identite_joueur():
    """on receuille pe pseudo de l'utilisateur """
    nom = input(" pseudo : ").strip()
    return nom



def choisir_niveau():
    """Boucle jusqu'à un choix valide -- retourne (a, b, max_essai)."""
    parametres = {
        1: (1, 70, 12),
        2: (1, 100, 8),
        3: (-20, 120, 8)}
    while True:
        level = input(
            "INFO:\n1 - Facile\n2 - Moyen\n3 - Difficile\n"
            "Choisissez le numéro correspondant pour jouer !  ")
        niveau = convertir_en_entier(level)
        if niveau in parametres.keys():     # TANT QUE PAS ça ON CONTINUE
            return parametres[niveau],niveau   # on a un tuple dont la 2EME  Valeur est un tupe a ne pas oublier 
        print("Entrée invalide : tapez 1, 2 ou 3.")
        




def generer_nombre(a=0, b=100):
    """génération aléatoire du nbre secret """
    return random.randint(a, b)       




def demander_nombre():
    """Boucle jusqu'à obtenir un entier valide.
    fonction responsable de la demande de nombre pour devinner """
    while True:
        nombre = convertir_en_entier(input("Entrez un nombre pour deviner le nombre secret : "))
        if nombre is not None:
            return nombre
        print("Vous devez entrer un entier.")



def verifier_proposition(nombre_secret, nombre_propose):
    """-1 si trop petit, 1 si trop grand, 0 si trouvé."""
    if nombre_propose < nombre_secret:
        return -1
    if nombre_propose > nombre_secret:
        return 1
    return 0        # si pas ces 2 cas , alors forcément cas d'égalité donc!




