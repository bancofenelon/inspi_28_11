# le lanceur du jeu
from logic import generer_nombre, demander_nombre, verifier_proposition
import math


def calculer_score(nbr_essai, a, b, max_essai):
    """Plus le score est petit, meilleur il est. Négatif = très bon."""
    optimum = math.ceil(math.log2(b - a + 2))
    return round((nbr_essai * max_essai) / (optimum ** 2) - 1, 2)


def jouer_partie(a, b, max_essai):
    """Toute la logique du jeu.

    Retourne (score, essais_utilises) si victoire,
    (None, max_essai) si défaite.
    """
    nombre_secret = generer_nombre(a, b)
    print(f"Le nombre secret est compris entre {a} et {b}. "
          f"Vous avez {max_essai} essais.\n"
          "Plus votre score est petit (négatif de préférence), meilleur il est !")

    for essai in range(1, max_essai + 1):
        proposition = demander_nombre()
        resultat = verifier_proposition(nombre_secret, proposition)

        if resultat == 0:
            score = calculer_score(essai, a, b, max_essai)   # essai = essais UTILISÉS
            print(f"Bravo ! Trouvé en {essai} essai(s).")
            print(f"Score de la partie : {score}")
            return score, essai

        indice = "Trop petit" if resultat == -1 else "Trop grand"    # mon fameux opérateur ternaire !
        print(f"{indice}. Essais restants : {max_essai - essai}")

    # la boucle est allée au bout sans victoire : défaite, donc pas de score
    print(f"Perdu ! Le nombre secret était : {nombre_secret}")
    return None, max_essai