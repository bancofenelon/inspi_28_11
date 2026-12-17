# méthodes de l'ordinateur : recherche dichotomique
import GamePhilosophia


def choisir_proposition(bas, haut):
    """Propose le milieu de l'intervalle où le secret se trouve forcément
    , la règle dichotomique."""
    return (bas + haut) // 2


def mettre_a_jour_bornes(bas, haut, proposition, resultat):
    """Réduit l'intervalle selon le verdict de verifier_proposition.
    conformément a la règle dicho.
    """
    if resultat == -1:
        return proposition + 1, haut      # si le secret est au-dessus
    return bas, proposition - 1           #si  le secret est en dessous



def jeu_de_optimaAI(a,b,max_essai,nombre_secret):
    print("lancer pour OptimaAI....!")
    # Jeu de l'ordinateur : Recherche dichotomique 
    liste_prop_ordi = []
    essai = 0
    proposition_ordinateur = choisir_proposition(a,b)
    liste_prop_ordi.append(proposition_ordinateur)
    if GamePhilosophia.verifier_proposition(nombre_secret, proposition_ordinateur) == 0:
        score_ordi = GamePhilosophia.calculer_score(essai, a, b, max_essai)   # essai = essais UTILISÉS
        essai = 1
    else:
        essai = essai + 1
        resultat_ordi = GamePhilosophia.verifier_proposition(nombre_secret, proposition_ordinateur)
        while resultat_ordi != 0:
            a , b = mettre_a_jour_bornes(a,b,proposition_ordinateur,resultat_ordi)
            proposition_ordinateur = choisir_proposition(a,b)
            liste_prop_ordi.append(proposition_ordinateur)
            resultat_ordi = GamePhilosophia.verifier_proposition(nombre_secret, proposition_ordinateur)
            essai = essai + 1
        score_ordi = GamePhilosophia.calculer_score(essai, a, b, max_essai)
    print(f"L'ordinateur a trouvé en {essai} essai(s).")
    print(f"Score ordi  de la partie : {score_ordi}")
    print("OptimaAI a joué : ",liste_prop_ordi )
    return score_ordi , essai ,liste_prop_ordi
