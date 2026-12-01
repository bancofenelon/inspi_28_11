

# le lanceur du jeu 
from logic import generer_nombre , demander_nombre ,verifier_proposition
import math



def calculer_score(nbr_essai, a, b, max_essai):
    """Plus le score est petit, meilleur il est. Négatif = très bon."""
    optimum = math.ceil(math.log2(b - a + 1))
    return round(  ((nbr_essai * max_essai) /  ( optimum ** 2) - 1)   , 2)


def jouer_partie(a, b, max_essai):
    """ toute la logique du jeu """
    nombre_secret = generer_nombre(a, b)  
    print(f"Le nombre secret est compris entre {a} et {b}. "
          f"Vous avez {max_essai} essais.\nPlus votre score est petit plus vous en avez un meilleur!")
    
    nbr_essai = max_essai  # Valeur par défaut en cas de défaite
    for essai in range(1, max_essai + 1):
        proposition = demander_nombre()
        resultat = verifier_proposition(nombre_secret, proposition)

        if resultat == 0:
            print(f"Bravo ! Trouvé en {essai} essai(s).")
            break

        indice = "Trop petit" if resultat == -1 else "Trop grand"    # mon fameux opérateur ternaire !
        print(f"{indice}. Essais restants : {max_essai - essai}")
        #essai_=essai
        nbr_essai = max_essai - essai
    else:  # aucun break : tous les essais sont épuisés logiquement donc !
        print(f"Perdu ! Le nombre secret était : {nombre_secret}")
    
    score = calculer_score(nbr_essai, a, b, max_essai)
    print(f"Score de la partie : {score}")
    return score, essai

