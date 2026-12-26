# ce module garde toutes les fonctions destinées à interagir pour
# dérouler le jeu au niveau du joueur

from utilitaires import convertir_en_entier
from GamePhilosophia import NIVEAUX

JOUEUR = "Vous"      # nom du joueur humain dans les résumés et les verdicts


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


def demander_nombre():
    """Boucle jusqu'à obtenir un entier valide.
    Fonction responsable de la demande de nombre pour deviner."""
    while True:
        nombre = convertir_en_entier(input("Entrez un nombre pour deviner le nombre secret : "))
        if nombre is not None:
            return nombre
        print("Vous devez entrer un entier.")


def choisir_adversaires(noms_robots):
    """Boucle jusqu'à un choix valide : un robot, ou tous.
    Retourne la liste des noms de robots choisis.
    """
    tous = len(noms_robots) + 1
    menu = "ADVERSAIRE:\n"
    for numero, nom in enumerate(noms_robots, start=1):
        menu += f"{numero} - {nom}\n"
    menu += f"{tous} - Tous\n"
    menu += "Choisissez votre adversaire !  "

    while True:
        choix = convertir_en_entier(input(menu))
        if choix == tous:
            return list(noms_robots)
        if choix is not None and 1 <= choix <= len(noms_robots):
            return [noms_robots[choix - 1]]
        print(f"Entrée invalide : tapez un nombre de 1 à {tous}.")


# ---------- affichage console donc aucun rapport avec le déroulement du jeu ici ----------

def afficher_intro(a, b, max_essai):
    print(f"Le nombre secret est compris entre {a} et {b}. "
          f"Vous avez {max_essai} essais.\n"
          "Plus votre score est petit (négatif de préférence), meilleur il est !")
    print("\nTop c'est parti ... ...!")


def afficher_bilan_joueur(partie, duree):
    if partie.gagnee:
        print(f"Bravo ! Trouvé en {partie.essais_utilises} essai(s).")
        print(f"Score de la partie : {partie.score}")
        print('Vous aviez mis {:.2f} sec.'.format(duree))
    else:
        print(f"Perdu! Le nombre secret était : {partie.nombre_secret}")


def afficher_bilan_robot(nom, partie):
    print(f"{nom} avait joué avec vous ...!")
    if partie.gagnee:
        print(f"{nom} a trouvé en {partie.essais_utilises} essai(s). Score : {partie.score}")
    else:
        print(f"{nom} n'a pas trouvé en {partie.max_essai} essais.")
    print(f"{nom} a joué :", partie.propositions)


def afficher_resume(parties):
    """parties : dictionnaire {nom: Partie}."""
    print('Résumé rapide .....')
    for nom, partie in parties.items():
        print(f"{nom} : {partie.propositions}")


def afficher_verdict(gagnants):
    """gagnants : liste de noms renvoyée par GamePhilosophia.determiner_gagnants."""
    if not gagnants:
        print("Personne n'a trouvé le nombre secret.")
    elif len(gagnants) == 1:
        nom = gagnants[0]
        print("Vous gagnez cette manche !" if nom == JOUEUR else f"{nom} gagne cette manche !")
    else:
        print("Égalité entre : " + ", ".join(gagnants) + ".")
