# méthodes de l'ordinateur : recherche dichotomique
import GamePhilosophia



def choisir_proposition(bas, haut):
    """Propose le milieu de l'intervalle où le secret se trouve forcément selon
    la règle dichotomique."""
    return (bas + haut) // 2




def mettre_a_jour_bornes(bas, haut, proposition, resultat):
    """Réduit l'intervalle selon le verdict de verifier_proposition,
    conformément à la règle dichotomique."""
    if resultat == -1:
        return proposition + 1, haut      # le secret est au-dessus
    return bas, proposition - 1           # le secret est en dessous


                                                    
def jouer_partie_for_optimaAI(a, b, max_essai, nombre_secret):
    """OptimaAI joue au même jeu que le joueur : mêmes règles, même secret.
    Retourne (score, essais_utilises, propositions) si trouvé,
    (None, max_essai, propositions) sinon.
    """
    print("OptimaAI avait joué avec vous ...!")
    bas, haut = a, b            # bornes propres à Optima : a et b restent ceux du niveau(utile pour calculer le bon score pour optima s)
    propositions = []

    for essai in range(1, max_essai + 1):
        proposition = choisir_proposition(bas, haut)
        propositions.append(proposition)
        resultat = GamePhilosophia.verifier_proposition(nombre_secret, proposition)

        if resultat == 0:
            score = GamePhilosophia.calculer_score(essai, a, b, max_essai)   # Evaluée  dans les mêmes connexions que gamers
            print(f"OptimaAI a trouvé en {essai} essai(s). Score : {score}")
            print("OptimaAI a joué :", propositions)
            return score, essai, propositions

        bas, haut = mettre_a_jour_bornes(bas, haut, proposition, resultat)

    # la boucle est allée au bout sans trouver : donc Optima a perdu ....
    print(f"OptimaAI n'a pas trouvé en {max_essai} essais.")
    print("OptimaAI a joué :", propositions)
    return None, max_essai, propositions