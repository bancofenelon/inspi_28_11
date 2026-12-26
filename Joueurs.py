#Joueur.py -- Concetion de tout les types de joueurs..

import UserGamer

import random


class OptimaAI:
    """optima : l'ia de la dichotomie ...."""
    def __init__(self, a, b):
        self.bas, self.haut = a, b          # invariant : bas <= secret <= haut

    def proposer(self):
        """Dichotomie parfaite : le milieu de l'intervalle encore possible."""
        return (self.bas + self.haut) // 2

    def apprendre(self, proposition, verdict, essais_restants=None):
        if verdict == -1:
            self.bas = proposition + 1      # le secret est au-dessus
        elif verdict == 1:
            self.haut = proposition - 1     # le secret est en dessous



class OptimusAI:
    """Optimus : l'ia du hasard ...."""
    def __init__(self, a, b):
        self.bas, self.haut = a, b

    def proposer(self):
        """Un nombre au hasard dans l'intervalle encore possible."""
        return random.randint(self.bas, self.haut)

    def apprendre(self, proposition, verdict, essais_restants=None):
        if verdict == -1:
            self.bas = proposition + 1
        elif verdict == 1:
            self.haut = proposition - 1




# le joueur humain au clavier ou interface : mêmes méthodes que les robots.

class Humain:
    """classe de l'humain : sa strtégie aussi."""

    def proposer(self):
        return UserGamer.demander_nombre()

    def apprendre(self, proposition, verdict, essais_restants):
        if verdict == -1:
            print(f"Trop petit. Essais restants : {essais_restants}")
        elif verdict == 1:
            print(f"Trop grand. Essais restants : {essais_restants}")