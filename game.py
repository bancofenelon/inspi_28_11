# le lanceur du jeu pour le gamer 
# c'est le module qui va permettre au joueur d'entrer sa stratégie 


from UserGamer import  demander_nombre

import GamePhilosophia


def jouer_partie_for_gamer(a, b, max_essai,nombre_secret):
    """Toute la logique du jeu pour le joueur externe.
    Retourne (score,essai_consomme , propositions_joueur) si victoire,
    (None, essai_consomme , propositions_joueur) si défaite.
    """
    print(f"Le nombre secret est compris entre {a} et {b}. "
          f"Vous avez {max_essai} essais.\n"
          "Plus votre score est petit (négatif de préférence), meilleur il est !")
    print("\nTop c'est parti ... ...!")
    propositions_joueur = []
    for essai in range(1, max_essai + 1):
        proposition = demander_nombre()
        propositions_joueur.append(proposition)
        resultat = GamePhilosophia.verifier_proposition(nombre_secret, proposition)

        if resultat == 0:
            score = GamePhilosophia.calculer_score(essai, a, b, max_essai)   # essai = essais UTILISÉS
            print(f"Bravo ! Trouvé en {essai} essai(s).")
            print(f"Score de la partie : {score}")
            score, essai_consomme = score , essai
            return score,essai_consomme , propositions_joueur

        indice = "Trop petit" if resultat == -1 else "Trop grand"    # mon fameux opérateur ternaire !
        print(f"{indice}. Essais restants : {max_essai - essai}")

    # la boucle est allée au bout sans victoire : défaite, donc pas de score
    print(f"Perdu! Le nombre secret était : {nombre_secret}")
    return None, max_essai ,propositions_joueur