
import math
import datetime as dt 

def compte_a_rebours():
    """fonction qui va évaluer la durée de chaque session """
    pass

def plus_proche_de_zero(n1,n2):
    """retourne de 2 nbres le plus proche de zéro"""
    if n1 < 0 and n2 < 0:
        return max(n1,n2)
    elif  n1 > 0 and n2 > 0:
        return min(n1,n2)
    else:
        if n1 < n2:
            if -n1 < n2:
                return n1
            else:
                return n2
        else:
            return n2
        
#print(plus_proche_de_zero(1,-1)) # A GERER HEIN ACTUEL DEFAUT MAIS PAS TROP GRAVE , SERA GERER DANS HITORY LORS DE LA COMPARAISON 

def convertir_en_entier(texte):
    """Retourne l'entier correspondant à string, ou None si impossible.
       on verifie bien les entrées """
    try:
        return int(texte)
    except ValueError:
        return None


def ouvrir_fichier(nom_fichier="historique.csv", mode="r"):
    """ouvrir sans soucis les fichiers """
    try:
        return open(nom_fichier, mode, encoding="utf-8")
    except FileNotFoundError:
        # Crée le fichier puis l'ouvre dans le mode demandé
        open(nom_fichier, "w", encoding="utf-8").close()
        return open(nom_fichier, mode, encoding="utf-8")
