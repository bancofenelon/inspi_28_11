## Utf-8 inspiration__: mes heures de pauses dans des voyages du coding ....!
# -- le programme est aussi une modélisation du monde. Fen!!


# ON IMPORTE LES MODULES DONT ON A BESOIN
from game import jouer_partie_for_gamer
from UserGamer import choisir_niveau, identite_joueur
from history import historique

import OptimaAI
import UserGamer
import GamePhilosophia 

from datetime import datetime


# ------PROGRAMME PRINCIPAL------
if __name__ == "__main__":
    nom_joueur = identite_joueur()       # On receuille les info chez le joueur 
    tuple_info, niveau_choisi = choisir_niveau()        # il définit son niveau 

    a, b, max_essai = tuple_info         #on recupère les infos du niveau choisi
    nombre_secret = GamePhilosophia.generer_nombre(a, b) # on génère le nombre secret avec ces infos

    # boucle : le joueur joue !!
    debut = datetime.now()               # avant la boucle cachée ici dans jouer_partie
    score, nbr_essai_utilises ,propositions_joueur = jouer_partie_for_gamer(a=a, b=b, max_essai=max_essai,nombre_secret=nombre_secret)
    duree = (datetime.now() - debut).total_seconds()     # à la fin
    if score is not None:                #pas de durée affichée après une défaite
        print('Vous aviez mis {:.2f} sec.'.format(duree)) 

    # Wai!! OptimaAI joue 
    #debut_optima = datetime.now()
    score_optima , essai ,proppropositions_OptimaAI = OptimaAI.jouer_partie_for_optimaAI(a=a,b=b,max_essai=max_essai,nombre_secret=nombre_secret)
    #duree_optima = (datetime.now() - debut_optima).total_seconds() 
    #print('Optima a  mis {:.2f} sec.'.format(duree_optima)) 


    print('Résumé rapide .....')
    print("Optima",proppropositions_OptimaAI)
    print("joueur",propositions_joueur)

    vainqueur = GamePhilosophia.determiner_vainqueur(score, score_optima)
    print(GamePhilosophia.MESSAGES_VERDICT[vainqueur])

    if score is not None:   # pas de score en cas de défaite : rien à enregistrer
        historique(nom_joueur=nom_joueur,
                   nouveau_score=score,
                   nbr_essai=nbr_essai_utilises,
                   niveau=niveau_choisi,
                   nom_fichier="historique.csv")
        
    
