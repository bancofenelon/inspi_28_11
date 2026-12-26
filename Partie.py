
# partie.py : le moteur 

import GamePhilosophia


class Partie:
    def __init__(self, a, b, max_essai, nombre_secret=None):
        """c'est cette classe qui est responsable de la partie 
        donc """
        self.a, self.b, self.max_essai = a, b, max_essai
        self.nombre_secret = (nombre_secret if nombre_secret is not None
                              else GamePhilosophia.generer_nombre(a, b))
        self.propositions = []
        self.gagnee = False

    @property
    def essais_utilises(self):
        return len(self.propositions)

    @property
    def essais_restants(self):
        return self.max_essai - self.essais_utilises

    @property
    def terminee(self):
        return self.gagnee or self.essais_restants == 0

    @property
    def score(self):
        """None tant que la partie n'est pas gagnée."""
        if not self.gagnee:
            return None
        return GamePhilosophia.calculer_score(self.essais_utilises, self.a, self.b, self.max_essai)

    def jouer(self, proposition):
        """Un coup. Retourne -1 (trop petit), 1 (trop grand) ou 0 (trouvé)."""
        if self.terminee:
            raise ValueError("La partie est terminée.")
        self.propositions.append(proposition)
        verdict = GamePhilosophia.verifier_proposition(self.nombre_secret, proposition)
        self.gagnee = (verdict == 0) # boléen pour dire True 
        return verdict


def faire_jouer(joueur, partie):
    """La boucle de jeu, UNIQUE : valable pour l'humain comme pour les robots."""
    while not partie.terminee:
        proposition = joueur.proposer()
        verdict = partie.jouer(proposition)
        joueur.apprendre(proposition, verdict, partie.essais_restants)
    return partie