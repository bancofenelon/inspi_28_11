# ce module garde toutes les fonctions destinées à interagir pour
# dérouler le jeu

import random

from utilitaires import convertir_en_entier

# NIVEAUX avec leur détails respectifS 
NIVEAUX = {
    1: ("Facile", 1, 70, 10),
    2: ("Moyen", 1, 100, 8),
    3: ("Difficile", -20, 120, 8)}


def identite_joueur():
    """On recueille le pseudo de l'utilisateur (refuse un pseudo vide)."""
    while True:
        nom = input("pseudo : ").strip()
        if nom:
            return nom
        print(" pas de pseudo  vide.")


def choisir_niveau():
    """Boucle jusqu'à un choix valide.

    Retourne ((a, b, max_essai), niveau).
    """
    menu = "INFO:\n"
    for numero, (nom, a, b, max_essai) in NIVEAUX.items():
        menu += f"{numero} - {nom} ({a} à {b}, {max_essai} essais)\n"
    menu += "Choisissez le numéro correspondant pour jouer !  "

    while True:
        niveau = convertir_en_entier(input(menu))
        if niveau in NIVEAUX:               # None in dict -> False, pas d'erreur
            _, a, b, max_essai = NIVEAUX[niveau]
            return (a, b, max_essai), niveau
        print("Entrée invalide : tapez 1, 2 ou 3.")


def generer_nombre(a, b):
    """Génération aléatoire du nombre secret (bornes incluses)."""
    return random.randint(a, b)


def demander_nombre():
    """Boucle jusqu'à obtenir un entier valide.
    Fonction responsable de la demande de nombre pour deviner."""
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
    return 0        # ni trop petit ni trop grand : forcément l'égalité